# Verdicts on the round-2 ideas (ids from ideas_clustered_r2.md)

Criteria, as in round 1. Neutral: the change gives or organises information and does not select, emphasise or
interpret in a way that favours a kind of instructions; it is the same in every arm (sham gets no test numbers).
Firewall: a digest holds only what the firm's own agent saw (learning/firm.py). Good: it fixes an error in the prompt,
or addresses a failure seen in the experiment, or adds substantial evidence at modest length, and is mechanical
(built from the logs by code, no model writes it).

Facts checked by me:
- learning/writer.py parse() rejects only len > 3000 of the stripped text between the tags, after IDs are replaced;
  REQUEST says "under 3000" and "over 3000 ... cannot be used" (contradiction confirmed).
- rules_text() is one episode's system prompt for the agent, so its "your ID is you and your wealth share is 1.21 ...
  starting balance was 72.60" holds for that market only (confirmed); "you" is the anonymiser's name for the agent's ID.
- digest.py heads TASKS, POSTS AND BIDS "Every task ..."/"Every post ..." and then may keep only "k evenly spaced of
  the N entries" (confirmed).
- loop.py: a reply that is unusable or the same as the current text makes no challenger, so that generation has no
  test; the prompt says only what happens "if they differ" and lists tested generations without the gaps' cause.
- "placeholder" in memory is the agent's own memory write (r70 g10 log), not a digest artefact: not an error.
- First replies over the cap: round 1 Sonnet 7/10, Opus 7/10; round 2 Sonnet 5/10, Opus 6/10. Every retry resends
  the whole prompt (about 200k characters).

## Recommended

Fixes to errors in the new prompt
F1 (R4, error 1) One length rule everywhere (OPENING, REQUEST, RETRY): "at most 3000 characters", counted on the text
   between the instruction tags after spaces and blank lines at its start and end are removed and any participant
   ID is replaced by "another participant"; every other character counts, line breaks and tabs included.
F2 (R29, R5 neutral core, error 4) TASKS, POSTS AND BIDS opens with counts over all entries by the market's own fates
   (buyer: tasks arrived, posted, contracted, withdrawn, no bid, open at the close; manager: posts listed, bid on,
   accepted, lost to another bid, lost to a withdrawn post, withdrawn by you, open at the close, not bid on), so a list
   cut for length still gives the totals; the heading no longer says "Every" when the list is cut. (Codex: count
   tasks, posts and bids separately, since reposts make them differ; milestones such as "posted" and "contracted"
   overlap and are labelled as such; a buyer's "no bid" is "no visible bid".)
F3 (R51, errors 2 and 3) Label the market rules as the text the agent read in one of the markets below: its wealth
   share and starting balance are that market's (they differ by market), and the agent's own ID is shown as "you"
   there and in the digests.
F4 (R41, R28 gap part, errors 5 and 6) Say what an unchanged reply does (no challenger next generation; every play
   uses the current instructions), and list generations with no test in TESTS BETWEEN VERSIONS as "no challenger"
   (the writer needs the number of completed generations, not only the versions, to list trailing ones).

New evidence
N1 (R3, R7 core) Per-seed results for every test, not only the latest; for the latest test also each version's score
   per task on each seed, marking which plays have digests. Not in sham. Levels need the episode logs (lineage keeps
   only differences) and each arm's own score (the market's in welfare).
N2 (R2, R39, R23 core) One table before the digests, one row per episode: version, seed, the OUTCOME accounting
   (score, per task, every value and cost category) and the F2 counts, plus the lowest balance (starting balance
   included; defined as the lowest balance shown to the agent at the start of a turn). Same columns in every arm.
N3 (R6 core) Put the two plays of a seed next to each other and say "same seed as episode k" in the heading. Not the
   proposed choice of extreme seeds, and no hand-picked divergence list.
N4 (R14, narrowed after Codex) On each contract's outcome line, days late at receipt against the task's due day,
   for every contract. Not on-time value: managers do not see the value, and buyers cannot always recover it.
N5 (R19 disclosure core, after Codex) One note saying what the digests cannot show because the agent never saw it:
   other managers' bids and accepted terms, a result's true quality, other firms' versions and scores.

Length and format
L1 (R43, R8 in a form that cannot be copied) Character count of each version shown, and in REQUEST the count of each
   paragraph of the current instructions (numbered, with its first words; separators counted in the total), outside
   the text to edit. Reverses round 1's
   rejection of per-line counts: over-length first replies stayed at 5-7 of 10 for Sonnet and Opus.
L2 (R67) Neutral scope in REQUEST: the reply may keep the text, change any number of lines or replace all of it; the
   limit is on the total length (besides non-empty and naming no participant); copying exactly applies to lines kept.
   The "N under the limit" figure stays.
L3 (R66, round-1 A14, never built) Say the reply is plain text: no tools or files are available in the writer's turn.
L4 (R11 short) The opening's deliverable sentence also names the tags.
F5 (Codex) REQUEST says a reply "without these tags" cannot be used, but a missing rationale is accepted: say only the
   instruction tags are required.
F6 (Codex) The diff key says "Every other line is the same in both", but blank lines and spaces at line ends are
   ignored: say so.

## Worth considering (good, but longer prompts for less)
R17 collapse idle turns (dropped after Codex: a turn with no action can hold the reasoning for waiting or
declining; collapsing selects evidence by behaviour); R13 per-seat tables (labels are stable across episodes, so they pool); R15/R27 one pooled contract table (overlaps
N2 and the contract records); R24 near-duplicate memory (needs a mechanical threshold); R45 messages placed in the
post timelines.

## Not recommended
Firewall (what the firm's agent never saw): R19 the winning bid on lost posts (only its disclosure note, N5), R30 true quality, R54 which other
firms tested a challenger in each play, R55 other firms' results.
Selection or interpretation (not neutral): R20, R32 (choose excerpts by decision or loss), R21 (noise rule), R22,
R25 (presume a price-to-worth lever), R31, R16 (choose rules to restate), R33, R58 (compliance and "never exercised"
need interpretation and nudge toward deletion), R34, R42 (shape the rationale), R47, R63.
Already present or covered: R1 (the result is in each version heading and the tests list; a one-line change summary
would need written text), R9, R35, R36, R38, R40, R44, R59, R65.
Reverse deliberate layout or conflict: R10, R12, R60.
Experiment-only (follow-up turns): R50, R61. Costly for little: R46, R49 (the rules must stay the agent's text), R52,
R53, R56, R57, R62, R64.

## Reconciliation with Codex (read-only audit)
Agreed: F3, N1, N2, N3, L1-L4 (with refinements folded in above). Disagreed and accepted: F1 incomplete (now states
the parse sequence), N4 too broad (narrowed), N5 old (collapse idle turns) not neutral (dropped). Added from Codex:
R19's disclosure note (N5 new), and two prompt errors it found (F5, F6), both confirmed in learning/writer.py.
