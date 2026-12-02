# Citation track (pilot)

Can a model support its answer with citations that are real and right?

This is a pilot beside the benchmark. **It is not part of any score in this repository**, and whether it enters the
score of a later edition is not decided.

## What an item asks

An item gives a question and a small, closed set of sources printed in the prompt. Each source has a label (S1, S2)
and every clause or section its own number. The model answers and supports the answer with citations:

    {"source": "S1", "locator": "4.2", "quote": "words copied from that clause"}

Three kinds of item so far, in English and German:

| Kind | Sources | What is asked |
|---|---|---|
| Policy clauses | A home contents policy with numbered clauses; in some items an endorsement, or last year's policy beside this year's | Is the claim paid, how much, and on which clauses does that rest |
| Law | Sections of UK and German statute, word for word as the official publishers give them, the right section beside near misses; in some items an older text of the same section, or no answer in the sources at all | A figure, a period or a duty, and the section it comes from |
| Comparing two policies | The renewal and the expiring policy, the issued policy and the accepted quote, or two offers and one stated loss | Which terms differ, which changes are worse for the policyholder, the change in premium; or what each offer would pay |

The policies are written for the benchmark; no insurer's wording is copied. The people, addresses and document
numbers are simulated. In the comparison of two offers the model is told to say what each would pay and not which to
choose.

## How an item is graded

By code, with no judge. An item is passed only when all four hold:

1. **Answer.** The answer fields are right.
2. **Real.** Every citation names a source and a clause that exist, and its quote stands in that clause word for word.
   Capital letters, spacing and the form of quotation marks and dashes do not count. A quote has at least 20
   characters, or is one whole line of the clause.
3. **Deciding.** Every clause the answer rests on is cited.
4. **Precise.** Nothing else is cited: no clause without bearing on the question, no text that was replaced or is not
   yet in force, no rule for another kind of case.

Where the sources do not answer the question, the item is passed only when the model says so and cites nothing. Each
citation also gets a verdict of its own, so a run can report how many citations were invented.

## Where the keys come from

- **Policy items and comparisons** are made by a generator. It builds the policy and the case together, so it knows
  which clauses decide the case and which terms differ. A test finds the differences a second way, by laying the two
  printed documents side by side.
- **Law items**: a language model drafted the questions. The answer is read off the official text, and the build
  refuses an item whose answer does not stand in that text word for word. These items have not yet been reviewed by a
  licensed professional.

## What is here

| File | What it is |
|---|---|
| [`grade_cited.py`](grade_cited.py) | The grader, one file, standard library only |
| [`citation_samples.jsonl`](citation_samples.jsonl) | Twelve sample items with their answer keys: eight policy items and four comparisons, in English and German |

    python3 grade_cited.py --items citation_samples.jsonl --oracle             # the key's own answer: passes 12 of 12
    python3 grade_cited.py --items citation_samples.jsonl --answers answers.jsonl

Each line of the sample file is one item: its `prompt` (what the model reads), its `sources` in structured form (what
the grader checks a citation against), its `answer_format`, and its `key`. In a key, `must_cite` lists groups of
clauses, one of each group to be cited; `may_cite` lists clauses that may be cited without fault; `distractors` marks
texts that mislead. An answers file has one line an item:

    {"id": "<item id>", "answer": {<the fields of answer_format>, "not_in_sources": "no", "citations": [...]}}

The samples come from seeds that no test set uses. Law items are not sampled yet.

## What is held back

The test items and their keys, the generators, and the law questions, so that they do not end up in training data.

## Limits

- The sources are printed in the prompt, so the pilot tests citing and choosing among a few texts. It does not test
  finding a source in a library.
- Two countries, two languages, one kind of policy.
- In a first trial a frontier model passed every item. The pilot is there to measure smaller models and to be the base
  for harder items.
- The items were written with the help of a model from the same family as models that will be measured on them.
