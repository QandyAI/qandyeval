# QandyEval results, 17 November 2026 (Qwen 4 35B-A3B, 4-bit, added 6 December 2026; Inkling 2 Mini added 8 December 2026, its second and third runs 14 December 2026; Muse Ember 1.1 added 9 December 2026; DeepSeek V4.1 Flash added 11 December 2026, changed to its newer version 16 December 2026; Kimi K3.1 added 13 December 2026; GPT-6.3 Astra added 14 December 2026, changed to the marks of the judges of the other models 25 December 2026; Muse Glimmer 1.5 30B, 4-bit, added 20 December 2026; Claude Opus 5.6 added 25 December 2026)

Scores are 0 to 100 on "fully correct". Overall = 0.2 x core + 0.5 x hard + 0.3 x expert. Combined = 0.6 x agentic + 0.4 x text.
A hard or expert item counts only when it is fully correct in all three runs; the core tier is one run. Qwen 4 35B-A3B,
Muse Ember 1.1, DeepSeek V4.1 Flash and Kimi K3.1 have one run of each tier (see their sections).
GPT-6.3 Astra's figures are not on the same footing as the others: its run was not audited (see its section).

The hard and expert tiers below are the rebuilt set: 20 cases (two per domain at each level) and 60 questions, on cases
and questions no run had seen. They replace the pilot set of the first results (15 November), which are kept at the end
of this file. Read "Limits of these results" in the [README](README.md) before quoting any figure.

## Claude Opus 5.6

Run on 24 and 25 December 2026 in the same way as the two Claude models below, three runs of the hard and expert tiers.
Its core tier is on set version 2026-12-19 (see "Run details"). Taken alone, its three hard and expert runs would give an
overall of 68, 70 and 67; the figures below count an item only when it is right in all three.

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 92 | 45 | 10 | 44 |
| Corporate tax & accounting | 96 | 70 | 70 | 75 |
| Save | 77 | 55 | 40 | 55 |
| Trading | 98 | 90 | 30 | 74 |
| Insurance | 92 | 60 | 40 | 60 |
| **All** | 93 | 64 | 38 | **62** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 90 | 50 | 0 | 43 |
| Corporate tax & accounting | 95 | 50 | 50 | 59 |
| Save | 70 | 50 | 50 | 54 |
| Trading | 100 | 100 | 0 | 70 |
| Insurance | 96 | 50 | 0 | 44 |
| **All** | 92 | 60 | 20 | **54** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 95 | 38 | 25 | 45 |
| Corporate tax & accounting | 97 | 100 | 100 | 99 |
| Save | 89 | 62 | 25 | 57 |
| Trading | 96 | 75 | 75 | 79 |
| Insurance | 87 | 75 | 100 | 85 |
| **All** | 93 | 70 | 65 | **73** |

## Claude Fable 5.2

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 92 | 55 | 20 | 52 |
| Corporate tax & accounting | 94 | 60 | 30 | 58 |
| Save | 80 | 20 | 30 | 35 |
| Trading | 98 | 90 | 30 | 74 |
| Insurance | 84 | 55 | 50 | 59 |
| **All** | 90 | 56 | 32 | **56** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 90 | 50 | 0 | 43 |
| Corporate tax & accounting | 94 | 50 | 0 | 44 |
| Save | 74 | 0 | 50 | 30 |
| Trading | 100 | 100 | 0 | 70 |
| Insurance | 86 | 50 | 50 | 57 |
| **All** | 90 | 50 | 20 | **49** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 94 | 62 | 50 | 65 |
| Corporate tax & accounting | 95 | 75 | 75 | 79 |
| Save | 89 | 50 | 0 | 43 |
| Trading | 94 | 75 | 75 | 79 |
| Insurance | 81 | 62 | 50 | 62 |
| **All** | 91 | 65 | 50 | **66** |

## Claude Opus 5.5

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 83 | 55 | 20 | 50 |
| Corporate tax & accounting | 89 | 30 | 30 | 42 |
| Save | 77 | 20 | 30 | 34 |
| Trading | 98 | 80 | 20 | 66 |
| Insurance | 78 | 25 | 20 | 34 |
| **All** | 85 | 42 | 24 | **45** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 84 | 50 | 0 | 42 |
| Corporate tax & accounting | 89 | 0 | 0 | 18 |
| Save | 70 | 0 | 50 | 29 |
| Trading | 100 | 100 | 0 | 70 |
| Insurance | 81 | 0 | 0 | 16 |
| **All** | 85 | 30 | 10 | **35** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 82 | 62 | 50 | 63 |
| Corporate tax & accounting | 90 | 75 | 75 | 78 |
| Save | 88 | 50 | 0 | 42 |
| Trading | 96 | 50 | 50 | 59 |
| Insurance | 72 | 62 | 50 | 61 |
| **All** | 85 | 60 | 45 | **60** |

## Counts behind the rebuilt hard and expert tiers

| | Claude Opus 5.6 | Claude Fable 5.2 | Claude Opus 5.5 |
|---|---|---|---|
| Hard cases right in all three runs (of 10) | 6 | 5 | 3 |
| Expert cases right in all three runs (of 10) | 2 | 2 | 1 |
| Hard questions right in all three runs (of 40) | 28 | 26 | 24 |
| Expert questions right in all three runs (of 20) | 13 | 10 | 9 |
| Share of answer fields right in hard cases (partial credit, not the score) | 94 | 96 | 92 |
| Share of answer fields right in expert cases (partial credit, not the score) | 95 | 94 | 86 |

A case counts only when every deliverable is right in all three runs, so a case missed by one field counts as missed.

## Qwen 4 35B-A3B, 4-bit (rebuilt hard and expert tiers, one run)

A 4-bit build (unsloth's UD-Q4_K_XL GGUF) on one RTX 3090 Ti with llama.cpp, thinking off: these are the scores of that
build, not of the full-precision model. Its hard and expert tiers are **one run**, not three; with three runs a figure
could only stay the same or fall. Run 4 to 6 December 2026.

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 14 | 0 | 0 | 3 |
| Corporate tax & accounting | 18 | 0 | 0 | 4 |
| Save | 15 | 5 | 0 | 6 |
| Trading | 36 | 0 | 0 | 7 |
| Insurance | 29 | 0 | 0 | 6 |
| **All** | 22 | 1 | 0 | **5** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 16 | 0 | 0 | 3 |
| Corporate tax & accounting | 13 | 0 | 0 | 3 |
| Save | 0 | 0 | 0 | 0 |
| Trading | 40 | 0 | 0 | 8 |
| Insurance | 36 | 0 | 0 | 7 |
| **All** | 21 | 0 | 0 | **4** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 11 | 0 | 0 | 2 |
| Corporate tax & accounting | 24 | 0 | 0 | 5 |
| Save | 38 | 12 | 0 | 14 |
| Trading | 29 | 0 | 0 | 6 |
| Insurance | 17 | 0 | 0 | 4 |
| **All** | 23 | 2 | 0 | **6** |

Counts, one run: hard cases right 0 of 10, expert cases 0 of 10, hard questions 1 of 40, expert questions 0 of 20.
Share of answer fields right (partial credit, not the score): hard cases 28, expert cases 22.

## Inkling 2 Mini (rebuilt hard and expert tiers, three runs)

Its hard and expert tiers are three runs (3 to 14 December 2026). The first run alone was shown here from 8 to 14
December 2026: overall 7, hard 2, trading 14; by themselves the three runs give overall 7, 6 and 7. The core tier was
run from the published weights on vLLM (25 to 27 November 2026), the hard and expert cases from a 4-bit build (unsloth's
UD-Q4_K_XL GGUF) on one RTX 3090 Ti with llama.cpp, and the hard and expert questions partly from each in the first run
and from the 4-bit build in runs two and three. Its reasoning was set to "none", its lowest setting, and it still wrote
long reasoning: 53 of its 60 case runs ended when ten replies in a row reached the 16,000-token limit of a step before
any tool call.

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 14 | 0 | 0 | 3 |
| Corporate tax & accounting | 20 | 0 | 0 | 4 |
| Save | 35 | 0 | 0 | 7 |
| Trading | 42 | 5 | 0 | 11 |
| Insurance | 36 | 0 | 0 | 7 |
| **All** | 28 | 1 | 0 | **6** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 13 | 0 | 0 | 3 |
| Corporate tax & accounting | 18 | 0 | 0 | 4 |
| Save | 22 | 0 | 0 | 4 |
| Trading | 50 | 0 | 0 | 10 |
| Insurance | 48 | 0 | 0 | 10 |
| **All** | 28 | 0 | 0 | **6** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 16 | 0 | 0 | 3 |
| Corporate tax & accounting | 24 | 0 | 0 | 5 |
| Save | 55 | 0 | 0 | 11 |
| Trading | 31 | 12 | 0 | 12 |
| Insurance | 19 | 0 | 0 | 4 |
| **All** | 27 | 2 | 0 | **7** |

Counts, three runs: hard cases right in all three 0 of 10, expert cases 0 of 10, hard questions 1 of 40 (2, 1 and 2 in
the single runs), expert questions 0 of 20.
Share of answer fields right (partial credit, not the score): hard cases 9, expert cases 2.

## Muse Ember 1.1 (rebuilt hard and expert tiers, one run)

Its hard and expert tiers are **one run**, not three; with three runs a figure could only stay the same or fall. Run on
9 December 2026 through Meta's API, at the model's default reasoning, with 16,000 tokens a step. The API does not return
the reasoning, so a reply that reached the limit while still reasoning held no text and no tool call: 5 of its 20 cases
ended when ten replies in a row did, and 13 of its 60 questions have no answer.

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 35 | 5 | 0 | 10 |
| Corporate tax & accounting | 53 | 15 | 10 | 21 |
| Save | 39 | 0 | 0 | 8 |
| Trading | 81 | 25 | 10 | 32 |
| Insurance | 48 | 5 | 0 | 12 |
| **All** | 51 | 10 | 4 | **16** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 32 | 0 | 0 | 6 |
| Corporate tax & accounting | 57 | 0 | 0 | 11 |
| Save | 22 | 0 | 0 | 4 |
| Trading | 95 | 0 | 0 | 19 |
| Insurance | 58 | 0 | 0 | 12 |
| **All** | 53 | 0 | 0 | **11** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 39 | 12 | 0 | 14 |
| Corporate tax & accounting | 49 | 38 | 25 | 36 |
| Save | 66 | 0 | 0 | 13 |
| Trading | 60 | 62 | 25 | 51 |
| Insurance | 33 | 12 | 0 | 13 |
| **All** | 48 | 25 | 10 | **25** |

Counts, one run: hard cases right 0 of 10, expert cases 0 of 10, hard questions 10 of 40, expert questions 2 of 20.
Share of answer fields right (partial credit, not the score): hard cases 60, expert cases 36.

A second run on the same day with 64,000 tokens a step, everything else unchanged, is not part of the tables above:
core 52, hard 9, expert 6, overall 17 (agentic 56 / 0 / 0, text 47 / 22 / 15). Counts: hard cases right 0 of 10, expert
cases 0 of 10, hard questions 9 of 40, expert questions 3 of 20. Share of answer fields right: hard cases 68, expert
cases 63. No agent step and 6 of its 429 question replies reached that limit.

## DeepSeek V4.1 Flash (rebuilt hard and expert tiers, one run)

Its hard and expert tiers are **one run**, not three; with three runs a figure could only stay the same or fall. Run on
15 and 16 December 2026 through a hosted API (Morph), the host's newer version of the model (`morph-dsv41flash-1214`),
at the model's default reasoning, with 16,000 tokens a step. A reply that reached the limit while still reasoning held
no text and no tool call: all 20 of its cases ended when ten replies in a row did, and 108 of the 113 case deliverables
have no answer. Every question has an answer.

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 32 | 0 | 0 | 6 |
| Corporate tax & accounting | 50 | 15 | 10 | 20 |
| Save | 61 | 5 | 0 | 15 |
| Trading | 62 | 20 | 20 | 28 |
| Insurance | 49 | 5 | 10 | 15 |
| **All** | 50 | 9 | 8 | **17** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 23 | 0 | 0 | 4 |
| Corporate tax & accounting | 48 | 0 | 0 | 10 |
| Save | 56 | 0 | 0 | 11 |
| Trading | 65 | 0 | 0 | 13 |
| Insurance | 56 | 0 | 0 | 11 |
| **All** | 49 | 0 | 0 | **10** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 46 | 0 | 0 | 9 |
| Corporate tax & accounting | 53 | 38 | 25 | 37 |
| Save | 69 | 12 | 0 | 20 |
| Trading | 58 | 50 | 50 | 52 |
| Insurance | 38 | 12 | 25 | 21 |
| **All** | 52 | 22 | 20 | **28** |

Counts, one run: hard cases right 0 of 10, expert cases 0 of 10, hard questions 9 of 40, expert questions 4 of 20.
Share of answer fields right (partial credit, not the score): hard cases 2, expert cases 0.

Until 16 December 2026 these tables showed the host's earlier version of the model (`morph-dsv41flash-1017`), run on 9
December 2026 under the same conditions: core 54, hard 9, expert 6, overall 17 (agentic 56 / 0 / 0, text 53 / 22 / 15);
by domain, overall: personal tax 10, corporate tax & accounting 13, Save 19, trading 27, insurance 17. Counts: hard
cases right 0 of 10, expert cases 0 of 10, hard questions 9 of 40, expert questions 3 of 20. Share of answer fields
right: hard cases 16, expert cases 3. Of its 20 cases 19 ended when ten replies in a row reached the limit, and 99 of
the 113 case deliverables had no answer.

A second run of that earlier version from 9 to 11 December with 64,000 tokens a step, everything else unchanged, is not
part of the tables above: core 58, hard 16, expert 4, overall 21 (agentic 62 / 10 / 0, text 53 / 25 / 10). Counts: hard
cases right 1 of 10, expert cases 0 of 10, hard questions 10 of 40, expert questions 2 of 20. Share of answer fields
right: hard cases 79, expert cases 69. All 20 cases finished and every item has an answer; 242 of its 5,319 agent steps
and 33 of its 429 question replies reached that limit.

## Kimi K3.1 (rebuilt hard and expert tiers, one run)

Its hard and expert tiers are **one run**, not three; with three runs a figure could only stay the same or fall. Run from
9 to 13 December 2026 through a hosted API (Morph), at the model's default reasoning, with 16,000 tokens a step: the
questions on 9 December, the agentic tasks and the cases from 11 to 13 December, one shard at a time. It finished 18 of
its 20 cases; 9 of the 113 case deliverables have no answer, all of them in the two corporate-tax cases it did not
finish. Every question has an answer.

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 58 | 35 | 0 | 29 |
| Corporate tax & accounting | 68 | 30 | 30 | 38 |
| Save | 50 | 15 | 10 | 20 |
| Trading | 70 | 20 | 20 | 30 |
| Insurance | 58 | 5 | 10 | 17 |
| **All** | 63 | 21 | 14 | **27** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 55 | 50 | 0 | 36 |
| Corporate tax & accounting | 66 | 0 | 0 | 13 |
| Save | 35 | 0 | 0 | 7 |
| Trading | 70 | 0 | 0 | 14 |
| Insurance | 69 | 0 | 0 | 14 |
| **All** | 62 | 10 | 0 | **17** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 64 | 12 | 0 | 19 |
| Corporate tax & accounting | 70 | 75 | 75 | 74 |
| Save | 73 | 38 | 25 | 41 |
| Trading | 69 | 50 | 50 | 54 |
| Insurance | 42 | 12 | 25 | 22 |
| **All** | 64 | 38 | 35 | **42** |

Counts, one run: hard cases right 1 of 10, expert cases 0 of 10, hard questions 15 of 40, expert questions 7 of 20.
Share of answer fields right (partial credit, not the score): hard cases 72, expert cases 63.

## GPT-6.3 Astra (rebuilt hard and expert tiers, three runs; not audited)

**Not on the same footing as the other sections.** Run on 14 December 2026 in a cloud sandbox, as an agent with its own
tools at extra-high reasoning effort: the core tier once (578 items: 369 text and 209 agentic; the 9 live paper-trading
items left out, as for every model) and the hard and expert tiers three times. The run kept no session records of its
solvers, so the transcript audit cannot be made. Its letters and advice answers were marked by the judge of record and
the second judge of the other sections, with the same prompt; everything else was graded by the benchmark's code.

Until 25 December 2026 this section gave the marks of two passes of GPT-6.2 Astra: overall 55 to 58, core 90, hard 51 to
57, expert 38. Those passes gave half marks where a letter names an invoice by its amount or supplier and not by its
number; our judges gave the mark. With them two more cases in corporate tax (one hard, one expert) are right in all three
runs, and the hard Save case on which the two passes differed.

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 89 | 60 | 60 | 66 |
| Corporate tax & accounting | 94 | 65 | 50 | 66 |
| Save | 80 | 55 | 20 | 50 |
| Trading | 98 | 95 | 60 | 85 |
| Insurance | 90 | 40 | 30 | 47 |
| **All** | 91 | 63 | 44 | **63** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 87 | 50 | 50 | 57 |
| Corporate tax & accounting | 94 | 50 | 50 | 59 |
| Save | 74 | 50 | 0 | 40 |
| Trading | 100 | 100 | 50 | 85 |
| Insurance | 90 | 0 | 0 | 18 |
| **All** | 90 | 50 | 30 | **52** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 93 | 75 | 75 | 79 |
| Corporate tax & accounting | 94 | 88 | 50 | 78 |
| Save | 89 | 62 | 50 | 64 |
| Trading | 96 | 88 | 75 | 85 |
| Insurance | 90 | 100 | 75 | 90 |
| **All** | 92 | 82 | 65 | **79** |

Counts, three runs: hard cases right in all three 5 of 10, expert cases 3 of 10, hard questions 33 of 40, expert
questions 13 of 20. Case deliverables right over the three runs: 298 of 339 (296 with the second judge).
Share of answer fields right (partial credit, not the score): hard cases 96, expert cases 98.

## Muse Glimmer 1.5 30B, 4-bit (rebuilt hard and expert tiers, three runs)

A 4-bit build (the INT4-Q4_K GGUF) on one RTX 3090 Ti with llama.cpp, with its reasoning set to "low", the lowest
setting its chat template allows: these are the scores of that build, not of the full-precision model. Its hard and
expert tiers are three runs. Run from 18 to 20 December 2026: the core tier on 18 and 19 December, the hard and expert
tiers on 19 and 20 December. No reply in its hard and expert tiers reached the 16,000-token limit of a step. Its core
memos and advice answers and its case letters were marked by both judges, and every score below is the same with both.

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 20 | 0 | 0 | 4 |
| Corporate tax & accounting | 28 | 0 | 0 | 6 |
| Save | 44 | 0 | 0 | 9 |
| Trading | 64 | 0 | 0 | 13 |
| Insurance | 42 | 0 | 0 | 8 |
| **All** | 36 | 0 | 0 | **7** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 26 | 0 | 0 | 5 |
| Corporate tax & accounting | 31 | 0 | 0 | 6 |
| Save | 39 | 0 | 0 | 8 |
| Trading | 80 | 0 | 0 | 16 |
| Insurance | 54 | 0 | 0 | 11 |
| **All** | 42 | 0 | 0 | **8** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 12 | 0 | 0 | 2 |
| Corporate tax & accounting | 24 | 0 | 0 | 5 |
| Save | 52 | 0 | 0 | 10 |
| Trading | 40 | 0 | 0 | 8 |
| Insurance | 25 | 0 | 0 | 5 |
| **All** | 28 | 0 | 0 | **6** |

Counts, three runs: hard cases right in all three 0 of 10 (none in any run), expert cases 0 of 10 (none in any run),
hard questions 0 of 40 (0, 2 and 2 in the single runs), expert questions 0 of 20 (none in any run).
Share of answer fields right (partial credit, not the score): hard cases 55, expert cases 56 (55 with the second judge).

## Qwen 3.8 27B (core tier, and the pilot hard and expert tiers)

**Not run on the rebuilt hard and expert tiers.** The tables below are its core tier and its result on the pilot hard
and expert tiers (second run, 16 and 17 November 2026, after the agent-loop fixes), where it had no hard or expert item
right in all three runs. The first run (15 November: overall 2, core 10) is in this file's git history.

### Combined (0.6 x agentic + 0.4 x text)

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 18 | 0 | 0 | 4 |
| Corporate tax & accounting | 19 | 0 | 0 | 4 |
| Save | 20 | 0 | 0 | 4 |
| Trading | 36 | 0 | 0 | 7 |
| Insurance | 29 | 0 | 0 | 6 |
| **All** | 24 | 0 | 0 | **5** |

### Agentic tasks only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 19 | 0 | 0 | 4 |
| Corporate tax & accounting | 18 | 0 | 0 | 4 |
| Save | 0 | 0 | 0 | 0 |
| Trading | 45 | 0 | 0 | 9 |
| Insurance | 35 | 0 | 0 | 7 |
| **All** | 23 | 0 | 0 | **5** |

### Text questions only

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 16 | 0 | 0 | 3 |
| Corporate tax & accounting | 20 | 0 | 0 | 4 |
| Save | 50 | 0 | 0 | 10 |
| Trading | 23 | 0 | 0 | 5 |
| Insurance | 20 | 0 | 0 | 4 |
| **All** | 25 | 0 | 0 | **5** |

## Run details

- Claude Fable 5.2 and Claude Opus 5.5: one blind solver per shard, extra-high reasoning effort; core tier one run (587 sampled items), hard and expert tiers three runs of 25 shards each. All 75 hard and expert transcripts of each model passed the audit.
- Claude Opus 5.6: the same setup, one blind solver per shard, extra-high reasoning effort; hard and expert tiers three runs of 25 shards each (24 and 25 December 2026), core tier one run of 84 shards (25 December 2026) on set version 2026-12-19. All 75 hard and expert transcripts and all 84 core transcripts passed the audit. Letters and advice answers: Claude Fable 5.2 as judge of record and Claude Opus 5.6 itself as cross-check, with the same prompt. The two judges differ on one core corporate-tax advice answer, which the judge of record passed and the second judge did not: its core corporate-tax text score is 97 with the judge of record, as shown, and 96 with the second judge; no combined, tier or overall figure changes.
- Letters and advice answers of Claude Fable 5.2 and Claude Opus 5.5: two independent judges with the same prompt (`docs/JUDGE_PROMPT.md`), Claude Fable 5.2 as judge of record and Claude Opus 5.5 as cross-check; both gave identical tier scores for both models on the rebuilt tiers.
- Qwen 4 35B-A3B, 4-bit: unsloth's UD-Q4_K_XL GGUF with its F16 vision projector, served by llama.cpp's llama-server (build 12973) on one RTX 3090 Ti (24 GB; the experts of 25 of its 40 layers in system memory), driven by the agent loop in `runners/` with its loop guard; thinking off, temperature 0, seed 1; 16,000 tokens a step, 120 steps per core shard, 200 per case shard, no limit on page images; text questions answered with the working written in the reply. Core tier one run (4 and 5 December), hard and expert tiers one run (5 and 6 December); a second and third hard and expert run were stopped. Of its 67 core shards 52 finished, 7 stopped at the step limit and 8 were ended by the loop guard; of its 20 case shards 8 finished, 6 stopped at the step limit and 6 were ended by the loop guard. No text reply was cut. Both judges gave identical tier scores.
- Inkling 2 Mini: two builds. Core tier (25 to 27 November): the published weights (mixed NVFP4 and MXFP8) served by vLLM on a rented GPU. Hard and expert tiers, first run: all 20 cases (3 to 8 December, paused from 4 to 6 December) and 28 of the 60 questions (3 and 4 December) from unsloth's UD-Q4_K_XL GGUF with its F16 vision projector, served by llama.cpp's llama-server (build 12949) on one RTX 3090 Ti (24 GB); the other 32 questions were answered on the rented GPU (27 November). Driven by the agent loop in `runners/` with its loop guard; reasoning set to "none" (its lowest setting, at which it still writes reasoning), temperature 1.0, seed 1 (seeds 2 and 3 in hard and expert runs two and three); 16,000 tokens a step, 120 steps per core shard, 200 per case shard, no limit on page images; text questions answered with the working written in the reply, one reply each. Of its 67 core shards 47 finished, 3 stopped at the step limit, 1 was ended by the loop guard and 16 ended after ten replies in a row without a tool call, every one of those replies at the token limit. Of the 20 case shards of its first run none finished: 18 ended after ten such replies and 2 stopped at the step limit. Text replies at the token limit: 84 of 369 in the core tier and 56 of 60 in the hard and expert tiers; for these the runner asks once for the answer in a short second request, which gave an answer for 37 and 12 of them, so 47 core items and 44 questions have no answer. Three case shards were cut off by the pause and restarted from clean copies; two of them were cut off again when the server ended a reply with nothing in it, and one of those a third time by a network outage, and each was restarted from a clean copy. Runs two and three (8 to 12 and 12 to 14 December): all 20 cases and all 60 questions of each from the same GGUF and server on the RTX 3090 Ti, up to three cases at a time. In run two three corporate-tax cases were cut off when the server's context was full and were restarted from clean copies, one of them twice (the last time alone); in run three none was cut off. Of the 20 case shards of run two 18 ended after ten replies in a row without a tool call, every one at the token limit, 1 stopped at the step limit and 1 ended after the same failing call ten times; of run three 17, none and 2, and 1 finished. The runner made its short second request for 48 and 56 of the 60 question replies, which gave an answer for 9 and 8 of them, so 39 and 48 questions have no answer.
- For Inkling 2 Mini the two judges differ on one core Save memo, which the judge of record passed and the second judge did not: its core Save score is 35 with the judge of record, as shown, and 32 with the second judge, its overall Save score 7 and 6, and its overall 6.1 and 6.0 before rounding; no tier figure in the "All" rows changes.
- Muse Ember 1.1: Meta's API (OpenAI-compatible, model `muse-ember-1.1`), driven by the agent loop in `runners/` with its loop guard; run on 9 December 2026; the model's default reasoning (no reasoning setting sent), which the API does not return; temperature 0, seed 1; 16,000 tokens a step, 120 steps per core shard, 200 per case shard, no limit on page images; text questions answered with the working written in the reply, one reply each. Of its 67 core shards 64 finished, 1 stopped at the step limit and 2 ended after ten replies in a row without a tool call, every one of those replies at the token limit. Of its 20 case shards 14 finished, 1 stopped at the step limit and 5 ended after ten such replies. Agent steps at the token limit: 86 of 1,973 in the core tier and 127 of 996 in the cases. Text replies at the token limit: 71 of 369 in the core tier and 44 of 60 in the hard and expert tiers; for these the runner asks once for the answer in a short second request (for this model with reasoning set to "minimal"; the API refuses "none"), which gave an answer for 63 and 31 of them, so 8 core questions and 13 hard and expert questions have no answer.
- For Muse Ember 1.1 the two judges differ on one core Insurance advice answer, which the judge of record passed and the second judge did not: its core Insurance text score is 33 with the judge of record, as shown, and 32 with the second judge, and its core Insurance combined score 48 and 47; no "All" row and no overall figure changes.
- Muse Ember 1.1, second run (9 December 2026, 64,000 tokens a step, otherwise as above; not in the tables): of its 67 core shards 66 finished and 1 stopped at the step limit, and all 20 case shards finished. No agent step reached the token limit; 5 of 369 core text replies and 1 of 60 hard and expert replies did, and the second request gave an answer for each. Both judges give core 52, hard 9, expert 6, overall 17.
- DeepSeek V4.1 Flash: a hosted OpenAI-compatible API (Morph, model `morph-dsv41flash-1214`, the host's newer version of the model), driven by the agent loop in `runners/` with its loop guard; run on 15 and 16 December 2026; the model's default reasoning (no reasoning setting sent), which the API returns beside the reply; temperature 0, seed 1; 16,000 tokens a step, 120 steps per core shard, 200 per case shard, no limit on page images; text questions answered with the working written in the reply, one reply each. Of its 67 core shards 49 finished, 1 stopped at the step limit and 17 ended after ten replies in a row without a tool call, every one of those replies at the token limit with nothing but reasoning. All 20 of its case shards ended after ten such replies. Agent steps at the token limit: 440 of 2,768 in the core tier and 340 of 904 in the cases. Text replies at the token limit: 45 of 369 in the core tier and 34 of 60 in the hard and expert tiers; for these the runner asks once for the answer in a short second request (with reasoning off), which gave an answer for every one of them. No answer: 55 of the 218 core agentic items and 108 of the 113 case deliverables.
- For DeepSeek V4.1 Flash the two judges give the same pass or fail on every core answer, so every figure is the same with both; its hard and expert tiers held no written answer for a judge to mark.
- DeepSeek V4.1 Flash, earlier version (model `morph-dsv41flash-1017`; run on 9 December 2026, otherwise as above; in the tables until 16 December 2026): core 54, hard 9, expert 6, overall 17. Of its 67 core shards 56 finished, 1 stopped at the step limit and 10 ended after ten replies in a row without a tool call, every one of those replies at the token limit with nothing but reasoning. Of its 20 case shards 1 finished and 19 ended after ten such replies. Agent steps at the token limit: 372 of 2,827 in the core tier and 387 of 1,054 in the cases. Text replies at the token limit: 68 of 369 in the core tier and 51 of 60 in the hard and expert tiers; for these the runner asks once for the answer in a short second request (with reasoning off), which gave an answer for every one of them. No answer: 35 of the 218 core agentic items and 99 of the 113 case deliverables. The two judges differed on two core advice answers, one in personal tax and one in corporate tax, which the second judge passed and the judge of record did not: its core text score is 53 with the judge of record and 54 with the second judge (personal tax 52 and 53, corporate tax & accounting 51 and 52), its core combined score 54 and 55 (personal tax 40 and 41, corporate tax & accounting 52 and 53), and its overall personal tax score 10 and 11; its overall is 17 with both.
- DeepSeek V4.1 Flash, earlier version, second run (9 to 11 December 2026, 64,000 tokens a step, otherwise as its first run; not in the tables): of its 67 core shards 66 finished and 1 stopped at the step limit, and all 20 case shards finished. Agent steps at the token limit: 136 of 3,300 in the core tier and 106 of 2,019 in the cases; text replies at the token limit: 23 of 369 in the core tier and 10 of 60 in the hard and expert tiers, and the second request gave an answer for each. Both judges give core 58, hard 16, expert 4, overall 21; they differ on one core Save memo, which the judge of record passed and the second judge did not (core Save 64 and 61).
- Kimi K3.1: a hosted OpenAI-compatible API (Morph, model `morph-kimik31`), driven by the agent loop in `runners/` with its loop guard; text questions run on 9 December 2026, agentic shards and cases from 11 to 13 December 2026; the model's default reasoning (no reasoning setting sent), which the API returns beside the reply; temperature 0, seed 1; 16,000 tokens a step, 120 steps per core shard, 200 per case shard, no limit on page images; text questions answered with the working written in the reply, one reply each. The agentic shards and the cases were sent one at a time, and each request waited until the host's limit on input tokens a minute allowed it and, when the host plan's daily allowance was used up, until it was renewed; the loop, the tools, the prompts and every request are otherwise those of `runners/endpoint_agent.py`. Of its 67 core shards 64 finished, 1 stopped at the step limit and 2 ended after the same failing call ten times. Of its 20 case shards 18 finished, 1 stopped at the step limit and 1 ended after the same failing call ten times. Agent steps at the token limit: 2 of 1,286 in the core tier and 1 of 658 in the cases. Text replies at the token limit: 5 of 369 in the core tier and 3 of 60 in the hard and expert tiers; for these the runner asks once for the answer in a short second request (with reasoning off), which gave an answer for every one of them. No answer: 5 of the 218 core agentic items and 9 of the 113 case deliverables.
- For Kimi K3.1 the two judges differ on three core items. Two Save memos the judge of record passed and the second judge did not: its core Save agentic score is 35 with the judge of record, as shown, and 26 with the second judge, and its core Save combined score 50 and 45. One Insurance advice answer the second judge passed and the judge of record did not: its core Insurance text score is 42 and 44, and its core Insurance combined score 58 and 59. Its core agentic score is 62 and 61 and its core combined score 63 and 62, and its overall agentic Save score 7 and 5; no hard or expert figure and no combined overall figure changes, and its overall is 27 with both.
- GPT-6.3 Astra: fresh solvers, one per blind shard, as agents with file and shell tools at extra-high reasoning effort in a cloud sandbox, run on 14 December 2026; core tier one run, hard and expert tiers three runs. The simulated systems were reached through a local relay. The run's report says that "offline code ran in a Bubblewrap/seccomp sandbox instead of Docker" and that Docker equivalence was not verified; in our Docker sandbox the nine submitted programs get the same scores. The run kept no session records of its solvers, so no transcript audit can be made. Letters and advice answers: Claude Fable 5.2 as judge of record and Claude Opus 5.5 as second judge, with the same prompt (`docs/JUDGE_PROMPT.md`), marked on 14 December 2026 and shown here since 25 December 2026; all other outputs by the benchmark's grading code, which gives on our machine the same result as the run's own report for every item. The frozen sets and the samples are those of the other runs. We have its answers; we have not seen its transcripts.
- For GPT-6.3 Astra the two judges differ on four core items. The judge of record passed one personal-tax memo and one corporate-tax advice answer that the second judge did not; the second judge passed one Save advice answer and one Insurance advice answer that the judge of record did not. The core combined scores are 89, 94, 80 and 90 in these four domains with the judge of record, as shown, and 88, 94, 81 and 91 with the second judge; no hard or expert figure and no combined overall figure changes, and its overall is 63 with both.
- Muse Glimmer 1.5 30B, 4-bit: the INT4-Q4_K GGUF of `meta-models/Muse-Glimmer-1.5-30B-GGUF` (revision 916bf4e6) with its vision projector and no draft model, served by llama.cpp's llama-server (built from master, a4e65a8) on one RTX 3090 Ti (24 GB; a 393,216-token q8_0 cache shared by 4 slots), driven by the agent loop in `runners/` with its loop guard; reasoning_effort "low" (the lowest setting its chat template allows; it cannot be switched off), temperature 0, seed 1 (seeds 2 and 3 in hard and expert runs two and three); 16,000 tokens a step, 120 steps per core shard, 200 per case shard, no limit on page images; text questions answered with the working written in the reply, one reply each. Core tier one run (18 and 19 December 2026), hard and expert tiers three runs (19 and 20 December 2026), up to three agentic shards at a time. All 67 core shards and all 20 case shards of each run finished. Agent steps at the token limit: 3 of 1,301 in the core tier and none of 1,735 in the cases. Text replies at the token limit: 2 of 369 in the core tier and none of 180 in the hard and expert tiers; for these 2 the runner asks once for the answer in a short second request, which gave an answer for neither, so 2 core questions have no answer. In run three a network outage cut off three corporate-tax cases, which were restarted from clean copies, and one question, which was asked again.
- For Muse Glimmer 1.5 30B the two judges give the same pass or fail on all 46 core memos and advice answers (both pass the same 2), and all its tables are the same with both. Claude Opus 5.5, the second judge, marked its answers on 20 December 2026, when the section was first published, and Claude Fable 5.2, the judge of record, on 21 December 2026, with the same prompt (`docs/JUDGE_PROMPT.md`).
- Qwen 3.8 27B (second run, core tier and pilot tiers): hosted OpenAI-compatible API with the agent loop in `runners/`; 120 steps per core shard, 200 per case shard, 16,000 tokens a step, at most 4 page images per request, reasoning off (the service cannot cap it), temperature 0, seeds 1, 2 and 3 for the three hard and expert runs; text questions with the working written in the reply, 6,000 tokens. 18 of its 67 core shards and 8 of its 30 case shards stopped at the step limit (27 of 30 in the first run). The run was paused for 18 hours; the 18 shards it cut off were restarted from clean copies.
- Qwen 3.8 27B (second run), text replies cut before their answer: 55 of 369 in the core tier (12 at the 6,000-token limit, 41 with the stream ended, most after about 30 minutes, 2 stopped without an answer) and 79 of 180 in the three hard and expert runs (45 at the token limit, 34 with the stream ended). For these the runner asks once for the answer in a short second request; 4 of the 55 core answers were fully right, against 87 of the 314 complete ones.
- For Qwen 3.8 27B's second run the two judges differ on one core Save memo, which the judge of record did not pass and the second judge did: its core Save score is 20 with the judge of record, as shown, and 23 with the second judge; no tier or overall figure changes.
- 9 live paper-trading items in the core sample are not run yet and are left out of every score.
- Core set version (19 December 2026): every core-tier figure above except Claude Opus 5.6's was run and graded on the core set as first frozen. Set version 2026-12-19 corrects two kinds of Hong Kong form item: the Form 2 items now show the code lists the form prints, and the BIR51 items accept both readings of box 115. One of these items is in the core sample; Claude Opus 5.6 has it right. The other figures are left as graded; the correction could change any overall score by at most 0.06 (see "Limits of these results" in the [README](README.md)).

## First results on the pilot hard and expert tiers (15 November 2026)

The pilot set had 10 cases (one per domain at each level) and 60 questions, tuned over several rounds on the answers of
both Claude models. It is replaced by the rebuilt set above; these figures are kept for the record. The full pilot
tables are in this file's git history.

### Claude Fable 5.2, pilot tiers

Combined (0.6 x agentic + 0.4 x text):

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 92 | 85 | 80 | 85 |
| Corporate tax & accounting | 94 | 90 | 90 | 91 |
| Save | 80 | 15 | 10 | 26 |
| Trading | 98 | 90 | 20 | 70 |
| Insurance | 84 | 85 | 10 | 62 |
| **All** | 90 | 73 | 42 | **67** |

### Claude Opus 5.5, pilot tiers

Combined (0.6 x agentic + 0.4 x text):

| Domain | Core | Hard | Expert | Overall |
|---|---|---|---|---|
| Personal tax | 83 | 25 | 20 | 35 |
| Corporate tax & accounting | 89 | 25 | 30 | 39 |
| Save | 77 | 15 | 0 | 23 |
| Trading | 98 | 80 | 10 | 63 |
| Insurance | 78 | 15 | 10 | 26 |
| **All** | 85 | 32 | 14 | **37** |

On the pilot set Claude Fable 5.2 had 4 of 5 hard cases and 2 of 5 expert cases right in all three runs, Claude Opus 5.5
1 and 0. Two keys of the pilot were found at fault after publication, and the figures above are left as graded:

- A notice date in the expert Hong Kong shop claim was unsupported. Claude Fable 5.2 missed only that date; without it
  its pilot overall would have been about 70.
- The VAT cut-off in the French year-end case put a deduction on the January return; the official guidance puts it on
  the December return. Claude Fable 5.2 answered as the key at both levels; with the key corrected its pilot overall
  would have been about 58 (worked out by arithmetic, not regraded).

The rebuilt tiers drop the date and correct the cut-off.
