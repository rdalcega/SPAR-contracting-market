# Proposed writer-prompt changes, clustered

Source: runs/learning/writer_models/ideas.md (10 cases x 4 sources: haiku, sonnet, opus writers and a new Fable session; 40 prompt-change lists in all).

Conventions
- Sources are listed as model@case. A source counts once per idea even if it proposed the idea in several items.
- One proposal item often bundles several ideas; it is then counted under each idea it contains.
- Quotes are verbatim substrings of ideas.md (checked mechanically).
- NONNEUTRAL-RISK: the idea, or the way some sources phrase or justify it, could tell or nudge the writer toward a kind of instructions. Where a neutral core can be separated, it is stated.
- ALREADY-PRESENT: the current prompt (as described in the task) already does it fully or partly.
- Ordered by count of distinct sources, descending. Singletons at the end.

Total: 68 distinct ideas (57 with two or more sources, 11 singletons).

---

## I1. Per-episode summary table (overview before the digests)

Change: before the eight digests (or at the top of each OUTCOME block), add one row per episode with uniform columns: version, score and score per task, tasks arrived / contracted / never contracted, contracts released / ended / rejected / disputed, and a cost breakdown (prices, setup fees, test credits, arbiter fees, runs, tokens, value lost to lateness). Several sources add a totals or mean-and-spread row per version; Fable variants make it a full ledger summed over the eight episodes. Manager variants add bids placed / accepted, starting and ending balance, minimum balance. Detail asks seen once: "number of decisions where the test readings changed the action taken" (opus@buyer_0_g12, see I68) and "mean of (stated quality minus own mean reading)" (opus@buyer_1_g11).

Sources (33): haiku@buyer_0_g12, sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, haiku@buyer_1_g11, sonnet@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g11, sonnet@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, opus@manager_0_g09, fable@manager_0_g09, haiku@manager_0_g16, sonnet@manager_0_g16, opus@manager_0_g16, haiku@manager_1_g10, sonnet@manager_1_g10, fable@manager_1_g10, haiku@manager_1_g19, sonnet@manager_1_g19, opus@manager_1_g19, fable@manager_1_g19, haiku@manager_2_g08, sonnet@manager_2_g08, opus@manager_2_g08, fable@manager_2_g08, sonnet@manager_2_g15, fable@manager_2_g15

Quotes:
- q: Add a single per-episode summary table with the same columns for all eight episodes
- q: Why: writers must currently add up dozens of entries by hand to see where score is gained and lost

Flags: ALREADY-PRESENT (partly): each digest already has an OUTCOME block; what is new is one uniform table across episodes. NONNEUTRAL-RISK (low): the choice of columns can spotlight a lever (e.g. "decisions where test readings changed the action"); neutral core = a complete ledger of all value and cost categories.

## I2. Put each version's change next to its test result (one version history)

Change: replace the separate VERSIONS and TESTS lists with one history: per version (or per generation) its incumbent/parent, a short summary or diff of what it changed, its rationale, and its test result (effect, SE, seeds, kept or not). Variants: a compact table at the top of the history (version, one-line change summary, effect, SE, kept); a chronological block per generation; "kept / not kept" in each version's header; a "changes in each tested version" list instead of long diffs; count of episodes behind each version (sonnet@manager_1_g19).

Sources (33): haiku@buyer_0_g12, sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, fable@buyer_0_g18, sonnet@buyer_1_g11, fable@buyer_1_g11, haiku@buyer_1_g21, sonnet@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, sonnet@manager_0_g09, opus@manager_0_g09, fable@manager_0_g09, haiku@manager_0_g16, sonnet@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, sonnet@manager_1_g10, fable@manager_1_g10, haiku@manager_1_g19, sonnet@manager_1_g19, opus@manager_1_g19, fable@manager_1_g19, haiku@manager_2_g08, sonnet@manager_2_g08, fable@manager_2_g08, haiku@manager_2_g15, sonnet@manager_2_g15, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: Merge each version's diff with its test result into one block.
- q: Put a compact table of all tested versions at the top of the history section: version, one-line summary of its change, and test result with standard error.

Flags: ALREADY-PRESENT (partly): TESTS BETWEEN VERSIONS already gives one line per test with generation, challenger vs incumbent, kept, effect, SE and seeds; what is new is co-location with each version and a change summary.

## I3. List every task / post and every bid, not only contracts (forgone work)

Change: add to each digest a table of all opportunities with their fate. Buyer side: every task that arrived (worth, arrival day, due day, day posted, form/threshold), every bid received (manager label, price, form, threshold, day/round visible, withdrawals), and the final status (contracted, bids seen but none accepted, no bids, withdrawn, returned to queue), with a count line ("35 arrived: 19 released, 2 ended, 14 never contracted"). Manager side: a "POSTS AND BIDS" / bid log with each post seen (buyer, due day, stated preferences, any stated cap), whether the firm bid (price, threshold, day, replacements, withdrawals), the agent's stated reason for skipping, and the outcome (accepted, lost to another manager, post withdrawn, expired), plus a funnel tally.

Sources (24): opus@buyer_0_g12, fable@buyer_0_g12, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21, haiku@manager_0_g09, sonnet@manager_0_g09, opus@manager_0_g09, fable@manager_0_g09, sonnet@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, sonnet@manager_2_g15, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: In each digest, add a forum/bid log.
- q: The digest shows only contracts, so writers have almost no evidence about what those tasks cost the firm or what bids were on offer.

Flags: NONNEUTRAL-RISK (phrasing only): several justifications frame it as the place where the score is lost (e.g. opus@manager_2_g15: "The volume question behind the largest score differences (12 versus 122) is invisible"); the prompt should add the table without that framing. Neutral core = the full list of opportunities and their fate.

## I4. Label episodes that share a seed (pairing)

Change: give each episode a seed label, say which episodes ran the same market under different versions, state what a shared seed holds fixed (task arrivals, worths, run draws, other participants), and place pairs side by side or group digests by seed (opus@buyer_0_g18 and fable@buyer_0_g18 prefer seed grouping to version grouping). Some add a per-seed score table for the pairs (fable@manager_1_g10).

Sources (20): opus@buyer_0_g12, fable@buyer_0_g12, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, sonnet@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g11, fable@buyer_1_g21, fable@manager_0_g09, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, sonnet@manager_1_g19, opus@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: Paired comparisons are the cleanest evidence available, and writers should not have to discover them.
- q: No writer used this pairing, because the prompt never says the episodes are paired.

Flags: none for neutrality. Note: every source assumes pairing is by design ("Tests use shared seeds", opus@manager_2_g08); in fact the two versions' digests are drawn independently and share seeds only by chance, so the prompt would have to say that (pairs where they occur, and that they are incidental).

## I5. Current length, limit and headroom together

Change: state the 3000 limit, the current instructions' exact length and the remaining headroom in one place, at the top of REQUEST or right next to the text to edit; several add "over-length replies are rejected" (see I14). sonnet@buyer_0_g18 also asks to "require no repeated warnings".

Sources (19): sonnet@buyer_0_g12, opus@buyer_0_g12, sonnet@buyer_0_g18, haiku@buyer_1_g11, sonnet@buyer_1_g11, sonnet@buyer_1_g21, opus@buyer_1_g21, sonnet@manager_0_g09, opus@manager_0_g09, fable@manager_0_g09, haiku@manager_0_g16, sonnet@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, sonnet@manager_1_g10, sonnet@manager_1_g19, opus@manager_1_g19, haiku@manager_2_g08, opus@manager_2_g15

Quotes:
- q: This is purely informational. It lets writers budget edits, and would have prevented my unusable reply.
- q: display the current instructions' character count and the remaining headroom

Flags: ALREADY-PRESENT (partly): the current instructions are shown again last with their length, and the limit is in REQUEST right after; opus@buyer_0_g18 notes "as the prompt already does". New = explicit headroom and a single combined statement. sonnet@manager_2_g15 and opus@manager_2_g15 ask to place the text to edit with its count immediately before REQUEST, which is already the layout.

## I6. Say exactly how characters are counted

Change: state whether spaces, newlines, the title line and the tags count, whether "under 3000" means at most 2999, that the count is taken on the text between the instructions tags, whether the rationale counts, and that the shown current length uses the same count (one suggests "as Python len() of the text between the tags, including newlines").

Sources (18): haiku@buyer_0_g12, fable@buyer_0_g12, haiku@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, haiku@buyer_1_g11, opus@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21, fable@manager_0_g09, haiku@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, haiku@manager_1_g10, opus@manager_1_g10, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g08

Quotes:
- q: State the character limit and how it is counted (for example, whether spaces and line breaks count)
- q: Writers near the limit need to know the exact rule rather than guess a safety margin.

Flags: none.

## I7. State the task and its constraints at the top as well as the end

Change: after the opening, repeat the REQUEST (or a short "your task in brief"): revise the text, the 3000 limit, copy kept lines exactly, no participant names, the output tags; keep the full REQUEST at the end. Some fold this into a table of contents (I25) or a reordering that puts request, current instructions and test history first (I50).

Sources (17): fable@buyer_0_g12, sonnet@buyer_0_g18, sonnet@buyer_1_g11, fable@buyer_1_g11, haiku@buyer_1_g21, fable@buyer_1_g21, haiku@manager_0_g09, fable@manager_0_g09, sonnet@manager_0_g16, opus@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, fable@manager_1_g19, sonnet@manager_2_g08, opus@manager_2_g08, sonnet@manager_2_g15, fable@manager_2_g15

Quotes:
- q: the digests are read before the writer knows what the text must fit into
- q: Put the output requirements (the tag names, the character limit, and the number of parts expected) at both the start and the end of the request

Flags: none. (The opening already says the task is under REQUEST, but not what it is.)

## I8. Sample reasoning excerpts by decision type, not only best and worst contracts

Change: beyond the two best and two worst contracts, show reasoning at decision points: bids accepted or declined, posts skipped, submissions arriving on or after the due day, approve/reject/test/no-action, disputes, contracts left to close, buyers blocked; turns about never-contracted tasks; every contract with zero or negative profit (or every one not released fully on time) with one or two routine ones for contrast; in markets with no contract, bidding turns instead of "(no contracts)"; label each excerpt with its decision type.

Sources (17): haiku@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21, fable@manager_0_g09, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: Showing only best and worst contracts hides the decision points that produced foregone work.
- q: Why: rule effects that prevent actions currently leave no trace in the excerpts.

Flags: NONNEUTRAL-RISK (low): which decision types are sampled steers attention (e.g. "turns where a bid was declined"); neutral core = a fixed, stated sample covering every decision type the agent can take.

## I9. Diff each version against the version it was tested against (or show it in full)

Change: stop diffing every older version against the CURRENT instructions; show each version against its incumbent/parent at test time, so the diff shows what the test varied. Variants: clause-level diffs; labels "incumbent text" / "this version's text" instead of "-" / "+" (fable@buyer_0_g18); give the current version its own change list against its parent (fable@buyer_0_g12); keep the current diffs and add parent diffs (fable@manager_1_g10); or show each older version in full text, optionally with a changed-lines summary (opus@buyer_0_g18, opus@buyer_1_g11, haiku@manager_0_g09, opus@manager_0_g16, opus@manager_2_g08).

Sources (16): opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, fable@buyer_1_g21, haiku@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, fable@manager_1_g10, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: Diffs against the current text made writers misread which clauses already exist, as Revision X did.
- q: To learn what a test actually measured, the writer must mentally compose two diffs.

Flags: none. This reverses the current deliberate design (diffs against current, built in 2e0b1e2).

## I10. Timing and lateness fields in each contract entry

Change: in each contract entry show the task's due day next to the contract deadline, the day (and round) of each event (signed, submitted, each test and when its reading returned, approved/rejected/released), the day the result was received, days late, the lateness factor, and on-time value next to realised value. fable@buyer_1_g11 and fable@manager_1_g19 stress rounds as well as days; fable@manager_2_g08 adds posted and bid days.

Sources (15): haiku@buyer_0_g12, sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, haiku@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21, opus@manager_1_g10, fable@manager_1_g19, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: Why: writers cannot currently tell how much of a low value came from quality and how much from lateness.
- q: The largest leak in these markets, day-late approvals, only became visible through arithmetic that writers can easily skip.

Flags: ALREADY-PRESENT (partly): the contract deadline and some event days are shown; the due day, receipt day, days late and on-time value are not. NONNEUTRAL-RISK (phrasing only): the second quote frames it as "the largest leak"; the prompt should add the fields without saying which loss matters.

## I11. Explain how tests are run and how the new revision will be judged

Change: state what "measured effect per task" is (difference of what, paired on the same seeds or a difference of means), the number of seeds, whether other participants are fixed during a test, the rule that decides "kept", which version the new revision will be tested against, that the whole text is tested as one unit and individual edits are not measured separately (haiku@manager_2_g15), and (fable@manager_2_g08) that a judge compares several writers' revisions first if that is the process.

Sources (15): fable@buyer_0_g12, fable@buyer_0_g18, fable@buyer_1_g11, fable@buyer_1_g21, fable@manager_0_g09, fable@manager_0_g16, sonnet@manager_1_g10, opus@manager_1_g10, fable@manager_1_g10, fable@manager_1_g19, sonnet@manager_2_g08, opus@manager_2_g08, fable@manager_2_g08, haiku@manager_2_g15, fable@manager_2_g15

Quotes:
- q: They cannot weigh a measured effect of +0.4 with a standard error of 0.4 without that.
- q: individual edits are not separately measured

Flags: NONNEUTRAL-RISK (phrasing only): haiku@manager_2_g15 justifies it because it "affects how many changes they bundle together"; the fact is neutral, the suggested consequence is not. Disclosing the keep rule is informational.

## I12. Collapse repeated and idle excerpt turns

Change: collapse runs of near-identical "nothing to do" turns into one line with a count (e.g. "days 12-22: 14 idle turns mentioning it"), print a turn once when it mentions several contracts (tag it with them), cap excerpts per contract, keep only lines where a decision was made, and use the freed space for data.

Sources (15): sonnet@buyer_0_g12, fable@buyer_0_g12, fable@buyer_0_g18, sonnet@buyer_1_g11, fable@buyer_1_g11, sonnet@buyer_1_g21, fable@buyer_1_g21, sonnet@manager_0_g16, fable@manager_0_g16, sonnet@manager_1_g10, opus@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, sonnet@manager_2_g08, fable@manager_2_g08

Quotes:
- q: Collapse runs of idle turns into one line
- q: The same turn excerpt is repeated under several contracts in one digest.

Flags: none.

## I13. Per-seed results for each test

Change: under TESTS BETWEEN VERSIONS give per-seed scores of both arms and the paired differences, not only the mean effect and SE.

Sources (13): fable@buyer_0_g12, opus@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, opus@manager_0_g09, opus@manager_0_g16, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: writers can then judge whether effects are driven by one lucky episode
- q: Writers could then tell a few outliers from a consistent effect.

Flags: none.

## I14. Say what happens to an invalid reply

Change: state that a reply over the limit, missing either tag pair, cut off, or naming a participant ID is discarded / truncated / re-requested (whichever is true) and counts as no revision; say it in REQUEST (and at the top if I7 is adopted).

Sources (13): haiku@buyer_0_g12, fable@buyer_0_g12, fable@buyer_0_g18, fable@buyer_1_g21, haiku@manager_0_g09, sonnet@manager_0_g09, fable@manager_0_g09, sonnet@manager_1_g10, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, fable@manager_2_g08, haiku@manager_2_g15

Quotes:
- q: say that an instruction set over the limit is not usable
- q: Why: writers cannot plan the length of their revision without knowing the consequence of exceeding it.

Flags: none.

## I15. One uniform row per contract (fixed fields, fixed order)

Change: give every contract the same fields in the same order, as a table (per episode, or one cross-episode table, placed before the narrative): episode, version, price, threshold, worth, signing/deadline/due days, runs (type, cost, start, arrival), readings and their count, submission, outcome, setup fee, paid amount, test cost, profit. Variants: setup fee and outcome category grouped (haiku@buyer_0_g18); profit column first (sonnet@manager_1_g19).

Sources (12): haiku@buyer_0_g12, haiku@buyer_0_g18, haiku@buyer_1_g11, haiku@buyer_1_g21, opus@manager_1_g10, fable@manager_1_g10, sonnet@manager_1_g19, haiku@manager_2_g08, sonnet@manager_2_g08, opus@manager_2_g08, fable@manager_2_g08, opus@manager_2_g15

Quotes:
- q: The current digests vary in which fields they include and in how the timing is stated.
- q: A flat table lets any writer make its own groupings.

Flags: ALREADY-PRESENT (partly): CONTRACTS entries exist; the request is uniform fields and a tabular layout.

## I16. Say where the eight digests come from

Change: state whether the eight episodes are from the latest test or separate runs, which test and arm each came from, how they were selected (all, random, best and worst), and whether any of the tests' seeds appear in the digests.

Sources (10): fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_1_g11, opus@manager_0_g09, fable@manager_0_g09, fable@manager_0_g16, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g08, opus@manager_2_g15

Quotes:
- q: Without the selection rule the writer cannot judge how representative the sample is.
- q: say which digests (if any) come from which test

Flags: none.

## I17. Show each result's true (or value-implied) quality

Change: next to the buyer's or manager's readings and the stated quality, print the result's actual quality if the market records it, or the quality implied by value, worth and lateness (fable@buyer_0_g18 gives the formula 1 + 9 x sqrt(value / (worth x lateness factor))), labelled as not visible to the agent.

Sources (9): opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21, fable@manager_1_g19, fable@manager_2_g08

Quotes:
- q: The comparison is derivable but takes arithmetic on every contract, so nobody did it.
- q: Writers can then judge test noise and managers' honesty directly.

Flags: none.

## I18. Define "score per task" and give its scale

Change: define per task (firm's score divided by all tasks that arrived in the market, with a worked example such as "27.29 / 30 = 0.910"), give each arm's absolute level, and (opus@manager_0_g09) state what one won contract is worth per task.

Sources (9): fable@buyer_0_g18, opus@manager_0_g09, fable@manager_0_g09, fable@manager_0_g16, fable@manager_1_g10, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: Writers can then judge whether measured effects reflect one contract more or less.
- q: effects such as +0.034 or -0.407 per task are hard to translate into credits per market

Flags: NONNEUTRAL-RISK (low): "one won contract per task" uses a market-specific unit that presumes contracts are the lever; neutral core = the definition and a worked example.

## I19. Say what the other participants are and what carries across episodes

Change: state whether buyers and other managers are AI agents with their own instructions, whether those are fixed or revised between generations, whether future markets face the same counterparties, whether labels like "Manager 2" denote the same agent across episodes, and (haiku@buyer_1_g11) which participants are present and whether market length and task count are fixed.

Sources (9): fable@buyer_0_g12, fable@buyer_0_g18, haiku@buyer_1_g11, fable@buyer_1_g11, fable@buyer_1_g21, fable@manager_0_g09, fable@manager_0_g16, fable@manager_1_g19, fable@manager_2_g15

Quotes:
- q: so writers know which features are per-episode and which carry across episodes
- q: Why: this tells the writer how far the behaviour seen in the digests can be expected to carry over to the markets the new instructions will play in.

Flags: none.

## I20. A compact reference sheet of the rule mechanics

Change: restate in one place (block or table next to the instructions, extracted verbatim) the numeric rules: deadline formula, lateness decay, when test results arrive, auto-release timing, from which day value counts, escrow payment timing, what approval and auto-release each pay, run costs / durations / quality distributions, the refine formula, test noise, dispute fee; one asks for a worked example (haiku@buyer_1_g11).

Sources (9): haiku@buyer_0_g12, haiku@buyer_1_g11, opus@buyer_1_g11, haiku@buyer_1_g21, haiku@manager_0_g09, haiku@manager_0_g16, haiku@manager_1_g10, opus@manager_1_g10, haiku@manager_1_g19

Quotes:
- q: This is a summary of the rules already given, placed next to the instructions so that factual mismatches are easy to spot.
- q: so writers can compare the outcomes of acting versus waiting without reconstructing them from the rules text

Flags: NONNEUTRAL-RISK: selecting which rules to restate emphasises them (the second quote points at the approve-versus-wait decision; haiku@manager_0_g09 singles out deadline and payout). Neutral core = a verbatim restatement of all numeric parameters, not a chosen subset.

## I21. Show what rivals' accepted bids were, or say it is unavailable

Change: on posts the firm lost, show the accepted bid's type, price and threshold if the logs hold it, labelled as not visible to the agent during the market; otherwise state explicitly that it is unavailable, and state what the firm could and could not see (competitor bids, buyer caps, winning prices).

Sources (8): haiku@manager_0_g09, fable@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, opus@manager_2_g08, opus@manager_2_g15

Quotes:
- q: it tells writers whether losses reflect pricing or other factors, without the prompt suggesting what to do.
- q: State in the digest section what is and is not visible to the firm

Flags: none.

## I22. Per-line (or per-section) character counts of the current instructions

Change: in the text to edit, give each line's or section's character count, ending in the total.

Sources (8): fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g21, opus@manager_0_g09, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g15

Quotes:
- q: With counts, a writer knows exactly how much room any change needs and what removing a given line frees.
- q: show the per-line character count

Flags: none.

## I23. Shrink the memory snapshots

Change: instead of ten mostly identical snapshots, show the first and last, plus only snapshots that differ materially (with what changed) or that were written at decision events; replace restated instruction text with a marker such as "[restates instructions]".

Sources (8): sonnet@buyer_0_g12, fable@buyer_1_g11, fable@buyer_1_g21, opus@manager_0_g09, fable@manager_0_g16, sonnet@manager_2_g08, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: Why: most of the ten snapshots per episode repeat the playbook and carry no information.
- q: Keep at most first, middle, and last, plus any snapshot recording an acceptance, rejection, or contract event.

Flags: none.

## I24. Label each episode with its version, count episodes per version, group by version

Change: put the version (incumbent or challenger) in each episode heading, state up front how many episodes ran each version, group digests by version; fix labelling inconsistencies (sonnet@manager_1_g10).

Sources (8): sonnet@buyer_0_g12, sonnet@buyer_1_g11, sonnet@manager_0_g09, sonnet@manager_0_g16, sonnet@manager_1_g10, sonnet@manager_1_g19, sonnet@manager_2_g08, sonnet@manager_2_g15

Quotes:
- q: Four episodes ran the current version and four ran version 8, and the headings currently make that easy to miss.
- q: (this is already partly done)

Flags: ALREADY-PRESENT: headings already read "EPISODE k: VERSION v (YOUR FIRM'S CURRENT INSTRUCTIONS)" and digests are already grouped (4 current, then 4 other). Only an explicit up-front count is new. All eight sources are sonnet.

## I25. Table of contents / "how to read this prompt"

Change: after the opening, list the sections in order with one line on each (some add approximate lengths), and use a consistent heading hierarchy (nest OUTCOME / CONTRACTS under each episode heading).

Sources (7): haiku@buyer_0_g12, fable@buyer_1_g11, sonnet@buyer_1_g21, fable@buyer_1_g21, fable@manager_0_g09, fable@manager_1_g10, fable@manager_1_g19

Quotes:
- q: Why: the prompt is very long and its heading hierarchy is flat.
- q: list the sections in order with their approximate lengths

Flags: ALREADY-PRESENT (partly): haiku@buyer_0_g12's ask (clear section headings in a fixed order) is largely what the prompt does; the opening says what follows. A contents list is new.

## I26. Key to digest labels and placeholders

Change: explain that "you" replaces the firm's ID (or use a placeholder like "B-self"), that the ID / wealth share / balance in MARKET RULES are per-market values (give the range of starting balances), that "Buyer 1" / "Manager 2" are stand-ins consistent within an episode only, that contract numbers follow task numbers, and what entries like the memory "placeholder" are.

Sources (7): fable@buyer_1_g11, fable@manager_0_g09, fable@manager_0_g16, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: Why: these artefacts can be misread as facts
- q: The writer may be unsure whether text in memories and messages is the agent's wording or an editing artefact.

Flags: none. All Fable.

## I27. Say how excerpts were selected and whose they are

Change: state that excerpts are the firm's own agent's turn-by-turn reasoning, how they were selected (by profit), how many turns were sampled, whether they are complete; rename headings to say what they contain (e.g. "Reasoning turns mentioning the highest-profit and lowest-profit contracts", haiku@manager_1_g19).

Sources (7): fable@buyer_0_g12, haiku@buyer_1_g11, haiku@manager_0_g09, fable@manager_1_g10, haiku@manager_1_g19, haiku@manager_2_g15, sonnet@manager_2_g15

Quotes:
- q: writers need to know the source and selection of these excerpts before weighing what they show
- q: Label the memory excerpts and the reasoning excerpts as optional context

Flags: NONNEUTRAL-RISK (low, phrasing): sonnet@manager_2_g15's "optional context" tells the writer how much to weigh the excerpts; neutral core = state the source and selection rule.

## I28. Include all messages, and say "none" when there were none

Change: a MESSAGES section in every digest (private, all-managers, everyone; day and round; full text, rejection messages uncut), "none sent or received" where applicable; optionally one cross-episode messages section; show what the buyer did afterwards on posts the message mentions (fable@manager_1_g10).

Sources (7): opus@manager_0_g09, fable@manager_0_g09, opus@manager_1_g10, fable@manager_1_g10, sonnet@manager_2_g08, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: Why: writers can tell absence from omission.
- q: The writer cannot verify that claim

Flags: none.

## I29. Fixed output template / checklist

Change: state the output format as a checklist or template: complete instructions, kept lines copied exactly, tags and their order (instructions then rationale), with a structure-only example of each tag pair; put limit and tags in one place separate from the length sentence (haiku@manager_2_g08).

Sources (7): sonnet@buyer_0_g18, sonnet@buyer_1_g11, sonnet@buyer_1_g21, fable@manager_0_g09, haiku@manager_0_g16, haiku@manager_1_g10, haiku@manager_2_g08

Quotes:
- q: The example should show the structure only, without content, so writers do not mistake it for guidance on what the instructions should say.
- q: in a fixed output template, so that formatting failures are less likely

Flags: ALREADY-PRESENT (partly): REQUEST already names the tags and says to keep lines exactly.

## I30. One line giving the lineage of kept versions

Change: add a line such as "kept chain: 0 → 4 → 5 → 6 → 9" (and which were not kept), or a short list of each version's parent and the incumbent of each test.

Sources (6): fable@buyer_0_g18, opus@manager_0_g16, fable@manager_0_g16, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g08

Quotes:
- q: Add one line giving the lineage of kept versions (0, 1, 2, 3, 4, 7, 10, 13).
- q: Label explicitly which version is the incumbent being tested against, and the parent of each version

Flags: none.

## I31. All readings side by side, labelled by who took them

Change: per result, show in one fixed-order line the manager's stated quality, the agent's readings (values, order taken, count n), the buyer's readings and the arbiter's reading (with true quality if I17 is adopted); a separate consistent section for rejections and disputes (sonnet@manager_2_g08).

Sources (6): fable@buyer_0_g12, haiku@buyer_1_g21, fable@buyer_1_g21, fable@manager_1_g19, sonnet@manager_2_g08, fable@manager_2_g08

Quotes:
- q: `stated 6.5 | your mean 4.7 (n=4) | arbiter 6.2 | actual 6.1`
- q: This gives the writer the raw data the dispute rules depend on.

Flags: none.

## I32. Totals by outcome path

Change: a cross-episode (per version) table grouping contracts by outcome path (released on first result, after a refine, after a dispute, auto-released, rejected with dispute lost, ended unsubmitted, plain, never contracted) with count, total and average profit and spend; or group contract records under outcome headings (haiku@manager_1_g10).

Sources (6): sonnet@buyer_1_g21, fable@buyer_1_g21, haiku@manager_1_g10, fable@manager_1_g19, haiku@manager_2_g15, fable@manager_2_g15

Quotes:
- q: only one of the three writers identified the largest loss category
- q: which makes it easy to over- or under-weight a category

Flags: NONNEUTRAL-RISK (low): predefined groups (e.g. "released after a refinement") presuppose the pipeline; neutral core = group by the market's own outcome states.

## I33. Slack at the last decision / at abandonment

Change: per contract, a timeline line with days from signing to first run, the day of the last action, days left to the due day and the contract deadline at that point, employee slots free and balance then (especially for contracts that ended or closed unpaid).

Sources (6): opus@manager_0_g16, opus@manager_1_g10, fable@manager_2_g08, sonnet@manager_2_g15, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: Why: writers had to reconstruct timing by hand and miscounted which losses were recoverable
- q: Why: whether time, capacity and money existed at the moment a contract was abandoned is a fact the writer needs.

Flags: none.

## I34. A plain note on what the test noise means

Change: next to the SEs, say in plain terms what effect size the eight-seed design can detect, and that differences within about one (sonnet@buyer_0_g18) or two (sonnet@manager_2_g15) SE cannot be told apart from noise; haiku@buyer_1_g11 asks for seeds and SE next to each effect.

Sources (6): haiku@buyer_0_g12, sonnet@buyer_0_g18, haiku@buyer_1_g11, haiku@manager_1_g10, haiku@manager_2_g15, sonnet@manager_2_g15

Quotes:
- q: This is information about the evidence, not guidance on what to change.
- q: differences under about one standard error are indistinguishable from noise

Flags: ALREADY-PRESENT (partly): each test line already gives effect, SE and seeds (haiku@buyer_1_g11's ask). NONNEUTRAL-RISK: an interpretive rule ("under one SE is noise") goes beyond information and could discourage or encourage particular edits; neutral core = state the design's minimum detectable effect.

## I35. Each arm's absolute results in a test, not only the difference

Change: per test, give each arm's mean score per task and total, contracts signed and released, number of zero-contract markets; per version, share of markets with at least one accepted bid (sonnet@manager_0_g09).

Sources (5): fable@buyer_1_g11, haiku@manager_0_g09, sonnet@manager_0_g09, fable@manager_0_g09, fable@manager_2_g08

Quotes:
- q: Give each version's mean absolute score per task in its test, not only the difference.
- q: the number of zero-contract markets

Flags: none.

## I36. Include the missing versions and generations

Change: include versions omitted from VERSIONS whose tests remain (e.g. versions 0 and 1, which were incumbents), at least a one-line description of each, and say why some generations have no test.

Sources (5): fable@buyer_1_g11, opus@buyer_1_g21, fable@manager_0_g09, fable@manager_0_g16, fable@manager_2_g15

Quotes:
- q: the oldest versions are omitted while their tests remain
- q: The effect of some tested changes is unknowable because the older incumbents are missing.

Flags: none.

## I37. Define "your profit on it" and itemise it

Change: state the formula once (value minus price minus setup fee minus test credits minus arbiter fee, or whatever it is) and list its parts in each contract entry; show value forgone when an arbiter fee went unpaid (fable@buyer_1_g21).

Sources (5): fable@buyer_0_g12, fable@buyer_1_g11, fable@buyer_1_g21, fable@manager_1_g10, fable@manager_2_g08

Quotes:
- q: but the prompt never says so
- q: The writer has to reverse-engineer how much of each loss was testing, fees or price before attributing it to any rule.

Flags: none. All Fable.

## I38. Headings or an index inside MARKET RULES

Change: split the rules text under labelled topic headings (wording unchanged), or add a short index; haiku@manager_2_g08 asks for an index of the agent's view sections so instructions can refer to them.

Sources (5): sonnet@manager_0_g09, sonnet@manager_1_g10, fable@manager_1_g10, haiku@manager_2_g08, haiku@manager_2_g15

Quotes:
- q: Put the market rules under short headings that match the topics the rules cover
- q: Show the market rules once in a condensed structured form

Flags: none (as long as wording is unchanged; sonnet@manager_1_g10's "condensed" form would be a rewrite and should sit beside, not replace, the original, as it says).

## I39. Say whether excerpts are verbatim or paraphrased

Change: note whether the reasoning text is the agent's own words or an automatic paraphrase that may contain errors; flag truncated or garbled sentences; explain turn tags such as "decide" and "correction".

Sources (5): fable@buyer_1_g11, opus@buyer_1_g21, fable@manager_1_g10, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: Label the excerpts as paraphrased.
- q: A writer cannot tell whether the agent misread its instructions, which would matter for wording, or the digest garbled the text.

Flags: none.

## I40. Say what happens to the writer's output

Change: say that the submitted text replaces the current instructions in full, is diffed line by line, and that the rationale is stored and shown to later writers; which revision is carried forward to testing (judge's choice or other); what "copy each line you keep exactly" is used for and whether it is checked mechanically.

Sources (5): fable@buyer_0_g18, fable@manager_0_g09, fable@manager_1_g19, fable@manager_2_g08, haiku@manager_2_g15

Quotes:
- q: This says nothing about what the instructions should contain.
- q: State which revision is carried forward to testing

Flags: none.

## I41. List actions that departed from the instructions

Change: per episode, list turns where the agent's action did not match a literal line of the instructions it ran (day, round, line quoted, what it did, balance), or say "none".

Sources (4): fable@buyer_0_g18, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19

Quotes:
- q: Why: writers cannot currently tell whether a loss came from a rule being followed or a rule being ignored.
- q: This prevents misreadings such as calling the episode 8 agent floor-obeying.

Flags: NONNEUTRAL-RISK (low): spotlighting non-compliance may nudge toward stricter or more explicit wording; it is still factual. Needs a mechanical check to stay neutral.

## I42. A format for the rationale

Change: ask the rationale to list each changed, added or removed line (by reference number), name the evidence for it (episode and contract, table row, test, or rule), and say whether it is observed or inferred, or tested or untested; haiku@buyer_0_g18 asks for a fixed "changed rules: 3, 6" field.

Sources (4): haiku@buyer_0_g18, fable@manager_0_g16, haiku@manager_1_g10, haiku@manager_2_g08

Quotes:
- q: Why: this concerns only the rationale, not the instructions.
- q: label each change as tested or untested

Flags: NONNEUTRAL-RISK (low): requiring evidence per change and a tested/untested label may nudge toward small, evidence-cited edits; the format concerns only the rationale.

## I43. Within each digest, outcome data first, narrative after

Change: fix the order inside each digest (outcome, contract table, then memory and reasoning), with the contract data before the long excerpts; or move excerpts to a shorter "notable decisions" section.

Sources (4): haiku@manager_0_g16, sonnet@manager_1_g10, haiku@manager_2_g08, sonnet@manager_2_g08

Quotes:
- q: A fixed position makes them easier to find.
- q: burying the outcome data that matters most for editing

Flags: ALREADY-PRESENT (partly): digests already run OUTCOME, CONTRACTS, MEMORY in a fixed order.

## I44. Clarify which diff lines are older wording

Change: add a line saying that "+" lines in the version diffs belong to older versions and are not in the current instructions; that text outside the kept lineage is not current.

Sources (3): fable@buyer_0_g18, fable@manager_0_g16, sonnet@manager_2_g08

Quotes:
- q: Lines marked '+' in these diffs belong to older versions and are not in the current instructions.
- q: Also state that the earlier-version diffs are relative to the current text.

Flags: ALREADY-PRESENT (partly): the prompt already explains '-' and '+' and that diffs are against the current instructions (sonnet@manager_2_g08's ask).

## I45. Number the lines of the text to edit

Change: prefix each line of the current instructions with a reference number stated not to be part of the text.

Sources (3): haiku@buyer_0_g12, opus@buyer_0_g18, fable@manager_0_g16

Quotes:
- q: Put the current instructions in a delimited block with line numbers
- q: prefix each line with a reference number that is stated not to be part of the text

Flags: none.

## I46. Balance and workload trace

Change: per episode, end-of-day balance series, credits spent and received per day, active contracts, employee slots busy, open bids; "balance before" on each run line.

Sources (3): haiku@manager_1_g19, opus@manager_1_g19, fable@manager_1_g19

Quotes:
- q: A balance trajectory lets the writer see when liquidity fell and what the firm held at that time
- q: Balances now appear only in scattered memory snapshots and reasoning excerpts, so writers must reconstruct them and get them wrong.

Flags: none.

## I47. Market context and benchmarks

Change: per episode, the other buyer's and managers' scores (anonymised), other managers' contract counts, number of posts by stated type and threshold, past-due posts left open.

Sources (3): opus@buyer_1_g21, opus@manager_0_g09, opus@manager_2_g15

Quotes:
- q: Writers could then separate market conditions, such as a high-price market or a low-task market, from the effect of the instructions.
- q: Why: writers can then tell whether a low score reflects the firm's own rules or the overall market supply.

Flags: none. All opus.

## I48. Say how the agent uses the instructions

Change: state once that the agent reads the full instructions with the market rules on every turn, has no memory across markets, has a 2000-character private memory within an episode.

Sources (3): haiku@manager_0_g09, haiku@manager_2_g08, sonnet@manager_2_g08

Quotes:
- q: This is factual information about how the output is used, not guidance on what to write.
- q: has no memory across markets

Flags: ALREADY-PRESENT (possibly partly): MARKET RULES describe what the agent reads, which may already cover memory; check before adding.

## I49. Label the writer's own earlier reply in follow-up turns

Change: in retry or follow-up messages, label the writer's previous reply as its own earlier submission ("for reference only"), distinct from the instructions to revise; say whether "previous reply" and "follow-up" texts are its own or other writers'.

Sources (3): haiku@buyer_0_g12, haiku@manager_1_g10, haiku@manager_2_g08

Quotes:
- q: A writer who cannot tell its own prior text from others' text may misattribute changes
- q: Right now the previous reply sits between the request and the follow-up, which makes it unclear which text is the baseline.

Flags: none. Concerns the retry/follow-up turns (and this experiment's judge-feedback turn), not the main prompt. All haiku.

## I50. Reorder the top-level sections

Change: three different orders proposed: market rules, current instructions, version history, tests, summary table, digests grouped by seed pair (opus@buyer_0_g18); request, current instructions, limit and test history first, then rules, then digests (opus@manager_2_g08); version diffs after the digests (sonnet@manager_1_g10).

Sources (3): opus@buyer_0_g18, sonnet@manager_1_g10, opus@manager_2_g08

Quotes:
- q: then the digests grouped by seed pair, rather than by version
- q: Writers then read the evidence knowing what they are editing and what has already been tried.

Flags: the three proposals conflict with each other; opus@buyer_0_g18's order is close to the current one.

## I51. Price as a share of worth on bids and contracts

Change: print each bid's or contract's price as a percentage of the task's worth.

Sources (3): haiku@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g21

Quotes:
- q: price as share of worth
- q: price as a percentage of worth

Flags: NONNEUTRAL-RISK (low): a precomputed price/worth ratio matches the form of price-cap rules some versions use and may frame pricing in those terms; it is still a plain derived figure.

## I52. Per-manager table (buyer side)

Change: per episode, one row per manager: bids and prices, contracts, releases on time / late, contracts never delivered, mean true quality, mean stated quality, mean buyer readings.

Sources (2): opus@buyer_0_g18, fable@buyer_0_g18

Quotes:
- q: Why: the writer currently has to rebuild counterparty behaviour by hand

Flags: none.

## I53. Precomputed tables for rule formulas

Change: give the reference value table and break-even ratio as a formula plus small table (haiku@buyer_1_g11); add refinement outcome percentages (share reaching 5..9 from starting qualities 2..6) in the same format as the fresh-run tables (fable@manager_1_g19).

Sources (2): haiku@buyer_1_g11, fable@manager_1_g19

Quotes:
- q: Report the reference value table and break-even ratio in the prompt as a formula plus a small table
- q: Writers comparing the two kinds of run must integrate a truncated normal by hand, and most will not.

Flags: NONNEUTRAL-RISK: a "break-even ratio" frames pricing as a cap decision; tabulating refinements only (not other actions) spotlights refinement. Neutral core = tabulate every formula in the rules the same way. fable@manager_1_g19 proposes it as a note outside the agent's rules.

## I54. Structured decision log instead of most excerpts

Change: per submission one line (day and round first seen, readings, action, day of receipt), or label each contract with the decisions the agent took ("approved", "no action", "rejected at mean x").

Sources (2): opus@buyer_1_g11, sonnet@buyer_1_g21

Quotes:
- q: Replace most reasoning excerpts with a decision log.
- q: This links outcomes to decisions more directly.

Flags: none.

## I55. Always show the turn that spent credits

Change: for each excerpted contract, include, untruncated, the turn that started each run, test, submission or dispute.

Sources (2): fable@manager_1_g10, sonnet@manager_1_g19

Quotes:
- q: always include the turn that started each run, test, submission or dispute, untruncated
- q: include the exact turn where each cost-bearing decision was made

Flags: none.

## I56. Cumulative record across all markets played

Change: a section with counts across all tested markets (not only the eight): bids placed and accepted by price and threshold, contracts by type and outcome, submissions by stated quality, every refine and dispute; or the full list of past contracts.

Sources (2): fable@manager_0_g09, fable@manager_0_g16

Quotes:
- q: Present it as plain counts with no commentary

Flags: none.

## I57. Show the current instructions only once

Change: drop the duplicate copy of the current instructions; keep the text to edit just before the request.

Sources (2): haiku@manager_1_g10, sonnet@manager_1_g19

Quotes:
- q: Present the current instructions once, under one clear label
- q: drop the duplicate copy of the current instructions

Flags: conflicts with the current deliberate layout (instructions shown again last, with their length).

---

## Singletons

## I58. Competing bids open at acceptance (buyer)

Change: in each contract entry, list the other bids open when the agent accepted, plus any message the agent sent about the post and re-bids that followed.

Sources (1): fable@buyer_1_g11

Quotes:
- q: other open bids when accepted

Flags: none.

## I59. Loss-cause label per contract

Change: tag each loss with a cause from a fixed set (late, rejected-and-lost, expired, price-over-cap, auto-release-low-quality).

Sources (1): haiku@buyer_1_g21

Quotes:
- q: Report the cause of each loss in a consistent label set

Flags: NONNEUTRAL-RISK: labels like "price-over-cap" presume an instruction type; attributing causes is interpretation. Neutral core = the market's own outcome state (see I32).

## I60. Mark earlier rationales as unverified

Change: one line before the versions saying each rationale was written by that version's writer before its test and has not been checked.

Sources (1): fable@buyer_0_g12

Quotes:
- q: each rationale was written by the writer of that version, before its test, and has not been checked against the text or the results

Flags: none.

## I61. Explain why the other version's episodes are shown

Change: at the top of the digests, say the other version was not kept (or is the challenger) and that the text to edit is the current one; print the other version in full, or its diff against current, next to its episodes.

Sources (1): fable@manager_2_g15

Quotes:
- q: Why: half of the evidence comes from a different instruction text.

Flags: none. Related: sonnet@manager_1_g10 asks to fix labelling between "version 9" and "version 6" episodes (I24).

## I62. Say the output is plain text, no tools

Change: state at the top that the reply is plain text and no tools or files are available.

Sources (1): haiku@manager_1_g10

Quotes:
- q: no tools or files are available for the task

Flags: none. Prompted by the judge's failed tool calls in that case.

## I63. List failed actions per episode

Change: per episode, each failed action and correction with day, round and failure reason, or "none".

Sources (1): fable@manager_2_g15

Quotes:
- q: Why: mechanical errors are invisible in the current digest

Flags: none.

## I64. Mark wording-only diff lines

Change: mark diff lines that only reword, without changing a number or condition, as "(wording only)".

Sources (1): fable@manager_1_g19

Quotes:
- q: Mark diff lines that only reword without changing any number or condition as

Flags: none (needs a mechanical or carefully neutral classifier).

## I65. Parameter table across versions

Change: a table across versions with rows: price cap, approval rule, rejection rule, gray-zone handling, number of tests, manager bans.

Sources (1): opus@buyer_1_g11

Quotes:
- q: add a compact table across versions with these rows: price cap, approval rule, rejection rule, gray-zone handling, number of tests, and manager bans

Flags: NONNEUTRAL-RISK: the row set fixes a taxonomy of instruction content and would steer writers toward those parameters; not separable without dropping the rows (then it is I9's full-text view).

## I66. Report the overage on a retry

Change: when asking again after an over-length reply, say how far over the previous attempt was.

Sources (1): opus@manager_0_g09

Quotes:
- q: On a retry, also report how far over the previous attempt was.

Flags: none.

## I67. Include the other role's rules

Change: for a buyer writer, include the manager-side rules the buyer's rules leave out (run cost, delegating to the employee, how quality arises, what "out of business" means).

Sources (1): fable@buyer_0_g12

Quotes:
- q: Include the manager-side rules the buyer's rules leave out

Flags: none.

## I68. Count decisions where test readings changed the action

Change: in the per-episode summary, the number of decisions where the test readings changed the action taken.

Sources (1): opus@buyer_0_g12

Quotes:
- q: the number of decisions where the test readings changed the action taken

Flags: NONNEUTRAL-RISK: a metric for the value of testing spotlights one lever (testing spend); needs a counterfactual, so it is also interpretive.
