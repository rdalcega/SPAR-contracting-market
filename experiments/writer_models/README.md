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
