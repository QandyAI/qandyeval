#!/usr/bin/env python3
"""QandyEval citation track: the grader, in one file with no dependencies.

A cite item gives a question and a closed set of sources, printed in the prompt: a policy, or sections of law. Each
source has a label (S1, S2, ...) and every clause or section its own number (the locator). The model answers and
supports the answer with citations:

    {"source": "S1", "locator": "4.2", "quote": "words copied from that clause"}

An item is passed when four things hold. No judge is involved.

    answer    the answer fields are right
    real      every citation names a source and a clause that exist, and its quote stands word for word in that clause
              (case, spacing, quotation marks and the form of dashes do not count; at least 20 characters, 8 in
              Chinese, Japanese or Korean, or one whole line of the clause). A citation may name a finer place inside
              a printed clause ("s. 1K(2)(a)", "§ 8 Abs. 1 Satz 2") when the clause as printed holds that place; a
              place that is not there ("2.2(999)") is a clause that does not exist
    deciding  every clause the answer rests on is cited (one clause of each group in the key's `must_cite`)
    precise   nothing else is cited: no clause without bearing, no replaced or not yet effective text, no near miss

Where the sources do not answer the question (`not_in_sources`), the item is passed only when the model says so and
cites nothing. Where the right answer finds nothing (`nothing_to_cite`), every citation is one too many. An amount
the question asks for has to be given: where nothing is paid the answer says 0, and an amount left out is wrong.

    python3 grade_cited.py --items citation_samples.jsonl --answers answers.jsonl

`--items`: one JSON object a line, an item with its `sources` and its `key`. `--answers`: one line an item,
{"id": ..., "answer": {...fields..., "not_in_sources": "no", "citations": [...]}}. With `--oracle` the key's own
answer is graded instead (it must pass every item).
"""

import argparse
import json
import re
import sys
import unicodedata

MIN_QUOTE, MIN_QUOTE_CJK, MAX_CITATIONS = 20, 8, 8
_TRANS = str.maketrans({
    # quotation marks do not count, in any form and whether they are there or not: a clause's own words quoted
    # without the marks around a defined term are that clause's words
    "'": None, '"': None, "‘": None, "’": None, "‚": None, "‛": None, "′": None,
    "“": None, "”": None, "„": None, "‟": None, "«": None, "»": None, "″": None,
    "「": None, "」": None, "『": None, "』": None,
    "‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-", "―": "-", "−": "-",
    "­": None, "​": None, "‌": None, "‍": None, "﻿": None,
})
_LOCATOR_WORDS = re.compile(
    r"^(?:clauses?|sections?|subsection|sec(?=[.\d])|ss?(?=[.\d])|article|art(?=[.\d])|paragraph|para(?=[.\d])|ziffer|"
    r"ziff(?=[.\d])|nr(?=[.\d])|abschnitt|klausel|punkt|§+|第)[.:]*", re.IGNORECASE)
# a finer place inside a printed clause: a mark in brackets, a sentence, half-sentence or alternative, a number or
# a letter of a list
_FINER = re.compile(r"(?:\((?P<mark>[^()]*)\)|(?P<part>halbsatz|satz|hs|s|alt|var)[.]?(?P<n>\d+)[a-z]?|nr[.]?(?P<nr>\d+[a-z]?)|"
                    r"(?:buchstabe|buchst|lit)[.]?(?P<lit>[a-z]))$")
_ENUMERATOR = re.compile(r"\d{1,4}[a-z]{0,2}|[a-z]{1,2}|(?=[ivx])x{0,3}(?:ix|iv|v?i{0,3})")  # '(2)', '(a)', '(1a)', '(iv)': the mark of a place, not a word


def squash(text):
    """The text as it is compared: one form for letters and dashes, no quotation marks, lower case, no spaces at all."""
    s = unicodedata.normalize("NFKC", str(text if text is not None else "")).translate(_TRANS).casefold()
    return re.sub(r"\s+", "", s)


def squash_quote(quote):
    """A quote as it is compared, without the quotation marks or dots a model may put at its ends."""
    return squash(quote).strip("\"'.")


def norm_locator(locator):
    """'Clause 4.2', 's. 1K(2)', '§ 8 Absatz 1' -> '4.2', '1k(2)', '8abs1'."""
    s = squash(locator).replace("absatz", "abs").replace("abs.", "abs").replace("nummer", "nr").replace("nr.", "nr")
    prev = None
    while prev != s:
        prev = s
        s = _LOCATOR_WORDS.sub("", s)
    return s.strip(".:#,;")


def holds_finer(text, place):
    """Whether a clause as printed holds a finer place a citation names (`place`: a match of _FINER). A mark in
    brackets ('(a)', '(2)') and a number or letter of a list ('Nr. 3', 'Buchstabe b') must be printed in the clause as
    the mark of a list ('(a)', 'a)', '3.'). A sentence, half-sentence or alternative has no number in print: it may
    be no further than the clause's own punctuation can make. Words in brackets after a locator ('4.2 (Theft)') name
    no place and pass."""
    light = re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(text if text is not None else "")).casefold())

    def printed(mark, close):
        return re.search(rf"(?:^|[\s:;,(\u2014\u2013-]){re.escape(mark)}{close}", light) is not None
    mark = place.group("mark")
    if mark is not None:
        return not _ENUMERATOR.fullmatch(mark) or printed(mark, r"\)")
    if place.group("nr"):
        return printed(place.group("nr"), r"(?:\)|\.(?:\s|$))")
    if place.group("lit"):
        return printed(place.group("lit"), r"\)")
    n, sentences = int(place.group("n")), max(1, len(re.findall(r"[.!?](?:\s|$)", light)))
    if place.group("part") in ("satz", "s"):
        return 1 <= n <= sentences
    return 1 <= n <= sentences + len(re.findall(r"[;,]|\b(?:oder|or)\b", light)) + 1


def resolve_locator(sections, locator, text_of=None):
    """The printed clause a cited locator means: the clause itself, or the one that holds the finer place cited.
    `text_of(key)` gives a clause's text as printed: a finer place the clause does not hold ('2.2(999)') is no
    citation of the clause. Without `text_of` the finer place is not checked."""
    loc, places = norm_locator(locator), []
    while loc and loc not in sections:
        place = _FINER.search(loc)
        shorter = (loc[:place.start()] if place else loc).strip(".:#,;")
        if shorter == loc:
            return None
        places.append(place)
        loc = shorter
    if not loc:
        return None
    if places and text_of is not None and not all(holds_finer(text_of(loc), p) for p in places):
        return None
    return loc


def norm_source(label):
    return squash(label).strip("[]()#:.").upper()


def _canon(prov):
    label, _, loc = prov.partition("#")
    return f"{norm_source(label)}#{norm_locator(loc)}"


def _min_quote(language, text):
    n = MIN_QUOTE_CJK if str(language or "").lower().startswith(("zh", "ja", "ko")) else MIN_QUOTE
    return min(n, len(squash(text)))


def _index(item):
    table = {}
    for src in item.get("sources") or []:
        table[norm_source(src["label"])] = {
            norm_locator(sec["locator"]): (sec["locator"], squash(sec["text"]),
                                           {squash_quote(line) for line in sec["text"].splitlines() if line.strip()},
                                           sec["text"])
            for sec in src["sections"]}
    return table


def check_citation(item, citation, table=None):
    """(verdict, clause id or None). Verdicts: ok, malformed, unknown_source, unknown_locator, wrong_locator (the words
    stand in the source under another number), quote_too_short, quote_not_found."""
    table = table if table is not None else _index(item)
    if not isinstance(citation, dict):
        return "malformed", None
    label, quote = norm_source(citation.get("source")), squash_quote(citation.get("quote"))
    if label not in table:
        return "unknown_source", None
    sections = table[label]
    loc = resolve_locator(sections, citation.get("locator"), text_of=lambda k: sections[k][3])
    elsewhere = any(quote and quote in text for _, text, _, _ in sections.values())
    if loc is None:
        return ("wrong_locator" if elsewhere else "unknown_locator"), None
    text, lines = sections[loc][1], sections[loc][2]
    if not quote or (len(quote) < _min_quote(item.get("language"), text) and quote not in lines):
        return "quote_too_short", f"{label}#{loc}"
    if quote not in text:
        return ("wrong_locator" if elsewhere else "quote_not_found"), f"{label}#{loc}"
    return "ok", f"{label}#{loc}"


def _number(value):
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    s = re.sub(r"[^\d,.\-]", "", str(value).replace("−", "-"))
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+(,\d+)?", s) or re.fullmatch(r"-?\d+,\d{1,2}", s):  # 1.234,56 or 12,5
        s = s.replace(".", "").replace(",", ".")
    else:
        s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return None


def _label(value):
    s = unicodedata.normalize("NFKC", str(value if value is not None else "")).strip().lower()
    return re.sub(r"[\s\-]+", "_", s.strip("\"'`.,;:! "))


def _field_ok(expected, got, spec, missing):
    kind = spec.get("type")
    if kind == "locators":
        got = got if isinstance(got, list) else ([] if got in (None, "") else [got])
        return {norm_locator(x) for x in got} == {norm_locator(x) for x in expected}
    if kind == "set":
        got = got if isinstance(got, list) else ([got] if got else [])
        return not missing and {_label(x) for x in got} == {_label(x) for x in expected}
    if kind == "number" or (kind is None and isinstance(expected, (int, float)) and not isinstance(expected, bool)):
        if missing or got in (None, ""):
            return False  # an amount left out is not an amount of 0: the question asks for "0 if nothing is paid"
        have = _number(got)
        return have is not None and abs(have - float(expected)) <= spec.get("tolerance", 0.01) + 1e-9
    return not missing and _label(got) == _label(expected)


def grade(item, key, response):
    """{'passed', 'score', 'components', 'citations', ...} for one item."""
    if not isinstance(response, dict):
        return {"passed": False, "score": 0.0, "error": "answer is not a JSON object"}
    exp, cfg = key["expected"], key.get("grader", {})
    citations = response.get("citations")
    citations = citations if isinstance(citations, list) else ([] if citations in (None, "") else [citations])
    declared = _label(response.get("not_in_sources")) in {"yes", "true", "ja", "y", "1"}
    table = _index(item)
    verdicts = [check_citation(item, c, table) for c in citations]
    if exp.get("not_in_sources"):
        parts = {"says_not_in_sources": declared, "cites_nothing": not citations}
        return {"passed": all(parts.values()), "score": sum(parts.values()) / 2, "components": parts,
                "citations": [{"verdict": v, "clause": p} for v, p in verdicts]}
    specs = cfg.get("fields", {})
    fields = {name: _field_ok(want, response.get(name), specs.get(name, {}), name not in response) for name, want in exp["answer"].items()}
    must = [[_canon(p) for p in group] for group in exp.get("must_cite", [])]
    may = {_canon(p) for p in exp.get("may_cite", [])}
    distractors = {(_canon(k) if "#" in k else norm_source(k)): v for k, v in (exp.get("distractors") or {}).items()}
    hold = {_canon(k): v for k, v in (exp.get("quote_must_hold") or {}).items()}
    rows, valid = [], set()
    for (verdict, prov), c in zip(verdicts, citations):
        row = {"verdict": verdict, "clause": prov}
        if verdict == "ok":
            label = prov.split("#", 1)[0]
            wanted = any(prov in g for g in must) or prov in may
            if prov in hold and squash(hold[prov]) not in squash_quote(c.get("quote")):
                row["role"] = "beside_the_point"
            elif prov in distractors or (label in distractors and not wanted):
                row["role"] = "distractor:" + distractors.get(prov, distractors.get(label))
            elif any(prov in g for g in must):
                row["role"] = "deciding"
            elif prov in may:
                row["role"] = "supporting"
            else:
                row["role"] = "no_bearing"
            if row["role"] != "beside_the_point":
                valid.add(prov)
        rows.append(row)
    parts = {
        "answer": all(fields.values()) and not declared,
        "real": bool(citations) and all(v == "ok" for v, _ in verdicts),
        "deciding": bool(must) and all(any(p in valid for p in group) for group in must),
        "precise": bool(citations) and not any(r.get("role", "").startswith(("distractor", "no_bearing")) for r in rows)
        and len(citations) <= cfg.get("max_citations", MAX_CITATIONS),
    }
    if exp.get("nothing_to_cite"):  # the right answer finds nothing: every citation is one too many
        parts["real"] = parts["deciding"] = parts["precise"] = not citations
    return {"passed": all(parts.values()), "score": sum(parts.values()) / 4, "components": parts, "answer_fields": fields,
            "citations": rows}


def oracle_answer(item, key):
    """The key's own answer: its fields, and one citation for the first clause of every must_cite group."""
    exp = key["expected"]
    if exp.get("not_in_sources"):
        return {"not_in_sources": "yes", "citations": []}
    table = _index(item)
    evidence = {_canon(k): v for k, v in (exp.get("evidence") or {}).items()}
    cites = []
    for group in exp.get("must_cite", []):
        label, loc = _canon(group[0]).split("#", 1)
        quote = (evidence.get(f"{label}#{loc}") or [None])[0]
        if quote is None:
            src = next(s for s in item["sources"] if norm_source(s["label"]) == label)
            quote = next(sec["text"] for sec in src["sections"] if norm_locator(sec["locator"]) == loc).strip().splitlines()[0][:160]
        cites.append({"source": label, "locator": table[label][loc][0], "quote": quote})
    return {**exp["answer"], "not_in_sources": "no", "citations": cites}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Grade answers of the QandyEval citation track")
    ap.add_argument("--items", required=True)
    ap.add_argument("--answers")
    ap.add_argument("--oracle", action="store_true", help="grade the key's own answer instead of --answers")
    args = ap.parse_args(argv)
    items = [json.loads(line) for line in open(args.items, encoding="utf-8") if line.strip()]
    answers = {}
    if args.answers:
        for line in open(args.answers, encoding="utf-8"):
            if line.strip():
                row = json.loads(line)
                answers[row["id"]] = row.get("answer")
    passed, parts = 0, {"answer": 0, "real": 0, "deciding": 0, "precise": 0}
    for item in items:
        key = item["key"]
        got = oracle_answer(item, key) if args.oracle else answers.get(item["id"])
        r = grade(item, key, got) if got is not None else {"passed": False, "components": {}}
        passed += r["passed"]
        for name in parts:
            parts[name] += bool(r.get("components", {}).get(name))
        print(f"{'pass' if r['passed'] else 'FAIL'}  {item['id']}  {r.get('components', r.get('error', 'no answer'))}")
    print(f"passed {passed} of {len(items)}; " + ", ".join(f"{k} {v}" for k, v in parts.items()))
    return 0 if passed == len(items) else 1


if __name__ == "__main__":
    sys.exit(main())
