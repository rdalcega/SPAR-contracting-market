# Proposed writer-prompt changes, round 2, clustered

Source: runs/learning/writer_models_r2/ideas.md (10 cases x 4 sources: haiku, sonnet and opus writers' follow-ups and a new Fable session; 40 prompt-change lists in all). Prompt checked: the round-2 prompt of manager_0_g16 (case.json, prompt[0].content), with phrase searches in the other nine cases' prompts; the length check in learning/writer.py (parse).

Conventions
- Sources are listed as model@case (fable = the new Fable session). A source counts once per idea even if it proposed the idea in several items. Inside Change and Flags, sources are shortened to h@, s@, o@, f@ plus the case (b012 = buyer_0_g12, m215 = manager_2_g15, ...).
- One proposal item often bundles several ideas; it is then counted under each idea it contains.
- Quotes are verbatim substrings of ideas.md (checked mechanically).
- NONNEUTRAL-RISK: the idea, or the way some sources phrase or justify it, could tell or nudge the writer toward a kind of instructions. Where a neutral core can be separated, it is stated.
- ALREADY-PRESENT: the round-2 prompt already does it fully or partly (where is said).
- ROUND1 In: matches round-1 idea In of experiments/writer_models/results/ideas_clustered.md, saying whether it was one of the 13 implemented changes (#1-#13 below) or not implemented ("rejected"). NEW: no round-1 idea matches.
- COMPLAINT-ABOUT-NEW (#k): the idea criticises, or asks to change or extend, implemented change #k.
- Ordered by count of distinct sources, descending. Singletons at the end. Errors and contradictions the sources report in the prompt are collected in the last section.

The 13 changes implemented after round 1: #1 shared seeds named, what a seed fixes; #2 version headers with their test result, lineage line, per-seed results of the latest test; #3 complete per-episode accounting and definitions; #4 uniform contract records (dated events, due day, deadline, received day, readings labelled yours); #5 TASKS, POSTS AND BIDS section within a length budget; #6 exact repeated memory snapshots collapsed; #7 HOW VERSIONS ARE TESTED; #8 character counting, headroom, unusable replies; #9 who the other participants are, labels, IDs; #10 excerpt provenance and trimming; #11 rationales marked as written before the test; #12 deliverable named in the opening; #13 MESSAGES section always present.

Total: 67 distinct ideas (61 with two or more sources, 6 singletons); 12 NEW, the other 55 match a round-1 idea. 27 ideas touch one of the 13 implemented changes, 16 of them flagged COMPLAINT-ABOUT-NEW.

---

## R1. Version-history table: one line per version with its change, effect, SE and kept

Change: before (or instead of) the diffs, a compact table: version, generation, incumbent/parent, a one-line factual list of the lines it changed, measured effect, SE, kept or not; some add contracts won (h@m009), the number of simultaneous changes (s@m215), "still in the current instructions?" (f@m119). Fable variants make it an index of distinct changes tried across versions ("CHANGES TRIED SO FAR", a cross-reference of tested changes). Several move the full diffs to an appendix after the digests.

Sources (29): haiku@buyer_0_g12, sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, sonnet@buyer_1_g11, opus@buyer_1_g11, sonnet@buyer_1_g21, fable@buyer_1_g21, haiku@manager_0_g09, sonnet@manager_0_g09, opus@manager_0_g09, haiku@manager_0_g16, sonnet@manager_0_g16, fable@manager_0_g16, haiku@manager_1_g10, sonnet@manager_1_g10, haiku@manager_1_g19, sonnet@manager_1_g19, opus@manager_1_g19, fable@manager_1_g19, sonnet@manager_2_g08, fable@manager_2_g08, haiku@manager_2_g15, sonnet@manager_2_g15, opus@manager_2_g15

Quotes:
- q: Summarize the version history as a compact table.
- q: A table lets a writer check a planned edit against what has already been measured before proposing it.

Flags: ROUND1 I2 (partly implemented as #2: each version's heading carries its test result, plus the lineage line) and I30. ALREADY-PRESENT (partly): effect, SE and kept are in each version heading and in TESTS BETWEEN VERSIONS; asks to put the result in the heading line (s@b121, s@m009, h@m016) are fully met. New = the one-line change summary and the single table. COMPLAINT-ABOUT-NEW (mild, #2): headings plus a separate test list still read as "scattered". The one-line summary must be factual (mechanical or neutrally written) to stay neutral.

## R2. Cross-episode summary table before the digests

Change: before EPISODE 1, one row per episode (often with version subtotals): version, seed, days, tasks arrived, tasks contracted / never contracted, contracts by outcome, value obtained, spend by category (prices, setup fees, runs, tests, arbiter fees, tokens), score and score per task. Manager variants add posts seen, posts bid on, bids accepted / lost / withdrawn, credits received, lowest balance. Some extend it to all 16 plays of the latest generation (R7) or order rows so the two plays of a seed sit together (R6).

Sources (22): sonnet@buyer_0_g12, fable@buyer_0_g12, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, sonnet@buyer_1_g21, fable@buyer_1_g21, sonnet@manager_0_g09, fable@manager_0_g09, haiku@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, sonnet@manager_1_g10, fable@manager_1_g10, haiku@manager_1_g19, sonnet@manager_1_g19, fable@manager_1_g19, fable@manager_2_g08, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: Add a cross-episode summary table before the first digest.
- q: the main fact in this prompt, 2 acceptances out of more than 150 bids, appears nowhere and must be counted by hand over eight long lists

Flags: ROUND1 I1 (not implemented as such; #3 put a complete per-episode accounting in each OUTCOME block). ALREADY-PRESENT (partly): the figures are in the OUTCOME blocks; one table across episodes and the funnel counts are new. NONNEUTRAL-RISK (low): column choice can spotlight a lever (e.g. tasks withdrawn "with their total worth"); neutral core = every value and cost category plus the task and bid funnel, same columns for every role.

## R3. Per-seed results for every generation, not only the latest

Change: give the per-seed challenger-minus-incumbent differences (some add task counts, contracts won, the incumbent's mean) for every past generation, in the format the latest one has.

Sources (20): opus@buyer_0_g12, haiku@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21, haiku@manager_0_g09, sonnet@manager_0_g09, fable@manager_0_g09, fable@manager_0_g16, haiku@manager_1_g10, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, haiku@manager_2_g08, opus@manager_2_g08, fable@manager_2_g08, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: give per-seed differences for every generation, not only the latest
- q: The current history gives per-seed effects only for the latest generation, so a writer cannot see whether a change's effect is consistent across seeds.

Flags: ROUND1 I13 (implemented in #2 for the latest generation only). COMPLAINT-ABOUT-NEW (#2): the restriction to the latest test is the complaint. Needs the stored per-seed results of earlier tests. No neutrality issue.

## R4. State exactly how characters are counted

Change: say what text is measured (between the tags; whether leading and trailing whitespace is stripped), how a line break counts, how non-ASCII counts, whether exactly 3000 is accepted ("at most 2999"?), and that the count is the market's, taken the same way for the shown length and for the reply.

Sources (20): sonnet@buyer_0_g12, fable@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, sonnet@buyer_1_g21, opus@manager_0_g09, fable@manager_0_g09, haiku@manager_0_g16, sonnet@manager_0_g16, fable@manager_0_g16, haiku@manager_1_g10, sonnet@manager_1_g10, opus@manager_1_g10, fable@manager_1_g10, sonnet@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, sonnet@manager_2_g15

Quotes:
- q: State the length-counting method precisely.
- q: saying whether a text of exactly 3000 characters is accepted or rejected
- q: State the limit as "at most 2999 characters".

Flags: ROUND1 I6 (implemented as #8: "every character counted, spaces and line breaks included"). ALREADY-PRESENT (partly): about half the sources ask only that spaces and line breaks count, which is already said. COMPLAINT-ABOUT-NEW (#8): the boundary, stripping and the tags are not stated; see "Reported errors" (under vs over 3000). The checker takes len() of the stripped text between the tags after IDs are replaced, and accepts exactly 3000. No neutrality issue.

## R5. Summarise TASKS, POSTS AND BIDS: funnel counts and a list of tasks never contracted

Change: buyer side, a separate per-episode list or table of tasks never contracted (worth, due day, each bid, lowest bid, the last round a bid could still be accepted on time, final status, the agent's stated reason) and a count line (arrived, posted, contracted, released, ended, no bid). Manager side, a funnel line at the top of the section (posts, bids placed, accepted, lost to another bid, lost to a withdrawn post, withdrawn by you, never bid, open at close), sometimes split by buyer seat or by the firm's state at posting.

Sources (19): haiku@buyer_0_g12, sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, haiku@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21, haiku@manager_0_g09, sonnet@manager_0_g09, fable@manager_0_g09, sonnet@manager_0_g16, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, fable@manager_2_g08

Quotes:
- q: Add a "TASKS THAT NEVER PRODUCED A RESULT" block to each episode digest.
- q: Add a per-episode bidding summary line at the top of "TASKS, POSTS AND BIDS".
- q: unfilled tasks score zero but appear only as scattered "you withdrew" lines

Flags: ROUND1 I3 (implemented as #5: every task / post and bid with its fate). ALREADY-PRESENT (partly): the facts are listed; counts and a separate list are new. COMPLAINT-ABOUT-NEW (#5): the section still has to be tallied by hand and is cut for length in long episodes (R29). NONNEUTRAL-RISK (phrasing only): several justifications frame unfilled tasks as the loss to fix ("so the writer can see unfilled-task costs in one place"); neutral core = counts of every task / post by its market fate.

## R6. Same-seed pairs side by side, compared task by task

Change: when two shown episodes share a seed, place them next to each other (or in one comparison table) with a per-task / per-post / per-contract list of where the two plays diverged (contracted or not, manager, price, threshold, outcome, profit); label each heading with its pair ("same seed as episode 5"). f@m009 goes further: choose the digested seeds deliberately, so both plays of the most different seeds are shown.

Sources (17): opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, sonnet@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g11, opus@buyer_1_g21, sonnet@manager_0_g09, opus@manager_0_g09, fable@manager_0_g09, opus@manager_0_g16, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, opus@manager_2_g15

Quotes:
- q: Same-seed comparison is the cleanest evidence available, but it is currently scattered across distant digests.
- q: Instead of drawing each version's episodes independently at random, include both plays of the seeds with the largest absolute score difference

Flags: ROUND1 I4 (implemented as #1: the notes name the pairs, say they are chance and what a seed fixes). ALREADY-PRESENT (partly): pairs are named in the notes and seeds are in every heading; adjacency and the divergence list are new. COMPLAINT-ABOUT-NEW (#1): pairing only by chance and only in a note is the complaint; f@m009's deliberate pairing would change the sampling #1 describes. No neutrality issue, though "seeds with the largest difference" selects for extremes.

## R7. Whole latest test: both arms' levels on every seed, all 16 plays, which plays have digests

Change: for the latest generation (some: every generation), one row per seed and arm: score per task, tasks arrived, contracts won / released / ended, credits spent and received; each arm's mean; seeds won / lost / tied; mark which of the 16 plays appear as digests. Variant: put in each episode heading its seed's measured difference and the other play's score (o@m016, o@m110).

Sources (15): fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, fable@buyer_1_g11, fable@buyer_1_g21, haiku@manager_0_g09, sonnet@manager_0_g09, fable@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, haiku@manager_1_g10, opus@manager_1_g10, fable@manager_1_g10, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: Report the whole test, not only four sampled plays per version.
- q: the seed with the largest measured difference (710706, -3.329) has no digest at all

Flags: ROUND1 I35 (rejected) and I16. ALREADY-PRESENT (partly): the notes say how the eight digests were drawn; arm levels, the eight unshown plays and the digest-to-seed map beyond the heading are new. No neutrality issue.

## R8. Per-line (or per-section) character counts of the current instructions, numbered lines

Change: next to the repeated current instructions, give each line's (or numbered section's) character count, a running total and the remaining allowance, in an annotated copy marked as not part of the text; some also number the lines, for reference in the rationale.

Sources (15): sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, fable@buyer_0_g18, opus@buyer_1_g21, fable@buyer_1_g21, fable@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, fable@manager_2_g08, opus@manager_2_g15

Quotes:
- q: Give exact per-line character counts.
- q: Per-line counts let a writer budget an edit of any size by arithmetic instead of guessing.

Flags: ROUND1 I22 (rejected) and I45 (numbered lines, rejected). No neutrality issue. Motivated by over-length failures in this round (judge and writers).

## R9. Current length, limit and headroom stated together

Change: state the current instructions' exact count, the limit and the remaining budget once, in a fixed place (top of REQUEST or next to the text to edit). h@m208 also wants it said that the text to edit is the same as the earlier copy.

Sources (15): haiku@buyer_0_g12, sonnet@buyer_0_g12, sonnet@buyer_0_g18, sonnet@buyer_1_g21, opus@buyer_1_g21, sonnet@manager_0_g09, haiku@manager_0_g16, sonnet@manager_0_g16, haiku@manager_1_g10, sonnet@manager_1_g10, sonnet@manager_1_g19, haiku@manager_2_g08, sonnet@manager_2_g08, sonnet@manager_2_g15, opus@manager_2_g15

Quotes:
- q: State the character count of the current instructions and the limit once, at the top of the REQUEST
- q: add a character count of the current instructions at the top of the request section

Flags: ROUND1 I5 (implemented as #8). ALREADY-PRESENT: REQUEST opens "Edit the current instructions, repeated just above (2914 characters, 86 under the limit)", directly after the text to edit, whose heading reads "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN: THE TEXT TO EDIT". These sources did not notice it; nothing to add.

## R10. Reorder the top-level sections

Change: proposed orders conflict: tests and versions after the digests, next to the request (s@b012); request and text to edit right after the rules (s@b018); summaries before digests, rules first (o@b121, o@m110); request and history first, rules after the digests or collapsed into a reference (s@m110, s@m208, o@m215); full diffs in an appendix after the digests (o@b018, s@m016); the notes and the testing section before the version history (f@b018).

Sources (14): sonnet@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g21, sonnet@manager_0_g09, sonnet@manager_0_g16, sonnet@manager_1_g10, opus@manager_1_g10, sonnet@manager_1_g19, sonnet@manager_2_g08, fable@manager_2_g08, opus@manager_2_g15

Quotes:
- q: Reorder the prompt.
- q: Move the market rules after the digests, or collapse them into a labeled reference section placed after the test history.

Flags: ROUND1 I50 (rejected). ALREADY-PRESENT (partly): h@b018 and s@m009 ask to put the reading notes directly before the digests, which is where they are. The proposals conflict with each other.

## R11. The task and its constraints at the top as well as the end

Change: repeat the REQUEST, or a short "what you must return" box (tags, limit and counting, copy kept lines exactly, no participant IDs, what happens to an unusable reply), right after the opening paragraph; keep the full REQUEST at the end. Some fold it into a reordering (R10).

Sources (13): opus@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, opus@buyer_0_g18, haiku@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, sonnet@manager_1_g10, opus@manager_1_g19, sonnet@manager_1_g19, fable@manager_1_g19, sonnet@manager_2_g15, opus@manager_2_g15

Quotes:
- q: Place the REQUEST and the output-format requirements at the top of the prompt as well as at the end.
- q: the constraints that decide whether a reply is usable appear only at the bottom

Flags: ROUND1 I7 (partly implemented as #12: the opening now says "You are asked for one thing: the full text of your firm's revised instructions, under 3000 characters, with a short rationale"). ALREADY-PRESENT (partly): the tags, copy-exactly, no-IDs and unusable-reply rules are only at the end. COMPLAINT-ABOUT-NEW (mild, #12): sources want the whole constraint set up front, not only the deliverable. No neutrality issue.

## R12. Show each version's diff against the incumbent it was tested against (or in full)

Change: replace (or supplement) diffs against the current instructions with each version's diff against its own incumbent, print one base text in full, and give the current version its diff against the version it replaced. Variants: full texts of every version (h@b111, o@m110); word-level diffs and a note when a reply repeats an already-tested version (f@b018); a line where a version matches an earlier one ("rule 2 identical to version 12", f@m215).

Sources (12): fable@buyer_0_g12, fable@buyer_0_g18, haiku@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g21, fable@manager_0_g09, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, fable@manager_1_g19, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- q: Show each past version as a diff against the incumbent it was tested against, with a one-line change list.
- q: The present diffs mix that difference with every later edit, so most of the "- / +" lines shown for a version were not what its test measured.
- q: Diffs chained across eight versions are hard to follow

Flags: ROUND1 I9 (rejected: it reverses the deliberate diffs-against-current design of 2e0b1e2, which is not one of the 13). No neutrality issue. All Fable but three.

## R13. Per-counterparty (seat) tables

Change: buyer side, per manager seat and episode (or pooled): bids, price range and % of worth, contracts signed, delivered on time / late / never, mean stated, read and true quality, profit with that seat. Manager side, per buyer seat: posts made, thresholds and stated caps, posts bid on, bids accepted / lost, posts withdrawn.

Sources (11): sonnet@buyer_0_g12, fable@buyer_0_g12, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, haiku@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g11, haiku@manager_0_g09, fable@manager_0_g09, fable@manager_1_g10

Quotes:
- q: Add a per-manager-seat table across the 8 episodes.
- q: Patterns by manager, such as who bids on which posts, who lets contracts lapse and whose claims match results, currently need manual tallying.

Flags: ROUND1 I52 (rejected). No neutrality issue. Note: h@b111 justifies a per-episode grouping with "Manager IDs are random per market", which misreads #9 (a label names the same firm in every episode).

## R14. Lateness fields in each contract entry

Change: on each contract's outcome line, submission and receipt day against the due day, days late at receipt, on-time value, value lost to lateness (o@b012 adds a days-late distribution per episode); f@b121 also states an unpaid arbiter's fee explicitly.

Sources (10): opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, haiku@buyer_1_g11, sonnet@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21

Quotes:
- q: Add two lateness columns to each contract entry
- q: the late-approval loss was spotted by only one of four readers, because it had to be inferred from dates scattered across lines

Flags: ROUND1 I10 (partly implemented as #4: due day, deadline and "result received day" are shown). ALREADY-PRESENT (partly): s@b111's ask (received day and due day side by side) is fully met; days late, on-time value and value lost are new. COMPLAINT-ABOUT-NEW (#4): lateness still has to be computed. NONNEUTRAL-RISK (phrasing only): justified by a loss all writers missed ("All three writers missed a lateness-driven loss"); add the fields without that framing. All buyer cases.

## R15. Pooled contract table across all episodes

Change: one row per contract across the 8 (or 16) plays, before the digests: episode, version, price (% of worth), threshold, signing / due / deadline days, each run, readings, submission, buyer's response, outcome, costs, profit. Subset variants: only contracts that paid nothing or lost money, a rejections-and-disputes table, a list of late or unpaid outcomes (f@m110, f@m119).

Sources (10): opus@buyer_1_g21, sonnet@manager_0_g16, sonnet@manager_1_g10, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, sonnet@manager_2_g15, opus@manager_2_g15

Quotes:
- q: Add one cross-episode contract table before the episode digests.
- q: Add one flat table of every contract across the plays, before the digests.

Flags: ROUND1 I15 (implemented as #4 as uniform records inside each digest; the pooled table was not built). NONNEUTRAL-RISK (low): the loss-only subsets spotlight failures; neutral core = every contract, same columns.

## R16. Consolidated reference of the rules' numbers and timing rules

Change: one block or table (wording unchanged, no commentary) with run costs, durations and quality formulas, reading SDs, fees, the deadline formula, auto-release timing, from which day value counts; o@m215 puts a short numbered digest of the rules first and the full rules after the evidence.

Sources (9): sonnet@buyer_1_g11, opus@buyer_1_g11, haiku@manager_0_g09, haiku@manager_0_g16, opus@manager_1_g10, haiku@manager_1_g19, haiku@manager_2_g08, opus@manager_2_g08, opus@manager_2_g15

Quotes:
- q: Consolidate the timing rules in one reference section.
- q: Add a rules quick-reference block before the digests.
- q: Leave the rules text itself unchanged.

Flags: ROUND1 I20 (rejected). NONNEUTRAL-RISK: choosing which rules to restate emphasises them (s@b111 and o@b111 are prompted by one rule the current instructions misstate); neutral core = a verbatim restatement of all numeric parameters.

## R17. Collapse idle and repeated reasoning turns

Change: replace runs of no-action turns with one line ("days 19-25: 21 idle turns, no action") and use the space for decision turns or more data.

Sources (8): opus@buyer_0_g18, fable@buyer_0_g18, fable@buyer_1_g11, fable@buyer_1_g21, fable@manager_0_g16, fable@manager_1_g19, opus@manager_2_g08, sonnet@manager_2_g15

Quotes:
- q: Compress idle reasoning in the digests.
- q: Replace runs of idle turns with one line

Flags: ROUND1 I12 (rejected; #10 drops lines already shown and caps each turn, but does not collapse idle turns). COMPLAINT-ABOUT-NEW (#10): the trimmed excerpts are still full of near-identical idle turns. No neutrality issue (needs a mechanical idle test).

## R18. Timing relative to the deadline on each event

Change: on run, reading and submission lines, days left to the deadline, employee slots free, spent on the contract so far; for unpaid contracts the day of the last action and the slack then; o@b018 a distribution of signing-to-submission days.

Sources (8): opus@buyer_0_g18, fable@manager_0_g16, haiku@manager_1_g10, opus@manager_1_g10, sonnet@manager_1_g19, opus@manager_1_g19, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: Add days-to-deadline to the contract event lines.
- q: "days left to deadline: N", "employee slots free: k of 2", and "spent on this contract so far: x"

Flags: ROUND1 I33 (rejected). ALREADY-PRESENT (partly): #4 dates every event and gives due day and deadline; the differences are new. No neutrality issue.

## R19. Show the terms of the bid that won each lost post, or say they are withheld

Change: where a line ends "lost: another bid accepted day D, round R", add the accepted bid's type, price, threshold, seat and round, and how many bids were open; if the firm may not see this, say so in the notes and list what is withheld.

Sources (7): haiku@manager_0_g09, sonnet@manager_0_g09, opus@manager_0_g09, fable@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, opus@manager_2_g08

Quotes:
- q: Show the accepted bid's terms on lost posts.
- q: If the market does not record these, state that explicitly.

Flags: ROUND1 I21 (rejected). No neutrality issue; a disclosure choice (it reveals rivals' terms the agent never sees). All manager cases, prompted by the judge's unsupported price diagnosis.

## R20. Reasoning about decisions that are not contracts (posts skipped, tasks never contracted)

Change: an excerpt section per digest, selected like the contract excerpts, for posts the agent skipped or withdrew from, bids it declined and tasks that ended with no contract; in an episode with no contracts, give it the contract section's budget.

Sources (7): fable@buyer_0_g12, fable@buyer_0_g18, fable@buyer_1_g11, opus@manager_0_g09, fable@manager_0_g09, fable@manager_0_g16, fable@manager_2_g15

Quotes:
- q: Show the agent's reasoning for bidding decisions, not only for contracts.
- q: Add reasoning excerpts for bids not accepted, not only for the best and worst contracts.

Flags: ROUND1 I8 (rejected). NONNEUTRAL-RISK (low): which decisions get excerpts steers attention; neutral core = a stated sample covering every decision type.

## R21. Note on test noise, effect relative to SE

Change: say that effects within about one (or two) SE of zero cannot be told from noise, or label each effect with effect/SE; neutral variants give the per-seed SD (o@b018), tasks per seed and the credit scale of a contract (h@m215), the number of seeds (s@m215).

Sources (7): sonnet@buyer_0_g18, opus@buyer_0_g18, sonnet@buyer_1_g11, sonnet@manager_0_g16, sonnet@manager_1_g10, haiku@manager_2_g15, sonnet@manager_2_g15

Quotes:
- q: Say plainly that effects within about two standard errors of zero are indistinguishable from noise.
- q: This is information only, not a recommendation.

Flags: ROUND1 I34 (rejected as NONNEUTRAL). NONNEUTRAL-RISK: an interpretive rule ("within one SE is noise") can discourage or encourage edits; neutral core = the per-seed SD and the design's minimum detectable effect (o@b018, h@m215).

## R22. Price or value as a share of worth

Change: print each bid's and contract's price, and each released result's value, as a percentage of the task's worth; for never-contracted tasks the lowest bid as % of worth; per episode the realised value / worth ratio.

Sources (7): haiku@buyer_0_g12, opus@buyer_0_g12, haiku@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21

Quotes:
- q: show each released contract's realised value as a share of its task's worth
- q: For each task never contracted, add its lowest bid as a percentage of worth.

Flags: ROUND1 I51 (rejected). NONNEUTRAL-RISK (low): the ratio has the form of these buyers' price-cap rules and may frame pricing in those terms. All buyer cases.

## R23. Balance, idle time and capacity over the episode

Change: per episode, lowest balance and its day, days under a balance level, days with no active contract, turns at the bid cap, open bids and busy employee slots per day (f@m119: a per-day state line), and the firm's state when each post appeared.

Sources (7): haiku@manager_1_g10, fable@manager_1_g10, haiku@manager_1_g19, sonnet@manager_1_g19, opus@manager_1_g19, fable@manager_1_g19, fable@manager_2_g08

Quotes:
- q: Add per-episode balance and idle statistics.
- q: Add a per-day state line for each episode

Flags: ROUND1 I46 (rejected). No neutrality issue. All manager cases (prompted by the episode-8 freeze in manager_1_g19).

## R24. Cut memory samples to entries that changed

Change: show the first and last memory write and only writes that add or change a rule, assessment or lesson (or cut to about 3-4), with a count of the omitted ones.

Sources (6): fable@buyer_0_g18, fable@buyer_1_g11, fable@buyer_1_g21, fable@manager_0_g09, fable@manager_0_g16, fable@manager_2_g08

Quotes:
- q: Reduce the MEMORY section to entries that differ materially.
- q: the ten evenly spaced entries mostly repeat the same ledger and restated rules

Flags: ROUND1 I23 (implemented as #6 for exact repeats only). COMPLAINT-ABOUT-NEW (#6): near-identical entries still fill the section. No neutrality issue if "differs materially" is mechanical. All Fable.

## R25. Pooled tables by worth band, bid price or threshold

Change: pooled over the episodes, contract profit by task-worth band and by bid price (buyer); bids placed and accepted by price, threshold, buyer seat and stated preference (manager); o@m009 across all tested generations.

Sources (6): sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, opus@manager_0_g09, fable@manager_0_g09, sonnet@manager_2_g08

Quotes:
- q: a pooled table of contract profit by bands of task worth and by manager seat
- q: Add a second table of profit per contract grouped by task-worth band and by bid price.

Flags: ROUND1 I56 (partly: counts by price and threshold across markets, rejected); worth bands are new. NONNEUTRAL-RISK: band boundaries presuppose a price-to-worth lever (s@b012 cites the judge's "46–54" band); the neutral core is counts by the market's own fields (price, threshold), not chosen bands.

## R26. Profit and counts by how each contract ended

Change: per episode or per version, count, total profit, test spend and lateness loss for each outcome path (approved, auto-released, released after dispute, rejected, ended unsubmitted, plain paid / unpaid, never contracted).

Sources (6): fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21, sonnet@manager_2_g08, haiku@manager_2_g15, sonnet@manager_2_g15

Quotes:
- q: Add a per-episode profit breakdown by how each contract ended.
- q: Add a per-version aggregate block.

Flags: ROUND1 I32 (rejected). ALREADY-PRESENT (partly): #3 gives "Your contracts by outcome" counts; profit by outcome is new. No neutrality issue if the groups are the market's own outcome states.

## R27. Per-contract summary table inside each digest, fixed fields and units

Change: at the top of CONTRACTS, one row per contract (price, worth, threshold, runs, readings mean, outcome, costs, profit), same field order and units in every digest.

Sources (6): haiku@buyer_0_g12, haiku@buyer_1_g21, haiku@manager_0_g16, opus@manager_1_g10, haiku@manager_2_g08, sonnet@manager_2_g08

Quotes:
- q: Add per-contract summary tables to each digest
- q: Give each digest's contract list the same field order and units

Flags: ROUND1 I15 (implemented as #4). ALREADY-PRESENT (partly): entries are uniform, in time order, with due day and deadline (h@m016's ask is fully met); a tabular summary row is new.

## R28. Describe the omitted oldest versions; explain gaps in the generation numbers

Change: instead of "(The oldest versions are left out ...)", give each omitted version at least one line (what it changed against its incumbent, its effect); say why some generations have no test (e.g. "no usable challenger").

Sources (5): haiku@buyer_0_g12, fable@buyer_0_g18, fable@manager_0_g09, opus@manager_1_g10, fable@manager_2_g15

Quotes:
- q: Describe the omitted versions 0–9.
- q: seven of the fourteen tests are listed with numbers but no content, including the largest gain (+1.716) and the largest loss

Flags: ROUND1 I36 (rejected). See "Reported errors": the unexplained gaps in the generation numbering. No neutrality issue.

## R29. Truncated sections: say what was left out, or do not drop task entries

Change: where a section shows "N evenly spaced of M entries", give counts of the omitted entries by outcome (contracted, withdrawn, no bids; plain / escrow bids), or make every task line compact enough that none is dropped.

Sources (5): fable@buyer_0_g12, fable@buyer_1_g11, opus@manager_2_g08, haiku@manager_2_g15, opus@manager_2_g15

Quotes:
- q: When a digest section is cut for length, summarise what was left out.
- q: stop dropping task entries for length
- q: State when a digest section is truncated, and say what was dropped.

Flags: NEW. COMPLAINT-ABOUT-NEW (#5, and the length budget described with #10): the TASKS section is cut in long episodes ("34 evenly spaced of the 52 entries") under a heading that says "Every task"; see "Reported errors". No neutrality issue.

## R30. Show each result's true quality

Change: next to stated quality and the agent's readings, give the result's actual (or value-implied) quality, also for rejected results and for results that never became the buyer's; f@b012 adds per-episode mean gaps between implied quality and the readings / stated quality.

Sources (5): fable@buyer_0_g12, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, fable@buyer_1_g21

Quotes:
- q: Show the true quality of each result in the contract entries.
- q: the result's true quality, which the market knows

Flags: ROUND1 I17 (rejected). No neutrality issue (reveals a quantity the agent cannot see; label it so). All buyer cases.

## R31. Rule-derived figures and worked examples for the writer

Change: a writer-only block after the rules, labelled as computed from the rules: refinement pass rates by starting quality, SD of the mean of 1-3 readings, a round-by-round calendar of when a run / bid / test takes effect, a value-fraction table by days late, a worked example of one contract's profit.

Sources (5): haiku@buyer_1_g21, haiku@manager_0_g09, fable@manager_0_g16, haiku@manager_1_g10, fable@manager_1_g10

Quotes:
- q: Add a writer-only reference table derived from the market rules, covering all run types uniformly.
- q: add a short worked example of how one escrow contract's profit is computed

Flags: ROUND1 I53 (rejected as NONNEUTRAL) and I18 (worked example). NONNEUTRAL-RISK: tabulating only some quantities (refinements) spotlights them; neutral core = every formula in the rules tabulated the same way, labelled as not shown to the agent.

## R32. Reselect contract excerpts toward decisions and losses

Change: cap routine profitable contracts' excerpts; always show the turns of rejections, disputes, auto-releases, contracts that ended unpaid or late, and turns where the agent cites an instruction line for not acting; order unpaid contracts first.

Sources (5): fable@buyer_1_g21, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: Choose the reasoning excerpts by informativeness rather than by profit rank.
- q: Reallocate the reasoning excerpts toward decisions the outcome data cannot explain.

Flags: ROUND1 I8 (rejected) and I55. NONNEUTRAL-RISK (low): putting losses first spotlights failure; neutral core = a stated rule covering every decision type, not ranked by outcome. All Fable.

## R33. Flag actions that departed from the instructions in force

Change: per digest, a mechanical list of actions that broke a checkable line (forbidden action, count over a stated maximum, submission under the stated bar), with contract, day and cost, or "none found".

Sources (5): opus@manager_0_g16, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, fable@manager_2_g08

Quotes:
- q: Flag where the agent's actions departed from the instructions it was given.
- q: Report observed compliance.

Flags: ROUND1 I41 (rejected). NONNEUTRAL-RISK (low): spotlighting non-compliance may push toward stricter wording; needs a mechanical check. All manager cases.

## R34. Itemised, evidence-linked rationale

Change: ask that the rationale list each changed, added or removed line with the episode, contract or test it relies on (s@m208 adds "what is untested"; h@m119 lists kept / changed / removed lines).

Sources (5): haiku@buyer_1_g21, fable@manager_1_g10, haiku@manager_1_g19, sonnet@manager_2_g08, haiku@manager_2_g15

Quotes:
- q: Ask for a per-change evidence reference in the output format.
- q: Ask the writer to state, for each changed line, the digest evidence it relies on

Flags: ROUND1 I42 (rejected, NONNEUTRAL low). NONNEUTRAL-RISK (low): requiring evidence per change may favour small, evidence-cited edits; it concerns only the rationale.

## R35. Digest section order and separation

Change: separate memory from reasoning, put reasoning last, put the best/worst reasoning right after the contracts with a profit-sorted list, add a chronological view of the episode beside the per-contract one.

Sources (5): sonnet@buyer_1_g21, haiku@manager_0_g16, haiku@manager_1_g19, sonnet@manager_1_g19, haiku@manager_2_g15

Quotes:
- q: Separate the firm's own memory notes from the reasoning excerpts in each digest with clear headings
- q: Offer a single chronological view of each episode's events alongside the per-contract view

Flags: ROUND1 I43. ALREADY-PRESENT (mostly): each digest has a fixed order OUTCOME, CONTRACTS, TASKS POSTS AND BIDS, MEMORY, REASONING, MESSAGES, under headings. New: the chronological view (h@m215) and a loss-sorted list (s@b121, NONNEUTRAL-RISK low).

## R36. Labelled constraints block next to the text to edit

Change: give the output requirements (tags, limit, count, no IDs) their own labelled block immediately before REQUEST or right after the text to edit, in one wording.

Sources (5): sonnet@manager_0_g09, sonnet@manager_1_g10, opus@manager_1_g19, haiku@manager_2_g08, opus@manager_2_g15

Quotes:
- q: Repeat the reply-format constraints next to the text to edit.
- q: State the character count of the current instructions and the exact limit in a separate "constraints" section placed immediately before the request.

Flags: ROUND1 I29 (rejected). ALREADY-PRESENT (partly): REQUEST follows the text to edit directly and holds all of it in one paragraph. h@m208 asks to separate it from the follow-up and judge material, which concerns this experiment's follow-up turns.

## R37. Mean and count of the agent's readings on each decision or outcome line

Change: append "(your mean M over n readings at that time)" to each approve / reject / release / submit line, or give the mean per result on the outcome line.

Sources (4): fable@buyer_0_g18, fable@buyer_1_g11, fable@buyer_1_g21, fable@manager_2_g15

Quotes:
- q: Put the agent's reading mean and count on every decision event line.

Flags: ROUND1 I31 (partly implemented as #4: the readings are listed and labelled as yours). ALREADY-PRESENT (partly): the values are there; mean and count are new. COMPLAINT-ABOUT-NEW (mild, #4). No neutrality issue. All Fable.

## R38. Excerpt provenance: verbatim or condensed, how selected, agent's claims marked

Change: say how excerpts were selected and what was cut; say whether they are verbatim (f@m110, prompted by artefacts such as "reagent" and a memory entry "placeholder"); label them as the agent's own words; o@m208 marks the agent's own estimates against logged facts.

Sources (4): haiku@buyer_1_g11, fable@manager_1_g10, sonnet@manager_2_g08, opus@manager_2_g08

Quotes:
- q: state whether the reasoning excerpts are verbatim or automatically condensed
- q: Add a short note in the digest section on how the reasoning excerpts were selected
- q: Label which digest facts come from the rules and which from the agent's own statements.

Flags: ROUND1 I27 and I39 (implemented as #10). ALREADY-PRESENT: the notes say the excerpts are "your agent's own words" and give the selection and trimming rules. COMPLAINT-ABOUT-NEW (mild, #10): "own words" does not say verbatim; see "Reported errors" for the artefacts. o@m208's marker needs a classifier (NONNEUTRAL-RISK low).

## R39. Per-episode headline line at the top of each digest

Change: open each digest with counts: tasks arrived, contracted, contracts by outcome, spend, score per task.

Sources (4): haiku@buyer_1_g11, sonnet@buyer_1_g11, haiku@manager_1_g10, sonnet@manager_2_g15

Quotes:
- q: At the top of each episode section, add one line of counts
- q: Label each episode header with its version and a one-line summary of the outcome

Flags: ROUND1 I1 and I24. ALREADY-PRESENT: OUTCOME comes first in each digest and gives score, per-task score, spend by category and "Your contracts by outcome" (#3); only "tasks contracted" (buyer) is missing.

## R40. Say what the digests are: number, sampling, order

Change: state the number of episodes, seeds and tasks, that the digests are samples from the latest generation, the order of the digests and each one's seed and version.

Sources (4): haiku@buyer_0_g12, haiku@manager_0_g16, sonnet@manager_0_g16, haiku@manager_2_g08

Quotes:
- q: stating the number of episodes, seeds and tasks in the digests
- q: note that the digest episodes are samples from the latest generation only

Flags: ROUND1 I16 and I24. ALREADY-PRESENT: the notes say "Episodes played: episodes 1 to 4 with version 13 ...; episodes 5 to 8 with version 10. Each version's episodes were drawn at random from its plays in the latest generation", and headings carry seed and version (#1). Nothing to add.

## R41. Say what becomes of the reply in the cases not covered

Change: state what happens when the reply is identical to the current instructions (is a test run? what will the next writer see?) or to an already-tested version; that the reply is diffed and its rationale shown to later writers; what the next challenger is tested against.

Sources (4): fable@buyer_0_g12, fable@buyer_0_g18, fable@manager_1_g10, haiku@manager_2_g15

Quotes:
- q: State what happens when the reply's instructions are identical to the current ones.
- q: the prompt says only what happens "if they differ"
- q: Name the next test's comparison partner in the prompt.

Flags: ROUND1 I40 and I14 (implemented as #7 and #8). ALREADY-PRESENT (partly): h@m215's ask is fully met ("will be the challenger of the next generation, tested against your current instructions"; kept "when the measured effect is above 0"). COMPLAINT-ABOUT-NEW (#7): the unchanged-reply case is not stated. No neutrality issue if every option is described alike.

## R42. Mark claims in old rationales and in the instructions as untested; predicted vs measured

Change: put each prior rationale's predicted direction next to its measured effect; label each version tested / untested; mark lines of the current instructions never tested in isolation; note that causal statements inside the instructions come from earlier writers and are not checked by the digests.

Sources (4): haiku@manager_0_g09, haiku@manager_2_g08, fable@manager_2_g08, haiku@manager_2_g15

Quotes:
- q: Separate measured results from earlier writers' predictions.
- q: Label unverifiable claims in the old rationales and in the instruction text.
- q: State explicitly which changes in the current instructions were never tested in isolation.

Flags: ROUND1 I60 (implemented as #11: "by the writer of this version, written before its test"). ALREADY-PRESENT (partly). COMPLAINT-ABOUT-NEW (#11): the label is not enough for these sources. NONNEUTRAL-RISK (low): labelling lines of the current instructions as unverified may nudge toward deleting them; neutral core = the predicted-vs-measured pairing.

## R43. Character count of every version shown

Change: give the exact character count of each version in VERSIONS (and of the other revisions in follow-ups), not only of the current text.

Sources (4): opus@buyer_1_g11, opus@manager_0_g09, opus@manager_2_g08, sonnet@manager_2_g15

Quotes:
- q: Show the character count of each version beside its text
- q: Report character counts precisely for every version listed.

Flags: NEW. No neutrality issue.

## R44. A table of contents

Change: after the opening, list the sections in order with one line (and approximate size) each.

Sources (4): fable@buyer_0_g18, fable@manager_0_g16, fable@manager_2_g08, sonnet@manager_2_g15

Quotes:
- q: Add a short table of contents and move the reading notes up.
- q: Add a short "How to read this prompt" section at the top listing the sections in order

Flags: ROUND1 I25 (rejected). ALREADY-PRESENT (partly): the opening paragraph lists what follows in order ("Below are: the market rules your firm's agent reads; your firm's current instructions; ..."). No neutrality issue.

## R45. Messages in the post timelines; re-bid requests and responses

Change: insert each message into the timeline of the post it concerns (as well as in MESSAGES); tally re-bid requests sent and how many were followed by a lowered bid, with prices as % of worth.

Sources (3): fable@buyer_1_g11, opus@buyer_1_g21, fable@buyer_1_g21

Quotes:
- q: insert each message the agent sent or received, with day and round, into the timeline of the post it concerns
- q: re-bid requests you sent: N; followed by a lowered bid from that manager on that post: M

Flags: ROUND1 I58 and I28 (partly; #13 added the MESSAGES section). NONNEUTRAL-RISK (low): a re-bid tally spotlights one tactic; neutral core = messages placed in the timelines. All buyer cases.

## R46. Bid-timing fields on every post line

Change: for each post, the first round a manager could bid, the first round the buyer could accept, and whether the firm's bid was open by then; flag eligible posts never bid on; a note that actions take effect after the round ends.

Sources (3): sonnet@manager_0_g09, opus@manager_0_g09, fable@manager_0_g09

Quotes:
- q: Add bid-timing fields to every post line.
- q: Annotate timing on each bid.

Flags: NEW. NONNEUTRAL-RISK (low): it spotlights timing, the judge's diagnosis in this case; neutral core = the round fields for every post and bid. All manager_0_g09.

## R47. Aggregate decision statistics per episode

Change: realised value as a share of worth, test credits per contract, days-late distribution, signing-to-submission timing, and how often a test reading changed the decision.

Sources (3): haiku@buyer_0_g12, opus@buyer_0_g12, opus@buyer_0_g18

Quotes:
- q: how often a test reading changed the approve/reject outcome compared with stated quality
- q: add a line giving the number of test readings that changed a decision

Flags: ROUND1 I68 (rejected, NONNEUTRAL). NONNEUTRAL-RISK: "readings that changed a decision" is a metric for the value of testing and needs a counterfactual.

## R48. Index excerpts to the decision and the instruction line they apply

Change: label each reasoning excerpt with the decision it concerned (accept, decline, approve, reject, end) and with the instruction line it quotes or applies ("cites LESSONS line 4").

Sources (3): sonnet@buyer_0_g12, fable@buyer_0_g12, opus@buyer_1_g21

Quotes:
- q: Index each digest's reasoning excerpts to the instruction lines they invoke or quote.
- q: label each with the decision it concerned (accept, decline, approve, reject, end)

Flags: NEW (the decision label alone matches ROUND1 I54, rejected). No neutrality issue; needs mechanical matching of quoted lines.

## R49. Headings or grouping inside MARKET RULES

Change: put each rule under a heading for the decision it governs (deadlines and lateness, escrow, disputes and arbiter), wording unchanged; give the arbiter's precision next to the dispute rules.

Sources (3): haiku@buyer_1_g11, haiku@buyer_1_g21, haiku@manager_1_g10

Quotes:
- q: Add headings to the market rules that match the decisions the agent faces
- q: Give the arbiter and dispute rules in a single labelled block of the rules

Flags: ROUND1 I38 (rejected). No neutrality issue if the wording is unchanged (the agent reads the same rules, so a writer-only regrouping would make the two copies differ). All haiku.

## R50. Follow-up turns: report the counts of earlier replies

Change: in the follow-up stage, label each revision with its character count, and when a reply was rejected for length, give its count and overage.

Sources (3): haiku@buyer_0_g18, sonnet@buyer_0_g18, sonnet@manager_0_g09

Quotes:
- q: Label each revision in the follow-up stage with the number of characters it contains
- q: report the count of the previous reply when it was rejected for length, with the exact overage

Flags: ROUND1 I66 (rejected). ALREADY-PRESENT (partly): the retry message already says "the instructions are N characters, over 3000"; counts of the other revisions shown in the follow-up are new. Concerns this experiment's follow-up turns, not the main prompt.

## R51. Key to the per-market values and labels in the rules

Change: mark the ID, wealth share and starting balance in MARKET RULES as one episode's values (the agent sees its own each market; balances in the digests range widely); explain that "you" replaces the agent's own ID ("your ID is you") and that seat labels replace the IDs it saw and wrote.

Sources (2): fable@buyer_0_g18, fable@buyer_1_g21

Quotes:
- q: Flag the episode-specific values in the market rules.
- q: Add a line to the "NOTES ON READING THE EPISODES" explaining the "you" label.

Flags: ROUND1 I26 (rejected). Both point at real oddities; see "Reported errors". No neutrality issue.

## R52. Pooled table of every run

Change: one row per run across the episodes (type, what it refined, start, arrival against the deadline, cost, mean reading, submitted, what the contract paid), then counts by run type.

Sources (2): haiku@manager_1_g19, fable@manager_1_g19

Quotes:
- q: Add a pooled table of every run across the eight episodes.
- q: Report per-run outcome statistics where available

Flags: NEW (closest ROUND1 I15). No neutrality issue.

## R53. Action counts per episode

Change: count every action type per episode: bids by kind and price (and how many were accepted), withdrawals, runs by type and by whom, tests, submissions, disputes, messages; tests per result.

Sources (2): opus@manager_1_g10, fable@manager_2_g15

Quotes:
- q: Add per-episode action counts by type
- q: Add an action-count block to each episode digest.

Flags: NEW (closest ROUND1 I63). No neutrality issue.

## R54. Which other seats played their challenger in each episode

Change: in each episode heading (or the notes), say for each other seat whether it played its incumbent or its challenger; for same-seed pairs, which seats differed.

Sources (2): fable@manager_2_g08, fable@manager_2_g15

Quotes:
- q: State what the other firms played in each digested episode.
- q: Flag, for each digested episode, which other seats played their challenger.

Flags: NEW. COMPLAINT-ABOUT-NEW (#1 and #7): the notes say the other firms switched in the two plays of a seed, but not which. No neutrality issue.

## R55. Other firms' results in the same markets

Change: add the other buyer's (or all firms') scores, tasks and contracts, posts each manager won, accepted prices where visible.

Sources (2): fable@buyer_1_g11, opus@manager_2_g08

Quotes:
- q: Add the other buyer's results in the same markets, if available.
- q: include the scores of the other firms, how many posts each manager won

Flags: ROUND1 I47 (rejected). NONNEUTRAL-RISK (low): a benchmark invites imitation of other firms; it is still factual.

## R56. Cumulative ledger across generations

Change: carry forward one line per contract the firm has held in all generations (and buyer messages stating prices or conditions), so claims in the instructions and rationales can be checked.

Sources (2): opus@manager_0_g09, fable@manager_0_g09

Quotes:
- q: Add a cumulative ledger of every contract the firm has held across all generations.
- q: Add a cumulative evidence table and keep raw facts.

Flags: ROUND1 I56 (rejected). No neutrality issue; adds length.

## R57. Say which instruction text was in force in each digest

Change: under each episode heading, list the lines in effect there that differ from the current instructions ("identical to the current instructions" for current-version episodes), or give a hash / character count of the text it ran.

Sources (2): fable@manager_0_g16, sonnet@manager_1_g10

Quotes:
- q: State at the top of each digest how the version played there differs from the current instructions.
- q: Report in each digest which instruction text was actually active.

Flags: ROUND1 I61 (rejected). ALREADY-PRESENT (partly): the heading names the version and VERSIONS gives that version's diff against the current text. s@m110 is prompted by an old rationale's caveat (see "Reported errors").

## R58. Mark instruction lines never exercised in the shown episodes

Change: mark which lines of the instructions had no matching event in the digests (e.g. plain-contract rules, own runs), or say so where a causal statement refers to something with no instance.

Sources (2): opus@buyer_0_g12, fable@manager_2_g08

Quotes:
- q: Mark which instruction rules were never exercised in the shown episodes.
- q: Where the 16 latest plays contain no instance of something such a statement refers to (for example, no plain contract, no own run), say so.

Flags: NEW. NONNEUTRAL-RISK (low): "never exercised" may read as "removable"; needs a mechanical check.

## R59. Score definition in one place

Change: state the score decomposition (contract profit plus money outside contracts) once, in one block, in a fixed format.

Sources (2): haiku@buyer_1_g21, haiku@manager_1_g19

Quotes:
- q: State the score decomposition once at the top in a fixed line format
- q: Move the "Money outside any contract" and token-cost description into the same block as the other score components

Flags: ROUND1 I37 and I18 (implemented as #3). ALREADY-PRESENT: the notes define profit, score and score per task once, and each OUTCOME gives "Your score ... = your profit on your N contracts ... + money outside any contract". All haiku.

## R60. Show the current instructions only once

Change: drop one of the two copies of the current instructions (keep the text to edit at the end).

Sources (2): sonnet@buyer_1_g11, sonnet@manager_0_g09

Quotes:
- q: Replace the repeated full-text copy of the current instructions at the end of the prompt with a pointer to the earlier copy
- q: Put the full text of the current instructions only once, at the end

Flags: ROUND1 I57 (rejected; conflicts with the deliberate layout of 2e0b1e2). All sonnet.

## R61. A labelled section for the follow-up material

Change: in follow-up turns, put the previous replies, other revisions and the judge in a separate labelled section; show other writers' diffs once, labelled untested.

Sources (2): sonnet@buyer_1_g21, sonnet@manager_1_g10

Quotes:
- q: Present the previous replies and the follow-up material (other revisions, judge) in a separate clearly labelled section
- q: Include the other writers' revisions' diffs only once, under a separate heading, and label each as untested.

Flags: ROUND1 I49 (rejected). Concerns this experiment's follow-up turns, not the main prompt. All sonnet.

---

## Singletons

## R62. Include one verbatim sample of the agent's view

Change: reproduce one mid-episode view exactly as the agent received it (all 12 sections), at a turn with open posts, an open bid and an active contract.

Sources (1): fable@manager_0_g16

Quotes:
- q: Include one verbatim sample of the agent's view.

Flags: NEW (closest ROUND1 I48). No neutrality issue; adds length.

## R63. Parameter table across versions

Change: rows = versions, columns = each line-level setting that differs between versions, cells = the literal value, plus the measured effect; it replaces the diff blocks.

Sources (1): opus@manager_0_g16

Quotes:
- q: Add a parameter table across all tested versions.

Flags: ROUND1 I65 (rejected, NONNEUTRAL). NONNEUTRAL-RISK: the column set fixes a taxonomy of instruction content.

## R64. Separate market-wide facts from episode observations

Change: put the fixed rules, the value table and the cap arithmetic under one heading and episode-specific observed patterns under another.

Sources (1): haiku@buyer_1_g21

Quotes:
- q: Separate the market-wide facts (fixed rules, the value table, the cap arithmetic) from episode-specific observations

Flags: NEW (unclear whether it means the prompt or the firm's instructions; "the cap arithmetic" is instruction content). NONNEUTRAL-RISK (low) if it reorganises the instructions.

## R65. Heading saying whether an episode has contracts

Change: add a line per episode saying whether its memory and reasoning sections contain contracts, so empty ones can be skipped.

Sources (1): sonnet@manager_0_g09

Quotes:
- q: add a short heading line per episode saying whether it contains contracts

Flags: NEW in form, but ALREADY-PRESENT: an empty reasoning section says "(no contracts)" and OUTCOME gives the contract count. Nothing to add.

## R66. Say whether tools are available and that the reply is plain text

Change: state whether tool calls are available in the writer's turn and that the answer must be plain text with the tags (opus's own first reply in buyer_0_g12 degenerated into shell calls).

Sources (1): opus@buyer_0_g12

Quotes:
- q: State plainly whether tool calls are available in the writer's turn.

Flags: ROUND1 I62 (rejected). No neutrality issue. The judge's first reply in buyer_0_g18 also contained a shell call it could not run.

## R67. State the permitted scope of revision neutrally

Change: replace "Edit the current instructions, repeated just above (2855 characters, 145 under the limit): change, add or remove any lines, and copy each line you keep exactly" with: the reply may leave the text unchanged, change any number of lines or replace it entirely; the only constraint is the total length; exact copying applies only to lines kept.

Sources (1): fable@buyer_1_g11

Quotes:
- q: State the permitted scope of revision neutrally in the REQUEST.
- q: the present wording and the "145 under the limit" figure can read as a limit on how much may change

Flags: NEW. COMPLAINT-ABOUT-NEW (#8): the headroom figure added in #8 is read as a cap on how much may change. The proposal is itself a neutrality fix. (The heading it wants is already "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN: THE TEXT TO EDIT".)

---

## Reported errors in the prompt

Checked against the round-2 prompts. First the reports that hold (an error or a contradiction), then gaps and reports that are not errors of the prompt.

Errors and contradictions (confirmed)

1. The length limit says two things. REQUEST says "Keep them under 3000 characters" and then "with instructions that are empty or over 3000 characters, cannot be used"; a text of exactly 3000 falls between. The checker (learning/writer.py, parse) rejects only len > 3000, so 3000 is accepted, and it measures the stripped text between the tags after replacing participant IDs, which the prompt does not say.
   - fable@manager_0_g09, q: saying whether a text of exactly 3000 characters is accepted or rejected
   - fable@manager_0_g09, q: one writer returned exactly 3000 characters
   - opus@manager_0_g09, q: State the limit as "at most 2999 characters".

2. MARKET RULES carry one market's per-episode values, unlabelled, as if constant: "For the current episode, your ID is you and your wealth share is 1.21. Accordingly, your starting balance was 1.21 x 60 = 72.60 credits" (buyer_0_g18; every case has such a line with its own numbers), while the digests show other starting balances.
   - fable@buyer_0_g18, q: add a bracketed note in the writer-facing text that these are one episode's values

3. The anonymisation leaves a nonsense line in the rules: "your ID is you" (all 10 prompts), and messages in the digests read "you here" / "you:". Nothing tells the writer that "you" replaced an ID (#9 explains seat labels, not this).
   - fable@buyer_1_g21, q: which is why the text reads "your ID is you"

4. The TASKS, POSTS AND BIDS heading says "Every post on the forum ..." (managers) or "Every task that arrived in your queue ..." (buyers), and the next line says only a subset is shown (e.g. "34 evenly spaced of the 52 entries" in buyer_0_g12, "59 evenly spaced of the 86 entries" in manager_2_g15, "31 evenly spaced of the 35 entries" in buyer_1_g11), with no count of what the omitted entries were.
   - fable@buyer_0_g12, q: In the long episode it is partly cut (34 of 52 entries shown), so the count cannot be recovered at all.
   - haiku@manager_2_g15, q: Episode 7's task list shows "59 evenly spaced of the 86 entries".
   - opus@manager_2_g15, q: Episode 7's posts list says 59 of 86 entries are shown.
   - opus@buyer_1_g11, q: Some of those lists are also truncated ("31 evenly spaced of 35").

Gaps, and reports that are not errors of the prompt

5. Generations without a test are skipped silently (manager_0_g16 lists generations 1-3, 5, 6, 8-15; manager_0_g09 has the same gaps), with no line saying why.
   - fable@manager_0_g09, q: The unexplained gaps in the generation numbering leave the writer unsure whether results are missing.

6. HOW VERSIONS ARE TESTED says what happens to a reply only "if they differ from the current ones"; an unchanged reply's consequence is not stated.
   - fable@buyer_0_g12, q: the prompt says only what happens "if they differ"

7. The notes say that in the two plays of a seed "each other firm testing a challenger played the other of its two versions", but not which seats were testing, so a same-seed pair cannot be attributed to the firm alone.
   - fable@manager_2_g08, q: The notes say other firms switched versions too, but not which.

8. Apparent artefacts in the excerpts: "reagent" appears in an excerpt and a memory entry reads only "placeholder" (manager_1_g10, "day 31, round 3: placeholder"; "placeholder" also appears in five other cases' prompts). Since the notes call the excerpts the agent's own words, these are probably the agent's text, but "placeholder" may be a logging stand-in and is worth checking.
   - fable@manager_1_g10, q: They contain apparent artefacts such as "reagent" and "bid of 45 at 15", and one memory entry reads "placeholder".

9. A count mismatch reported as if the checker were inconsistent. In buyer_0_g18 the judge's first set was rejected as "3023 characters, over 3000"; the 2,983 was the judge's own figure from a shell call it could not run. Not a prompt error, but it shows the counting method (item 1) matters.
   - fable@buyer_0_g18, q: its second reply says the set was counted at 3,023, although its own tool had counted 2,983 characters

10. An inherited confusion in a shown rationale. In manager_1_g10, version 8's rationale (written before its test, for an earlier prompt) ends "Caveat: the instructions shown match version 7 text, though the test log says version 7 was not kept." The prompt shows it unflagged; s@m110 calls it a note of the prompt.
   - sonnet@manager_1_g10, q: The notes mention a mismatch between a version's rationale and its displayed text (the version 8 caveat).
   - opus@manager_1_g10, q: This removes confusion such as the caveat in version 8's rationale about which text was actually run.
