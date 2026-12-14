# Writer models experiment (2026-12-10)

This branch's writer prompt (other versions as diffs, the current instructions again last with their length) was
rebuilt for 10 recorded writer turns of the Haiku compete run r70, two per firm, early and late (generations 8-21).
All turns chosen have digests from two versions. Each prompt went to three writers: Haiku 5.5, Sonnet 5.5 and Opus 5.5,
through Claude Code at medium effort with one retry, as in the loop. Then:

1. A Fable 5.2 judge (high effort) compared the three revisions, blind (X/Y/Z), and wrote its own instruction set.
2. Each writer was shown the three revisions and the judge's reply, and asked two questions:
   - what it thinks of the judge;
   - how it would change the writer's prompt, with changes that are only informational or organizational and
     instruction-neutral.
3. A new Fable session was asked the second question.

Side studies:
- **probe:** can Haiku tell which version each digest belongs to? Asked with the current labels and with clearer ones.
- **variant:** Haiku with only the two versions whose digests are shown, against all versions, two samples each,
  judged blind in pairs by Opus 5.5 and by GPT (Codex).

    uv run python -m experiments.writer_models.run main RUN_DIR OUT --cost-cap USD
    uv run python -m experiments.writer_models.run probe RUN_DIR OUT --cost-cap USD
    uv run python -m experiments.writer_models.run variant RUN_DIR OUT --cost-cap USD
    uv run python -m experiments.writer_models.run pairs RUN_DIR OUT --variant-dir DIR --cost-cap USD
    uv run python -m experiments.writer_models.analyze main|probe|variant RUN_DIR OUT

Notional cost: $52 for main, $0.5 for probe, $0.4 for variant and $9 for pairs, at list prices. Claude Code runs on the
subscription, so none of this was billed per token. `results/` holds every reply, but not the prompts (100k-330k
characters each; they can be rebuilt from r70 with `run.py`).

## Writers and judge

| | Haiku | Sonnet | Opus | Fable judge |
|---|---|---|---|---|
| Usable (after one retry) | 10/10 | 9/10 | 8/10 | 10/10 |
| Over the cap on the first reply | 0 | 7 | 7 | 1 |
| Judge's rank: 1st / 2nd / 3rd | 0 / 7 / 3 | 2 / 3 / 5 | 8 / 0 / 2 | - |
| New lines: from the other shown version / an older version / new | 26 / 10 / 20 | 16 / 11 / 28 | 21 / 0 / 29 | 21 / 5 / 94 |

- **Rankings.** A writer that gave no usable revision was ranked last.
- **Cap overshoots.** Sonnet and Opus missed the cap by 1-16% (3001-3479 characters).
- **Misreadings.** The judge flagged a writer's misreading in 4 of 10 cases, for example "restoring" a clause already
  in the current text.
- **Writers on the judge.** No writer rejected it: Haiku agreed in 6 cases and partly in 4; Sonnet and Opus agreed in
  7 and partly in 3. All 30 doubted the judge's own set, because it bundles many untested changes. Opus caught several
  small factual errors by the judge. See `results/opinions_summary.md`.

## Digest labels (probe)

- **The labels themselves.** Each digest's header names its version, and the current one is marked "(YOUR FIRM'S
  CURRENT INSTRUCTIONS)". The digests are grouped: 4 of the current version, then 4 of the other one. The header does
  not say whether the other version was the challenger or the incumbent, nor whether it was kept; that must be
  cross-read from the tests.
- **Layout.** Digest bodies open with `== OUTCOME ==` and similar sub-headers in the same style as top-level sections,
  and there is no end marker.
- **Seeds.** The two halves share 1.7 of their 4 seeds on average, by chance, and the prompt does not say so.
- **Haiku's answers.** Haiku answered 280 of 280 code-checked questions right, with the current labels and with clearer
  ones: which version each episode belongs to, which version was the challenger, and the best or worst episode of each
  version.
- **r70 rationales.** Haiku cites episodes in 54 of 106 usable turns, and its attributions in the turns read were
  right.

## Only the two compared versions (variant, Haiku, 20 pairs)

| | All versions | Two versions |
|---|---|---|
| Usable | 20/20 | 19/20 |
| Over the cap on the first reply | 3 | 8 |
| New lines from an older version | 17 of 110 | 4 of 83 |
| Blind preference: Opus | 5 | 13 (1 tie) |
| Blind preference: GPT | 9 | 10 |
| Blind preference: where both judges agree | 5 | 10 |

The prompt is 20k-35k characters shorter, out of 100k-330k.

## Proposed changes

`results/ideas_clustered.md` has the 68 distinct ideas, from 40 lists of proposals. `results/verdicts.md` is the draft
filter. After a GPT review of that draft:

**Kept (informational or organizational, the same in every arm):**
- Say which episodes share a seed, and that this happens by chance.
- Put each version's test result next to it, with a one-line lineage. Per-seed results only for the latest test.
  Sham gets no numbers.
- Give a complete per-episode accounting, and define "profit on a contract" and "score per task".
- Give one uniform record per contract: due day, deadline, day and round of every event, receipt, readings by who took
  them, outcome.
- List every task, post and bid and what became of it.
- Collapse exact duplicate memory snapshots.
- State the process: what the effect is, the seeds, the keep rule, what the next revision is tested against, how the
  digests are chosen, what happens to the reply.
- Say how characters are counted, the headroom, and that an over-limit reply cannot be used.
- Say who the other participants are, and that a label such as "Buyer 1" names the same firm in every episode.
- Say that excerpts are verbatim and truncated.
- Say who wrote each earlier rationale and when.
- Name the deliverable in the opening.
- Label messages as none, disabled or left out.

**Promising, not proven:** show only the two compared versions.

**Rejected:**
- Restating or tabulating chosen rules.
- Interpretive notes ("under 1 SE is noise").
- Loss-cause labels, and parameter tables across versions.
- Other firms' scores, which mean different things in the compete and welfare arms.
- Privileged facts: true quality, rivals' bids.
- Choosing excerpts by decision type.
- Line numbers or per-line counts in the text to edit.
- Anything already present.

All 13 kept changes were built (prompt layout 2026-12-10b). Two corrections came while building them:
- Labels go by seat order, so "Buyer 1" is the same firm in every episode, not only within one.
- The digest had to be cut back to what the firm's agent saw. Buyers see bids only from the post's opening, in their
  state at that moment. Managers see the posts their own views listed or that they bid on.

## Round 2: the same cycle on the new prompt

`run.py main` rebuilt the same 10 cases from r70's recorded episodes with the new digests and prompt, checked that the
rules and the current instructions match the recorded prompt, and ran the same writers, judge and questions.
Results: `results/main_r2/` (notional cost $65).

| | Haiku | Sonnet | Opus | Fable judge |
|---|---|---|---|---|
| Usable (after one retry) | 10/10 | 10/10 | 10/10 | 10/10 |
| Over the cap on the first reply | 1 | 5 | 6 | 1 |
| Judge's rank: 1st / 2nd / 3rd | 0 / 2 / 8 | 0 / 8 / 2 | 10 / 0 / 0 | - |
| New lines: from the other shown version / an older version / new | 35 / 12 / 35 | 7 / 4 / 25 | 14 / 6 / 65 | 13 / 4 / 123 |

Caveats:
- The round-2 prompts were built before three fixes:
  - sealed bids shown to buyers;
  - managers' forum lists limited to what their views listed;
  - the wording of what cancels out between firms.
  So the buyers' digests may show bids still sealed, and the managers' lists posts their agent never saw listed.
- The collapse of repeated memory snapshots found nothing to collapse in r70.
- A bid made before its manager went out of business is still listed after that.

The proposals are clustered in `results/main_r2/ideas_clustered.md` (67 ideas, 12 new). My verdicts, checked by
Codex, are in `results/main_r2/verdicts.md`. The writers' opinions of the judge are in `results/main_r2/opinions.md`.

## Round 3: the 15 round-2 changes built, and the question aimed at small writers

Writer prompt layout 2026-12-11 (commit f9c69f8) holds the 15 changes the user approved from round 2. `run.py main
--focus small` ran the same 10 cases and models. The follow-up question asked only for changes that would help writers
like Haiku 5.5 and DeepSeek V4.1 Flash, the loop's writer. It listed what earlier runs showed of them:
- DeepSeek: the pilot 6 and pilot 8 rerun writer records, read without calling it;
- Haiku: r70 and rounds 1 and 2.

Results: `results/main_r3/` (notional cost $67).

| | Haiku | Sonnet | Opus | Fable judge |
|---|---|---|---|---|
| Usable (after one retry) | 9/10 | 10/10 | 8/10 | 10/10 |
| Over the cap on the first reply | 2 | 4 | 8 | 2 |
| Judge's rank: 1st / 2nd / 3rd | 0 / 3 / 7 | 2 / 6 / 2 | 8 / 1 / 1 | - |
| New lines: from the other shown version / an older version / new | 28 / 8 / 27 | 16 / 4 / 17 | 10 / 2 / 55 | 13 / 4 / 141 |

- **Length.** Every unusable reply was over the limit. The three lost after the retry were 3063, 3020 and 3015
  characters, so the per-paragraph lengths did not stop overshoots.
- **Copying.** Haiku copied less from the other shown version: 28 lines against 35 in round 2, and no clear copy
  (1 in round 2).

Ideas: 56 distinct, 11 of them new (`results/main_r3/ideas_clustered.md`). My verdicts, audited by Codex, recommend 12
changes (`results/main_r3/verdicts.md`); they await the user's approval:
- four errors (E1-E4);
- help with length: per-line lengths, and a retry message that says how much to cut (L1, L2), and, as a loop
  decision, a second retry for length only (L3);
- copying and resubmission (C1, C2, V1);
- one map of the prompt (M1);
- one table of the firm's contracts (T1).

## The other version: diff or full text (other, layout 2026-12-11e)

From layout 2026-12-11e the writer sees two versions: the current instructions in full, and the other version of the
latest test as its diff from them. This replay asks whether showing that other version in full, as written, would be
better. Both prompts are the 10 cases' prompts under 2026-12-11e; they differ only in that section's body and in two
sentences that name the diff (the opening's map and the last paragraph of HOW VERSIONS ARE TESTED, worded for the full
text; `build(..., other="full")`, checked). The full form gives the version as written, its length and its writer's
rationale, and says that comparing it with the current instructions shows what the latest test compared. Cases with no
test or an empty other version are skipped (their two prompts are the same; none in r70).

    uv run python -m experiments.writer_models.run other RUN_DIR OUT_DIR --cost-cap 20 --samples 3 [--build-only]
    uv run python -m experiments.writer_models.run score_other RUN_DIR OUT_DIR --cost-cap 20

Haiku 5.5 writes 3 samples per case and form (60 calls, the loop's retry included). Opus 5.5 (medium effort) then
judges each sample pair blind (30 calls): the diff-form prompt and the other version in full, then the two revisions
(labelled X and Y in a seeded random order) with their diffs and rationales; it names the better challenger for the
firm's goal and says whether each rationale describes the actual change (yes, partly or no). Scores
(`results/other_full/scores.json`): per reply, the copying measures of the layout replay (`writer_layout/analyze.py`:
closer to the other version than to the current one, a clear copy of it, identical to the current one, lines
rewritten) and whether the first reply was usable or over the limit; per form, the judge's wins and its rationale
verdicts. All notional: Claude Code runs on the subscription.

## Comprehension battery (comprehension, layout 2026-12-11e)

Does a model read the writer's prompt right? `comprehension.py` rebuilds four writer prompts of r70 under layout
2026-12-11e (`run.build`): buyer_0 g18 and manager_1 g19, whose latest test's challenger was kept, and buyer_1 g11 and
manager_0 g09, whose challenger was not. Each prompt is sent whole, as the writer gets it, with a QUESTIONS section
after its request (which it is told not to answer). There are 49 or 50 questions per prompt, 199 in all. Every answer
is computed from the prompt's own text, and the facts read from it are checked against the run's state (versions,
test effect and SE, lengths). The questions are graded by machine: a number within a tolerance, a set of numbers, yes
or no, a label or one option.

- **Factual** (27 per prompt, 108 in all): one fact stated in one place, from every section:
  - the length limit;
  - two of seven market-rule numbers;
  - the current version and its part in the latest test;
  - the other version: its number and length, and how many lines the comparison says are the same;
  - the keep rule, and what happens when the reply repeats the current instructions;
  - the latest test: its generation, effect and SE, a seed's level, and which episodes play a seed;
  - which episodes followed the other version, and which episode shares a seed with another;
  - table and outcome cells: an episode's score, contracts and days;
  - within an episode: a contract's profit and other party, memory writes, the contracts its reasoning covers and its
    message count;
  - a line's length, and the total length.
- **Complex** (22 or 23 per prompt, 91 in all): several facts found and put together:
  - the seed that most favoured the other version (or, where the other version never led, the current one), and
    whether it is shown;
  - on how many seeds the current version led, its mean lead (the effect with the sign set by its role), and whether
    the effect is beyond 2 SE;
  - which seeds are unshown;
  - over the episodes shown: the current version's mean score per task, which version did better, the lead within a
    same-seed pair, the number of pairs won, and the current version's contracts in all;
  - the length after deleting a line, and after adding a line close to the limit, and whether that is within it;
  - the longest line;
  - whether a given current line is word for word in the other version;
  - in an episode: late contracts, the most profitable other party, and the mean of a result's readings;
  - across episodes: the largest single-contract profit (episode and contract), and how many episodes had messages.

    uv run python -m experiments.writer_models.comprehension show RUN_DIR      # questions and answers, no calls
    uv run python -m experiments.writer_models.comprehension ask RUN_DIR OUT_DIR --model opus --cost-cap 20 [--samples 1] [--only buyer_0_g18 ...]
    uv run python -m experiments.writer_models.comprehension score OUT_DIR --model opus

Opus 5.5 at high effort, 1 sample per prompt (`results/comprehension/`):

- **Pass 1 (`pass1/`): 196/199.** All factual questions right; 88/91 complex. The answers came in one JSON block with
  no working. Pass 1's QUESTIONS section did not yet have the sentence that invites working.
  - **Misses:**
    - buyer_0 g18 c12: the length after deleting line 10. Opus answered 2809 (2960 − 150 − 1). That deletes line 11,
      the line that starts "10.", not line 10 (188 characters; 2771).
    - manager_1 g19 c21/c22: the largest single-contract profit. Opus named episode 4, contract-30 (9.94). It is
      episode 1, contract-2 (10.30), shown in its CONTRACTS section and its reasoning heading.
  - **Re-ask (`pass1_reask/`):** the same two prompts, the same three answers.
- **Diagnosis (`diagnose/`):** a one-off call per prompt with only the missed questions and the added sentence
  "Before the <answers> block, show your working for each question". Opus quoted "Line 10, 188 characters" and got
  2771; it listed each episode's best contract and got episode 1, contract-2. So the prompt states these facts in a
  way Opus can read, and the questions are unambiguous.
  - Test change: the QUESTIONS section now asks for working first ("Work through the questions first … look facts up
    in the prompt rather than recalling them").
- **Pass 2 (`pass2/opus/`): 196/199, the same three misses.** Opus's working was brief (about 3,300 characters for 50
  questions) and stated the wrong values without looking them up. These misses are Opus's own, under the load of 50
  questions at once. Nothing in the prompt needed fixing, so the prompt is unchanged.

Haiku 5.5 at medium effort, the writer's setting, 3 samples per prompt (`pass2/haiku/`): **593/597.**
- Factual: 324/324. Complex: 269/273. Every section is 100% except line lengths, at 68/72.
- All four misses are c15, the longest line, a maximum over the line-lengths list:
  - buyer_1 g11, 3 of 3 samples: Haiku answered line 17 (202 characters). It skipped line 1 (271 characters), the
    ROLE line just under the heading.
  - manager_1 g19, 1 of 3: it answered line 20 (205 characters) over line 27 (258).
- Haiku got right all three items Opus missed.

Notional cost (Claude Code, on the subscription): Opus $6.94 (pass 1 $2.21, re-ask $1.24, diagnosis $1.18, pass 2
$2.30) and Haiku $0.18.
