# QandyEval

**A benchmark for financial AI agents that have to finish the work, not just answer questions about it.**

QandyEval tests whether a model can do the jobs a personal financial agent is trusted with: fill in the official tax
form, file the insurance claim, close the books, cancel the contract in time, place the order within the rules. It
covers five domains in nine jurisdictions, and every answer is graded against an audited answer key.

It is built by [QANDY](https://qandy.ai), the company behind QANDY SAVE and the QANDY 2.0 model.
Results are also shown at [qandy.ai/qandyeval](https://qandy.ai/qandyeval/).

## Results (17 November 2026; Qwen 4 35B-A3B added 6 December 2026, Inkling 2 Mini 8 December 2026 and its second and third runs 14 December 2026, Muse Ember 1.1 9 December 2026, DeepSeek V4.1 Flash 11 December 2026 and its newer version 16 December 2026, Kimi K3.1 13 December 2026, GPT-6.3 Astra 14 December 2026, Muse Glimmer 1.5 30B 20 December 2026, Claude Opus 5.6 25 December 2026)

Overall score, 0 to 100. Higher is better.

| Domain | Claude Opus 5.6 | Claude Fable 5.2 | Claude Opus 5.5 | Qwen 3.8 27B* | Qwen 4 35B-A3B, 4-bit† | Inkling 2 Mini‡ | Muse Ember 1.1§ | DeepSeek V4.1 Flash¶ | Kimi K3.1‖ | GPT-6.3 Astra# | Muse Glimmer 1.5 30B, 4-bit\*\* |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Personal tax | 44 | 52 | 50 | 4 | 3 | 3 | 10 | 6 | 29 | 65 | 4 |
| Corporate tax & accounting | 75 | 58 | 42 | 4 | 4 | 4 | 21 | 20 | 38 | 42 | 6 |
| Save | 55 | 35 | 34 | 4 | 6 | 7 | 8 | 15 | 20 | 34–49 | 9 |
| Trading | 74 | 74 | 66 | 7 | 7 | 11 | 32 | 28 | 30 | 85 | 13 |
| Insurance | 60 | 59 | 34 | 6 | 6 | 7 | 12 | 15 | 17 | 47 | 8 |
| **Overall** | **62** | **56** | **45** | **5** | **5** | **6** | **16** | **17** | **27** | **55–58** | **7** |

By tier:

| Tier (weight) | Claude Opus 5.6 | Claude Fable 5.2 | Claude Opus 5.5 | Qwen 3.8 27B* | Qwen 4 35B-A3B, 4-bit† | Inkling 2 Mini‡ | Muse Ember 1.1§ | DeepSeek V4.1 Flash¶ | Kimi K3.1‖ | GPT-6.3 Astra# | Muse Glimmer 1.5 30B, 4-bit\*\* |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Core (20%) | 93 | 90 | 85 | 24 | 22 | 28 | 51 | 50 | 63 | 90 | 36 |
| Hard (50%) | 64 | 56 | 42 | 0 | 1 | 1 | 10 | 9 | 21 | 51–57 | 0 |
| Expert (30%) | 38 | 32 | 24 | 0 | 0 | 0 | 4 | 8 | 14 | 38 | 0 |

Claude Opus 5.6 was run on 24 and 25 December 2026 in the same way as the other two Claude models. Two things differ.
The hard and expert cases were hardened on rules that Claude Fable 5.2 and Claude Opus 5.5 got wrong, not on its own
errors, so part of its lead over them may come from that. And its core tier was run on set version 2026-12-19, in which
one item of the sample is corrected (see the limits below).

\* Qwen 3.8 27B has not been run on the rebuilt hard and expert tiers. Its figures are its core tier and its result on
the pilot hard and expert tiers, where it had no item right in all three runs.

† Qwen 4 35B-A3B was run as a 4-bit build (the UD-Q4_K_XL GGUF) on one RTX 3090 Ti with llama.cpp, thinking off: these
are the scores of that build, not of the full-precision model. It was run on the rebuilt hard and expert tiers, one run
instead of three; with three runs a figure could only stay the same or fall. It had no hard or expert case right and 1
of the 60 hard and expert questions.

‡ Inkling 2 Mini was run three times on the rebuilt hard and expert tiers. Its reasoning was set to "none", its lowest
setting, and it still wrote long reasoning: in 53 of its 60 case runs ten replies in a row reached the 16,000-token
limit of a step before any tool call, which ended the case, and 44, 39 and 48 of the 60 questions have no answer in the
three runs. Its core tier was run from the published weights on vLLM, its cases from a 4-bit build (the UD-Q4_K_XL GGUF)
on one RTX 3090 Ti with llama.cpp, its questions partly from each in the first run and from the 4-bit build in runs two
and three. It had no hard or expert case right in any run and 1 of the 60 hard and expert questions right in all three
(2, 1 and 2 in the single runs).

§ Muse Ember 1.1 was run through Meta's API on the rebuilt hard and expert tiers, one run instead of three; with three
runs a figure could only stay the same or fall. It reasons before every reply and the API does not return that
reasoning, so a reply that reached the 16,000-token limit of a step while still reasoning held no text and no tool
call: 5 of its 20 cases ended when ten replies in a row did, and 13 of its 60 questions have no answer. A second run
with 64,000 tokens a step, outside the conditions of these tables, scored 17 (see the limits below). It had no hard or
expert case right and 12 of the 60 hard and expert questions.

¶ DeepSeek V4.1 Flash was run through a hosted API (Morph) on the rebuilt hard and expert tiers, one run instead of
three; with three runs a figure could only stay the same or fall. The column shows the host's newer version of the model
(`morph-dsv41flash-1214`), run on 15 and 16 December 2026. Until 16 December 2026 it showed the host's earlier version
(`morph-dsv41flash-1017`), which scored 17 as well (core 54, hard 9, expert 6). It reasons before every reply, and a
reply that reached the 16,000-token limit of a step while still reasoning held no text and no tool call: all 20 of its
cases ended when ten replies in a row did, so 108 of the 113 case deliverables have no answer. A second run of the
earlier version with 64,000 tokens a step, outside the conditions of these tables, finished all 20 cases and scored 21
(see the limits below). In the run shown it had no hard or expert case right and 13 of the 60 hard and expert questions.

‖ Kimi K3.1 was run through a hosted API (Morph) on the rebuilt hard and expert tiers, one run instead of three; with
three runs a figure could only stay the same or fall. Its agentic work was sent one shard at a time, each request held
back to the host's limit on input tokens a minute, which changes nothing the model is shown. It finished 18 of its 20
cases; the two it did not finish, both in corporate tax, left 9 of the 113 case deliverables without an answer. It had
1 of the 10 hard cases fully right, no expert case, and 22 of the 60 hard and expert questions.

\# GPT-6.3 Astra's figures are not on the same footing as the other columns. It was run in a cloud sandbox, as an agent
with its own tools at extra-high reasoning effort, on the same frozen core sample and the same rebuilt hard and expert
tiers, three runs. Its solver transcripts were not put through the transcript audit, so it is not shown that its
solvers kept the run rules (no web, no code, no calculator). Its letters and advice answers were marked by two passes
of GPT-6.2 Astra, a model of its own family, not by the two judges of the other columns. The two passes differ on one
hard Save case and two core questions, and each figure is given as the range of the two; where one number is shown,
both passes give it. With one pass it had 3 of the 10 hard cases right in all three runs, with the other 4; with both,
2 of the 10 expert cases and 46 of the 60 hard and expert questions. We checked that it ran the same frozen sets,
samples and grading code (their fingerprints match ours) and that its scores follow from its reported counts; we
have not seen its answers, its transcripts or its judges' notes.

\*\* Muse Glimmer 1.5 30B was run as a 4-bit build (the INT4-Q4_K GGUF) on one RTX 3090 Ti with llama.cpp, with its
reasoning set to "low", the lowest setting its chat template allows: these are the scores of that build, not of the
full-precision model. It was run three times on the rebuilt hard and expert tiers, where no reply reached the
16,000-token limit of a step. It had no hard or expert case right in any run and none of the 60 hard and expert
questions right in all three (0, 2 and 2 in the single runs).

The hard and expert tiers were rebuilt on fresh cases and replace the pilot set of the first results (15 November),
on which Claude Fable 5.2 had 67 and Claude Opus 5.5 had 37. Full tables, split into agentic tasks and text questions,
and the first results are in [RESULTS.md](RESULTS.md). Read the [limits of these numbers](#limits-of-these-results)
before quoting them. QANDY 2.0 27B results will follow.

## What is tested

**Five domains**, always reported separately:

| Domain | Examples of the work |
|---|---|
| Personal tax | Payroll withholding, annual returns, residency, investment income, pensions, filling the official return |
| Corporate tax & accounting | Taxable-income bridges, VAT and sales tax returns, withholding and treaties, incentives, bookkeeping and period close |
| Save | Finding recurring charges, comparing offers, cancellation rights and deadlines, refunds and compensation, switching providers |
| Trading | Order and market rules, costs and after-tax profit, product access, margin and risk, crypto regimes, strategy code |
| Insurance | Applications, coverage decisions, claim forms and settlements, premium rating, public health reimbursement |

**Nine jurisdictions**: United States, European Union (Germany, France, Spain, the Netherlands and Italy in depth),
United Kingdom, Mainland China, Japan, South Korea, Hong Kong SAR, Taiwan and Canada. Items are written in the local
language where the work is done in it.

**Two kinds of item**, scored apart and then combined:

- **Agentic tasks (60% of a tier).** The model works as an agent in a folder of documents and simulated systems:
  official PDF forms to fill field by field, mock web portals and desktop filing programs, a simulated ledger, a
  simulated workspace with mail and files, scanned invoices and statements to read, and programs to write.
- **Text questions (40% of a tier).** One question, one structured answer, plus advice answers marked by judges
  against fixed criteria.

**Three tiers**, with weights fixed in advance:

| Tier | Weight | What it is |
|---|---|---|
| Core | 20% | 5,932 frozen items (4,169 in the test split). A run answers a sample of 587: 369 text items and 209 agentic items; 9 live paper-trading items are not yet run. |
| Hard | 50% | Closed-book client cases and tricky questions. A case is one client's whole file: 25 to 120 documents, several linked deliverables, traps, and a letter to the client. |
| Expert | 30% | The same form as hard, with harder rules, more traps and cross-border facts. |

In the hard and expert tiers the model gets figures and conventions only: no rule notes and no calculator. The current
hard and expert set has 20 cases (two per domain at each level) and 60 questions (40 hard, 20 expert).

## How answers are scored

- **Fully correct or not.** An item counts only when every answer field is right. A case counts only when every one of
  its deliverables is right, including the letter. Partial credit is reported in the detailed reports but is not the
  headline score.
- **Right every time.** A hard or expert item counts only when it is fully correct in all three runs.
- **Tier score** = 0.6 × agentic + 0.4 × text.
- **Overall** = 0.2 × core + 0.5 × hard + 0.3 × expert.
- Scores are 0 to 100. Per-tier tables carry a 95% range; the weighted overall does not.

## Where the answer keys come from

No answer key is written by a language model. Each key is computed by a deterministic calculation engine built from
primary sources (statutes, regulations, official forms, tables and worked examples published by tax authorities,
regulators and insurers' standard-terms bodies). Every engine is then audited by an independent agent that recomputes
a sample of keys from the primary sources without using the engine. Where a source does not settle a point, such as a
rounding rule, items are generated so that the point never decides an answer.

Every item states the date whose law applies. Forms and portals are unbranded mock versions of the real ones, and all
accounts, people, companies and reference numbers are simulated. Nothing is submitted to a real authority or insurer.

## How a run works

1. **Freeze.** The item set and the harness code are hashed. A run refuses a set whose data or code has changed.
2. **Blind solving.** The run is split into shards. One solver works on each shard, inside that shard's folder only,
   under the rules in [docs/SOLVER_PROMPT.md](docs/SOLVER_PROMPT.md): no web, no code, no calculator, no reading
   outside the folder. The only network access is the run's own simulated systems on localhost.
3. **Transcript audit.** Every command a solver ran is checked afterwards. A shard whose solver left its folder, used
   the web, or ran code or a calculator is invalid.
4. **Grading.** Forms, system states and structured answers are graded by code against the keys. Letters and advice
   answers go to two independent judges with the prompt in [docs/JUDGE_PROMPT.md](docs/JUDGE_PROMPT.md); the judges
   see the answer and the criteria only.
5. **Report.** Scores by domain, by tier, and by agentic and text items.

How each model was run for the results above:

| | Claude Opus 5.6, Claude Fable 5.2, Claude Opus 5.5 | Qwen 3.8 27B | Qwen 4 35B-A3B, 4-bit | Inkling 2 Mini | Muse Ember 1.1 | DeepSeek V4.1 Flash | Kimi K3.1 | GPT-6.3 Astra | Muse Glimmer 1.5 30B, 4-bit |
|---|---|---|---|---|---|---|---|---|---|
| Access | Agent with file and shell tools, extra-high reasoning effort | Hosted OpenAI-compatible API, driven by the agent loop in [`runners/`](runners/) | The UD-Q4_K_XL GGUF served by llama.cpp on one RTX 3090 Ti (24 GB), driven by the agent loop in [`runners/`](runners/) with its loop guard | Core tier: the published weights served by vLLM on a rented GPU. Hard and expert tiers: the UD-Q4_K_XL GGUF served by llama.cpp on one RTX 3090 Ti (24 GB) for the cases of all three runs, for 28 of the 60 questions of the first run (the other 32 were answered on the rented GPU) and for all questions of runs two and three. Driven by the agent loop in [`runners/`](runners/) with its loop guard | Meta's API (OpenAI-compatible), driven by the agent loop in [`runners/`](runners/) with its loop guard | A hosted OpenAI-compatible API (Morph), driven by the agent loop in [`runners/`](runners/) with its loop guard | A hosted OpenAI-compatible API (Morph), driven by the agent loop in [`runners/`](runners/) with its loop guard; agentic work sent one shard at a time, each request held back to the host's limit on input tokens a minute | Agent with its own file and shell tools in a cloud sandbox, extra-high reasoning effort; the simulated systems reached through a local relay | The INT4-Q4_K GGUF served by llama.cpp on one RTX 3090 Ti (24 GB), driven by the agent loop in [`runners/`](runners/) with its loop guard |
| Limits | None beyond the run rules | 120 steps per core shard, 200 per case, 16,000 tokens a step, at most 4 page images per request (a limit of the service); reasoning off, because the service cannot cap it; text questions answered with the working written in the reply | 120 steps per core shard, 200 per case, 16,000 tokens a step, no limit on page images; thinking off; text questions answered with the working written in the reply | 120 steps per core shard, 200 per case, 16,000 tokens a step, no limit on page images; reasoning set to "none", its lowest setting, at which it still writes reasoning; temperature 1.0; text questions answered with the working written in the reply | 120 steps per core shard, 200 per case, 16,000 tokens a step, no limit on page images; the model's default reasoning (nothing was sent about it), which the API does not return; temperature 0; text questions answered with the working written in the reply | 120 steps per core shard, 200 per case, 16,000 tokens a step, no limit on page images; the model's default reasoning (nothing was sent about it); temperature 0; text questions answered with the working written in the reply | 120 steps per core shard, 200 per case, 16,000 tokens a step, no limit on page images; the model's default reasoning (nothing was sent about it); temperature 0; text questions answered with the working written in the reply | None beyond the run rules; whether they were kept was not audited | 120 steps per core shard, 200 per case, 16,000 tokens a step, no limit on page images; reasoning set to "low", the lowest setting its chat template allows (it cannot be switched off); temperature 0; text questions answered with the working written in the reply |
| Core tier | One run | One run | One run | One run | One run | One run | One run | One run | One run |
| Hard and expert | Three runs on the rebuilt tiers | Three runs on the pilot tiers; not run on the rebuilt tiers | One run on the rebuilt tiers | Three runs on the rebuilt tiers | One run on the rebuilt tiers | One run on the rebuilt tiers | One run on the rebuilt tiers | Three runs on the rebuilt tiers | Three runs on the rebuilt tiers |

All 75 hard and expert solver transcripts of each Claude model passed the audit. Both judges gave the same tier scores
for every model but one (for Qwen 3.8 27B's second run they differ on one core memo, which moves no figure in the tables
above; for Inkling 2 Mini they differ on one core Save memo, with which its Save score is 7 with the judge of record, as
shown, and 6 with the second judge, and its overall 6.1 and 6.0 before rounding; for Muse Ember 1.1 they differ on one
core Insurance advice answer, which moves no figure in the tables above). The one is Kimi K3.1. For DeepSeek V4.1 Flash,
as shown, the two judges give the same pass or fail on every core answer, and its hard and expert tiers held no written
answer for a judge to mark; for its earlier version they differed on two core advice answers (core tier 54 and 55,
overall 17 with both). For Kimi K3.1 they differ on three core items: two Save memos, which the judge of record passed
and the second judge did not, and one Insurance advice answer, which the second judge passed and the judge of record did
not. Its core tier is 63 with the judge of record, as shown, and 62 with the second judge; its hard and expert tiers,
its five domain scores and its overall of 27 are the same with both.

For Claude Opus 5.6 the second judge was Claude Opus 5.6 itself, not Claude Opus 5.5 as in the other columns; the judge
of record, Claude Fable 5.2, is the same. The two differ on one core advice answer in corporate tax, which the judge of
record passed and the second judge did not, and every figure in the tables above is the same with both. All 84 of its
core transcripts passed the audit as well.

These two paragraphs do not cover GPT-6.3 Astra: its transcripts were not audited and neither of these two judges marked
its work (see its note under the tables and the limits below).

For Muse Glimmer 1.5 30B, whose letters and advice answers the second judge marked on 20 December 2026 and the judge of
record on 21 December 2026, the two judges give the same pass or fail on all 46 core memos and advice answers, and every
figure in the tables above is the same with both.

## Limits of these results

- **GPT-6.3 Astra's column was not audited and was not marked by the judges of the other columns.** Step 3 of a
  run and the judging in step 4, as described above, were not applied to it. No transcript audit was made of its
  solvers, so a shard that broke the run rules would not have been found. Its letters and advice answers were marked by two passes of GPT-6.2
  Astra instead of the judge of record and the cross-check. Those two passes differ on one hard Save case, which alone
  moves its hard tier between 51 and 57 and its overall between 55 and 58. Claude Fable 5.2's 56 lies inside that
  range, and Claude Opus 5.6's 62 was marked by the judges of the other columns, not by those two passes, so these
  figures do not rank GPT-6.3 Astra against either model. The frozen sets, the sample, the grading code for forms, system
  states and structured answers, the three runs and the scoring rules are those of the other columns.
- **The hard and expert tiers are tuned against Claude Fable 5.2 and Claude Opus 5.5.** Their cases were hardened on
  rules that these two models got wrong in earlier rounds, so they are harder for them than a set written without
  looking at any model would be. The cases and questions measured here are on draws no run had seen. Claude Opus 5.6
  took no part in that hardening, so the comparison with the two older models favours it to a degree we have not
  measured.
- **Small sample at the top.** Twenty cases decide 60% of the hard and expert tiers. One hard case is worth 3 points of
  the overall score, one expert case about 2. A case missed by a single field counts as missed.
- **The core tier is one run per model.**
- **Same-family effects.** The items were written with the help of a model from the same family as three of the models
  tested, and the judge of record is one of the models tested. A second judge cross-checked every verdict: Claude Opus
  5.5, and for Claude Opus 5.6's answers Claude Opus 5.6 itself. For the Claude models it reached identical tier scores.
- **Known limits of the keys.** Before the rebuilt tiers were frozen, every case and question key was audited again
  against official sources, and what the audit found was corrected or settled by changing the facts. What remains:
  nine Ontario accident-benefit rules behind one insurance question family were read at the official source on 9
  November but could not be read a second time in the last round, because the site refused automated access; one
  Korean corporate-tax point rests on a court ruling, with no tax-authority text on today's wording read; and in three
  cases a convention given to the solver departs from the law on purpose, with the keys following the convention.
- **Two kinds of core-tier form item were corrected on 19 December 2026.** The Hong Kong employees' compensation Form 2
  items ask for the form's codes but did not show the code lists that the real form prints beside its tick boxes; one
  of them is in the core sample. The Hong Kong profits-tax return (BIR51) items, none of them in the core sample, did
  not say whether box 115 counts the employer's MPF contributions. Set version 2026-12-19 shows the code lists and
  accepts both readings of box 115. Claude Opus 5.6's core tier was run on this version, and it has the one sampled
  item right. The other published scores were run on the earlier version and are left as graded; the correction could
  change any model's overall score by at most 0.06.
- **One core-tier table is out of date.** A table of Hong Kong profits-tax return due dates in the core tier predates
  two circulars of July and October 2026. It is listed for correction; the core scores are left as graded.
- **Qwen 3.8 27B was not run on the rebuilt hard and expert tiers.** Its hard and expert figures (0 and 0) are from the
  pilot tiers, so its overall is not measured on the same hard and expert set as the Claude models.
- **The first results used a pilot set, and two of its keys were later found at fault.** A notice date in the expert
  Hong Kong shop claim was unsupported, which counted against Claude Fable 5.2; a VAT cut-off in the French year-end
  case was keyed on the wrong return, which counted in its favour. The rebuilt tiers correct both. See the end of
  [RESULTS.md](RESULTS.md).
- **Qwen 4 35B-A3B was run as a 4-bit build on a consumer card.** Its scores are those of the UD-Q4_K_XL GGUF with
  thinking off, not of the full-precision model, and its hard and expert tiers are one run, not three. It ran with the
  agent loop's loop guard (added on 18 November, after the Qwen 3.8 27B runs), which ends a shard after the same failing
  call ten times: 8 of its 67 core shards and 6 of its 20 case shards ended that way, and 7 and 6 at the step limit. In
  many case steps its reply reached the 16,000-token limit while it was still writing a file, so the call was lost. Its
  score reflects that setup as well as the model.
- **Inkling 2 Mini reached the 16,000-token step limit in most of its hard and expert work.** It ran with its reasoning
  set to "none", its lowest setting, and still wrote long reasoning before it replied. In its three hard and expert runs
  53 of its 60 case runs ended when ten replies in a row reached the limit before any tool call (of the other 7, 3
  stopped at the 200-step limit, 3 ended after the same failing call ten times, and 1 finished), and 44, 39 and 48 of
  its 60 questions have no answer. In the first run 56 of its 60 question replies reached the limit, and a short second
  request then gave an answer for 12 of them. In the core tier 16 of its 67 agentic shards ended the same way and 84 of
  its 369 text replies reached the limit, 47 of them with no answer. The two Qwen models had the same limit on an agent
  step. Its tiers
  also come from two builds: the core tier and 32 of the 60 hard and expert questions of the first run from the
  published weights on vLLM, the cases and the other questions from a 4-bit GGUF on a consumer card. Its score reflects
  that setup as well as the model.
- **Muse Ember 1.1 reached the 16,000-token step limit in part of its work, and a larger limit did not change its
  score.** It reasons before every reply, here at its default setting, and the API does not return that reasoning, so a
  reply that reaches the limit while still reasoning holds neither text nor a tool call. In the hard and expert tiers
  127 of its 996 agent steps reached the limit and 5 of its 20 cases ended when ten replies in a row did (14 finished,
  1 stopped at the 200-step limit); 44 of its 60 question replies reached the limit: a short second request with
  reasoning set to "minimal" then gave an answer for 31 of them, and 13 questions have no answer. In the core tier 2 of
  its 67 agentic shards ended the same way and 71 of its 369 text replies reached the limit, 8 of them with no answer.
  We ran it a second time with 64,000 tokens a step, which is outside the conditions of the tables above: no agent step
  and 6 of its 429 question replies reached that limit, every item got an answer and all 20 cases finished, and it
  scored 17 (core 52, hard 9, expert 6), again with no hard or expert case right. On this evidence the 16,000-token
  limit is not what holds its score down. Its hard and expert tiers are one run, not three.
- **DeepSeek V4.1 Flash reached the 16,000-token step limit in much of its work, and with a larger limit its earlier
  version finished its cases and scored 21.** It reasons before every reply, here at its default setting, and a reply
  that reaches the limit while still reasoning holds neither text nor a tool call. In the hard and expert tiers 340 of
  its 904 agent steps reached the limit and all 20 of its cases ended when ten replies in a row did, so 108 of the 113
  case deliverables have no answer; 34 of its 60 question replies reached the limit, and a short second request with
  reasoning off then gave an answer for each. In the core tier 17 of its 67 agentic shards ended the same way and 45 of
  its 369 text replies reached the limit, each answered by the second request. The host's earlier version of the model
  (`morph-dsv41flash-1017`), shown in these tables until 16 December 2026, scored 17 as well under the same conditions
  (core 54, hard 9, expert 6); 19 of its 20 cases ended the same way. We ran that earlier version a second time with
  64,000 tokens a step, which is outside the conditions of the tables above: all 20 cases finished and every item got an
  answer, the share of answer fields right in the cases rose from 16 to 79 in the hard tier and from 3 to 69 in the
  expert tier, 1 of the 10 hard cases was fully right, and it scored 21 (core 58, hard 16, expert 4). So for this model
  the 16,000-token limit does hold its case work back. With the larger limit most of each case is right, and still only
  one case is right in full. The version shown has not been run with the larger limit. Its hard and expert tiers are one
  run, not three, and it was run through a third-party host, not through DeepSeek's own API.
- **Kimi K3.1 finished nearly all of its work inside the limits and had one of the 20 cases right in full.** It
  reasons before every reply, here at its default setting, and almost never reached the 16,000-token limit of a step:
  3 of its 1,944 agent steps and 8 of its 429 question replies did, and a short second request with reasoning off gave
  an answer for each of the 8. It finished 64 of its 67 core agentic shards and 18 of its 20 cases. The two cases it did
  not finish, both in corporate tax, ended at the 200-step limit and after the same failing call ten times, and left 9
  of the 113 case deliverables without an answer. The share of answer fields right in the cases was 72 in the hard tier
  and 63 in the expert tier, and still only one case is right in full; its hard and expert scores come mostly from the
  questions (15 of the 40 hard ones and 7 of the 20 expert ones). Its agentic work was sent one shard at a time, with
  each request held back to the host's limit on input tokens a minute and, when the host plan's daily allowance was
  used up, until it was renewed; nothing the model is shown differs. Its hard and expert tiers are one run, not three,
  and it was run through a third-party host, not through its maker's own API.
- **Muse Glimmer 1.5 30B was run as a 4-bit build on a consumer card.** Its scores
  are those of the INT4-Q4_K GGUF with its reasoning set to "low", the lowest setting its chat template allows, not of
  the full-precision model. It finished nearly all of its work inside the limits: all 67 core shards and all 60 case
  runs finished, 3 of its 1,301 core agent steps and 2 of its 369 core text replies reached the 16,000-token limit, and
  no agent step or question reply in the hard and expert tiers did. The share of answer fields right in the cases
  was 55 in the hard tier and 56 in the expert tier, and no case was right in full in any run.
- **Qwen 3.8 27B was run a second time** on 16 and 17 November, after fixes to the agent loop: the model is now told its
  step limit and which pages left view, and a reply cut at the token limit is recovered. It had 16,000 tokens a step
  instead of 6,000, and wrote its working in the reply for text questions. Its overall went from 2 to 5 and its core
  tier from 10 to 24. It still stopped at its step limit on 18 of 67 core shards and 8 of 30 case shards (27 of 30 the
  first time), saw at most four page images at a time and ran with reasoning off, so its score reflects that setup as
  well as the model. The run was paused for 18 hours; the 18 shards it cut off were restarted from clean copies.
- **Some of Qwen 3.8 27B's text replies were cut.** In its second run a text reply had 6,000 tokens, and a reply that
  was still streaming after about 30 minutes ended without a finish reason (the service was slow; whether the runner's
  or the service's time limit ended it was not determined). 55 of the 369 core text replies and 79 of the 180 hard and
  expert question replies did not reach their own answer this way (12 and 45 of them at the token limit). The runner
  then asks once, in a short second request, for the answer from the working so far. 4 of those 55 core answers were
  fully right, against 87 of the 314 complete ones. No hard or expert question was right in all three runs either way.

## What is in this repository, and what is not

| Here | Held back |
|---|---|
| This description of the benchmark and its scoring | The frozen test items and their answer keys |
| [RESULTS.md](RESULTS.md): the result tables | The calculation engines and item generators |
| [samples/](samples/): ten example items with answers, from the non-test split | The hard and expert cases |
| [docs/](docs/): the exact solver and judge prompts | Solver transcripts and judge verdicts |
| [runners/](runners/): the agent loop used for models behind an OpenAI-compatible API | The grading harness |
| [citation/](citation/): a pilot citation track beside the benchmark: its description, its grader and twenty-two sample items with answers | The citation track's test items, keys and generators, its law library and its page images |

The test items stay private so that they do not end up in training data. If you build models for financial work and
want yours evaluated, write to hello@qandy.ai.

## Citation track (pilot)

A pilot beside the benchmark asks a second thing of a model: to support its answer with citations, each with the
clause or section number and a word-for-word quote. In most items the sources are printed in the prompt: a policy,
sections of law, a household's file, a set of offers. Three further sets print none: the law cited from memory, the
law found in a library with a keyword search tool, and a policy that comes as scanned pages. It is graded by code:
the answer must be right, every citation real, every deciding clause cited and nothing else cited. It is not part of
the scores above. See [citation/](citation/).

## Roadmap

- QANDY 2.0 27B on the same tests.
- Qwen 3.8 27B on the rebuilt hard and expert tiers.
- More case types per domain in the hard and expert tiers.
- Three runs of the core tier for every model.
- Live paper trading.

© 2026 QANDY. All rights reserved unless a licence file says otherwise.
