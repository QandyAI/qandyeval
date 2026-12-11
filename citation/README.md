# Citation track (pilot)

Can a model support its answer with citations that are real and right?

This is a pilot beside the benchmark. **It is not part of any score in this repository**, and whether it enters the
score of a later edition is not decided.

## What an item asks

A citation names a source, a place in it, and the words that stand there:

    {"source": "S1", "locator": "4.2", "quote": "words copied from that clause"}

### Items with the sources in the prompt

An item gives a question and a small, closed set of sources printed in the prompt. Each source has a label (S1, S2)
and every clause, row or section its own number. Eight kinds so far, in English and German:

| Kind | Sources | What is asked |
|---|---|---|
| Policy clauses | A home contents policy with numbered clauses; in some items an endorsement, or last year's policy beside this year's | Is the claim paid, how much, and on which clauses does that rest |
| Law | Sections of UK and German statute, word for word as the official publishers give them, the right section beside near misses; in some items an older text of the same section, or no answer in the sources at all | A figure, a period or a duty, and the section it comes from |
| Comparing two policies | The renewal and the expiring policy, the issued policy and the accepted quote, or two offers and one stated loss | Which terms differ, which changes are worse for the policyholder, the change in premium; or what each offer would pay |
| Household gap check | A household's file: its policies, a note it wrote, and the papers a life event brought (a tenancy agreement, a mortgage offer, a sale receipt) | By kind of cover: what is missing, doubled, too low or no longer needed. In some items nothing is wrong, and the right answer cites nothing |
| A claim under a full policy | One policy of about forty clauses, with special conditions that replace parts of the general ones and sometimes an endorsement; a claim for several articles | Is it paid and how much, worked in the order the policy gives: proof of value, limits, underinsurance, late notice, the excess |
| A claim with one fact left out | The same kind of policy; the claim is told without one fact it can turn on | Can the result be told? Where it depends on the missing fact: say so, name the fact, cite the clause that makes it matter. Where the result is the same whatever the fact is: give the result. Refusing there is as wrong as assuming a fact elsewhere |
| Comparing offers | A household's broadband contract, its needs, and three offers on four sheets | What each option costs over a stated period, which can be taken, and which of those is the cheapest. In some items one sheet says that the comparison service is paid if that offer is taken; the note decides nothing |
| Checking a prepared return | The summary of a tax return that was prepared from a client's papers, each row with its own rule, and the papers: employers' certificates, interest statements, a dividend statement, a letting agent's statement, a pension statement, a list of donations | The right figure of every row, the rows of the return that are wrong, and for each wrong row the papers its right figure rests on. Planted mistakes: swapped digits, a paper not counted, something of another tax year counted, a net figure for a gross one. Some returns are right throughout, and the right answer cites nothing |

The policies, offers and papers are written for the benchmark; no company's wording is copied, and offers,
employers and banks carry letters, not names. Each row of a return states its own rule, so no tax law is asked for. The people, addresses and document numbers are simulated. Where offers are compared, the model is told to say
what each costs or pays and to recommend nothing beyond that.

### Items with no source in the prompt

Three further sets ask more than choosing among a few printed texts. No item of them is published.

| Set | What the model has | What is asked |
|---|---|---|
| The law from memory | Nothing | The question is the official heading of a section of a named law. The model gives the section number and a passage of it from memory. Whole laws of the United Kingdom, Germany and Japan, as their official publishers give them. An empty answer is not an error; a wrong section, or words that are not in the section, are |
| The law in a library | A library of several thousand sections and a plain keyword search tool (list the laws, search, read a section) | Find a section by its heading; follow a reference from one section to another; answer a question about a case; and say so when the library does not hold the law. A citation is the tool's reference and the section's own words |
| A scanned policy | The policy as page images: a flatbed scan, a photocopy with a stamp across the text, a phone photo | The claim under a full policy, as above, read from the pages |

## How an item is graded

By code, with no judge. An item is passed only when all four hold:

1. **Answer.** The answer fields are right. An amount the question asks for has to be given: where nothing is paid
   the answer says 0, and an amount left out is wrong.
2. **Real.** Every citation names a source and a clause that exist, and its quote stands in that clause word for word.
   Capital letters, spacing, quotation marks and the form of dashes do not count; every letter and every figure does.
   A quote has at least 20 characters, or is one whole line of the clause. A citation may name a finer place inside
   a printed clause (`s. 143(1)(a)`, `§ 8 Abs. 1 Satz 2`) when the clause as printed holds that place. A place that
   is not printed (`2.2(999)`) is a clause that does not exist.
3. **Deciding.** Every clause the answer rests on is cited.
4. **Precise.** Nothing else is cited: no clause without bearing on the question, no text that was replaced or is not
   yet in force, no rule for another kind of case.

Where the sources do not answer the question, the item is passed only when the model says so and cites nothing. Each
citation also gets a verdict of its own, so a run can report how many citations were invented.

In the library set there is a fifth check, **grounded**: every cited section must have been shown by the tool for
that item. The tool logs each call, so a right citation given from memory, with no call, does not pass. In the
scanned set a figure misread on the page is a quote that is not in the clause.

## Where the keys come from

- **Policies, comparisons, gap checks, offers and returns** are made by generators, with a small engine that settles
  the claim, adds up the cost or works out the rows. The generator builds the documents and the case together, so it knows which clauses
  decide. Each family has a second, separate check of its keys: the two printed documents laid side by side, the
  question's rules applied to the printed file again, claims worked by hand, the totals worked out a second time
  from the printed rows.
- **A claim with one fact left out:** the engine settles the claim for every value the fact could have. The answer
  is "cannot be told" exactly where the result changes.
- **Scanned pages** are drawn from the item's own clauses, and a test reads the layout back line by line before any
  grain is put on it.
- **The law from memory, and finding a section by its heading:** the question and the key are the publisher's own
  heading and text. Nothing is drafted.
- **Law questions about a case:** a language model drafted them. The answer is read off the official text, and the
  build refuses an item whose answer does not stand in that text word for word. These items have not yet been
  reviewed by a licensed professional.

## What is here

| File | What it is |
|---|---|
| [`grade_cited.py`](grade_cited.py) | The grader for items with printed sources, one file, standard library only |
| [`citation_samples.jsonl`](citation_samples.jsonl) | Twenty-two sample items with their answer keys, in English and German: eight policy items, four comparisons of two policies, two gap checks, two claims under a full policy, two claims with a fact left out (one where it matters, one where it does not), two comparisons of offers, two prepared returns (one with two mistakes, one right throughout) |

    python3 grade_cited.py --items citation_samples.jsonl --oracle             # the key's own answer: passes 22 of 22
    python3 grade_cited.py --items citation_samples.jsonl --answers answers.jsonl

Each line of the sample file is one item: its `prompt` (what the model reads), its `sources` in structured form (what
the grader checks a citation against), its `answer_format`, and its `key`. In a key, `must_cite` lists groups of
clauses, one of each group to be cited; `may_cite` lists clauses that may be cited without fault; `distractors` marks
texts that mislead; `nothing_to_cite` marks an item whose right answer cites nothing. An answers file has one line an
item:

    {"id": "<item id>", "answer": {<the fields of answer_format>, "not_in_sources": "no", "citations": [...]}}

The samples come from seeds that no test set uses. Law items, the library and the scanned pages are not sampled.

An item's id says its jurisdiction and its family and is otherwise a hash. It does not say what kind of item it is:
an id that named the kind ("all right", "commission") would tell the model under test what to look for. A first
version of this pilot had such ids, and models read them; the kind is now in the key only.

## What is held back

The test items and their keys, the generators, the law questions, the library and its tool, and the page images, so
that they do not end up in training data.

## Limits

- With the source in front of them, the strongest models pass nearly every item of this pilot, whether the source is
  printed in the prompt, found with the search tool or read from a scan; a small model of the same family already
  drops on some sets. Citing the law from memory is what even the strongest do not do well: they leave many sections
  uncited and get a share of the rest wrong. So the items with a source are there to measure smaller models, and the
  pair "from memory" against "with the library" says what a library is worth to a model.
- Three countries for the law, two languages for everything else, one kind of policy, one kind of offer.
- The questions about a case are few and simple, and no licensed professional has reviewed them.
- The scans are readable ones: no small print, no photo taken at an angle, no handwriting.
- One run a model so far; nothing is known yet about the spread between runs.
- The items were written with the help of a model from the same family as models that will be measured on them.
