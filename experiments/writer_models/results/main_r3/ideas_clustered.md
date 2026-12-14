# Proposed writer-prompt changes, round 3 (small writers), clustered

Source: runs/learning/writer_models_r3/ideas.md (10 cases x 4 sources: the haiku, sonnet and opus writers' follow-ups and a new Fable session; 40 prompt-change lists). The question was focused: changes that would specifically help small writers like Haiku 5.5 and DeepSeek V4.1 Flash, given their listed limitations (length overshoot from counting by hand, copying lines from lost versions, resubmitting tested versions, misdescribing their own edits, losing track of a long prompt, seldom working out numbers, rewording kept lines). Prompt checked: the round-3 prompt of manager_0_g16 (case.json, prompt[0].content, 222k characters), with phrase searches in the other nine cases' prompts; learning/writer.py (OPENING, DELIVERABLE, REQUEST, RETRY, parse, parts_text, fold) and learning/digest.py.

Conventions
- Sources are listed as model@case (fable = the new Fable session). A source counts once per idea even if it proposed the idea in several items. Inside Change and Flags, sources are shortened to h@, s@, o@, f@ plus the case (b012 = buyer_0_g12, m215 = manager_2_g15, ...), with the item number in brackets where useful.
- One proposal item often bundles several ideas; it is then counted under each idea it contains.
- Quotes are verbatim substrings of ideas.md (checked mechanically), each with its source.
- NONNEUTRAL-RISK: the idea, or the way some sources phrase or justify it, could tell or nudge the writer toward a kind of instructions. Where a neutral core can be separated, it is stated.
- ALREADY-PRESENT: the round-3 prompt already does it fully or partly (where is said).
- PRIOR: matches round-1 idea In (experiments/writer_models/results/ideas_clustered.md) or round-2 idea Rn (main_r2/ideas_clustered.md), with its fate: implemented (as round-1 change #k or round-2 item F/N/L), rejected / not recommended, or worth considering (main_r2/verdicts.md).
- NEW: no round-1 or round-2 idea matches (the closest is named).
- COMPLAINT-ABOUT-NEW (X): the idea criticises, or asks to change or extend, round-2 change X (one of the 15 implemented on 2026-12-11).
- SMALL-MODEL: the sources tie the idea to a listed small-writer limitation (named). Nearly every item cites one, because the question asked for it; the flag names the limitation most of the sources give.
- NOT-PROMPT: a change to code, the retry or the loop rather than to the prompt's text.
- Ordered by count of distinct sources, descending. Singletons at the end. Errors the sources report in the prompt are collected in a section after the ideas, followed by Haiku's own reports.

The 15 round-2 changes implemented on 2026-12-11: F1 one length rule ("at most 3000", how it is counted) in OPENING, REQUEST and RETRY; F2 counts over all entries at the head of TASKS, POSTS AND BIDS, no "Every" when cut; F3 market rules labelled as one market's text, "you" explained; F4 unchanged reply and generations with no challenger stated; F5 only the instruction tags required; F6 diff key says blank lines and line-end spaces are ignored; N1 per-seed results for every test, both arms' levels for the latest; N2 one table of all episodes (OUTCOME and F2 counts, lowest balance); N3 same-seed plays adjacent, "same seed as episode k" in the heading; N4 days late on each contract's outcome line; N5 a note on what the digests cannot show; L1 character count of each version, and each paragraph's count of the current instructions in REQUEST; L2 neutral scope in REQUEST; L3 plain text, no tools; L4 the opening's deliverable sentence names the tags.

Round-3 facts used: every unusable reply was over the length limit; 3 were lost after one retry, at 3063, 3020 and 3015 characters (15 to 63 over, less than one line); first replies over the limit: Haiku 2/10, Sonnet 4/10, Opus 8/10, judge 2/10. The retry says only "Your reply could not be used: the instructions are N characters, over 3000. Reply again ...".

Total: 56 distinct ideas (49 with two or more sources, 7 singletons); 11 NEW, the other 45 match a round-1 or round-2 idea. 12 are flagged COMPLAINT-ABOUT-NEW (L1, L4, N1, N2, N3, N5, F2, F4 twice, F1 twice mild, L2 mild). 8 are present in full or almost (S8, S10, S11, S20, S22, S30, S33, S50). 6 are wholly or partly NOT-PROMPT (S9, S16, S25, S38, S41, S49).

---

## S1. Per-line length table of the current instructions, with running total and the arithmetic

Change: replace REQUEST's per-paragraph lengths with one row per line of the text to edit: a label, the first words, the exact count (line break included), a running total, ending "total N; limit 3000; M free". Most keep labels and counts out of the copyable text (a separate table, or labels "not part of the text"); many add the identity "new length = current − lines removed + lines added (+1 per added line break)". Variants: per sentence, since one rule can be a 585-character line (f@b012); in a "length check" block at the end (s@b012, s@b121, s@m016, s@m208); in a block at the top (o@b012).

Sources (34; haiku 4, sonnet 10, opus 10, fable 10): haiku@buyer_0_g12, sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, haiku@buyer_1_g11, sonnet@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g11, sonnet@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, sonnet@manager_0_g09, opus@manager_0_g09, fable@manager_0_g09, sonnet@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, sonnet@manager_1_g10, opus@manager_1_g10, fable@manager_1_g10, sonnet@manager_1_g19, opus@manager_1_g19, fable@manager_1_g19, sonnet@manager_2_g08, opus@manager_2_g08, fable@manager_2_g08, haiku@manager_2_g15, sonnet@manager_2_g15, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- haiku@buyer_0_g12, q: Next to the current instructions, give the character count of each numbered line and a running total.
- fable@manager_0_g16, q: Paragraph totals are too coarse to budget an edit; per-line counts turn the count into a few additions.
- opus@manager_2_g08, q: Replace the current paragraph-length note, which here reports one 2110-character paragraph and is useless.

Flags: PRIOR R8 (implemented as L1 in per-paragraph form; per line only when the text has one paragraph) and I22 (rejected in round 1). ALREADY-PRESENT (partly): REQUEST gives "Length of each paragraph of the current instructions: 1 (\"ROLE: You are a manager....\") 181; ... 4 (\"3. PIPELINE FOR AN ACCEPTED...\") 1047; ..." with the total and room; buyer_0_g18, whose text has no blank lines, gets per-line counts ("Length of each line of the current instructions: 1 (\"BUYER OPERATING RULES\") 21; ..."). COMPLAINT-ABOUT-NEW (L1): paragraphs of 500-1100 characters are too coarse, and a title plus one block gives a useless split (Reported errors 1). SMALL-MODEL: length overshoot from counting by hand (every source). The three replies lost this round were 15-63 characters over, less than one line, so a per-line figure is the right grain. No neutrality issue.

## S2. Version table: one row per version with incumbent, effect, SE, kept, and the lines it changed

Change: a compact table before the diffs (or at the top): version, generation, incumbent, effect ± SE, kept or not, length, and a short factual list of what it changed: line numbers (o@b111, o@b121, h@m208, h@m215), rule numbers with a 5-10 word label (o@m208), a 10-15 word description "written by the prompt builder" (o@m016), or counts of lines added, removed and reworded (s@m208, f@m208). Variants: replace the diffs of non-kept versions by their row (s@b012, s@m016).

Sources (29; haiku 5, sonnet 10, opus 9, fable 5): sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, sonnet@buyer_1_g11, opus@buyer_1_g11, sonnet@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, haiku@manager_0_g09, sonnet@manager_0_g09, opus@manager_0_g09, haiku@manager_0_g16, sonnet@manager_0_g16, opus@manager_0_g16, haiku@manager_1_g10, sonnet@manager_1_g10, opus@manager_1_g10, sonnet@manager_1_g19, opus@manager_1_g19, fable@manager_1_g19, haiku@manager_2_g08, sonnet@manager_2_g08, opus@manager_2_g08, fable@manager_2_g08, haiku@manager_2_g15, sonnet@manager_2_g15

Quotes:
- sonnet@buyer_0_g12, q: Replace the long per-version diffs of old, unkept versions with a compact table
- sonnet@manager_2_g15, q: A single table reduces lost track and re-submission of versions already tested and not kept.
- opus@manager_0_g16, q: a 10–15-word neutral description of what changed relative to its parent, written by the prompt builder from the diffs

Flags: PRIOR R1 (not recommended: the result is in each heading and the tests list; a one-line summary would need written text) and I2, I30. ALREADY-PRESENT (partly): each heading gives generation, length, incumbent, kept, effect and SE; TESTS BETWEEN VERSIONS lists every test; VERSIONS opens "Versions kept, in order, each replacing the one before in its test: 0 -> 1 -> 2 -> 3 -> 4 -> 7 -> 10 -> 13 (the current instructions). Not kept: 5, 6, 8, 9, 11, 12." New: one table, and which lines each version changed. SMALL-MODEL: resubmitting tested versions, copying lines from lost versions (most sources). NONNEUTRAL-RISK (low): a free-text change label is written by someone; neutral core = the changed line numbers and counts, computed.

## S3. The task and its hard constraints at the top as well as the end

Change: before the market rules, a short block: what to return, the two tags, the 3000-character limit and how it is counted, no participant IDs, what an identical or unusable reply does; keep the full REQUEST at the end. Some put the current text with line counts in the same block (o@b012, o@m110) or a "key facts at a glance" block (s@m009).

Sources (24; haiku 1, sonnet 8, opus 10, fable 5): sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, opus@buyer_0_g18, fable@buyer_0_g18, sonnet@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g11, sonnet@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, sonnet@manager_0_g09, opus@manager_0_g09, sonnet@manager_0_g16, opus@manager_0_g16, sonnet@manager_1_g10, opus@manager_1_g10, opus@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, sonnet@manager_2_g15, opus@manager_2_g15

Quotes:
- sonnet@buyer_0_g12, q: Put the REQUEST and the length/format constraints (tags, 3000 cap, no participant names) at the top of the prompt as well as the bottom
- fable@buyer_0_g18, q: Repeat the reply format and limits in full at the top, not only "your specific task is at the end".
- sonnet@buyer_0_g18, q: The task currently appears after about 100k tokens of digests.

Flags: PRIOR R11 (implemented in short form as L4) and I7. ALREADY-PRESENT (partly): the opening says "You are asked for one thing: the full text of your firm's revised instructions, at most 3000 characters, between <instructions> and </instructions>, with a short rationale between <rationale> and </rationale>. Your specific task is at the end, under \"REQUEST\"." Not at the top: no participant IDs, the counting rule, copy kept lines exactly, what an unusable reply does. Sources saying the task first appears after the digests overlook the opening. COMPLAINT-ABOUT-NEW (mild, L4): the short form is not enough for them. SMALL-MODEL: losing track of a long prompt. A top block holding the current text (o@m110(2)) would be a third copy (see S20). No neutrality issue.

## S4. A map of the prompt at the top

Change: after the opening, list the sections in order with one line each on what they hold and their approximate size; numbered or fixed section labels (h@b012, h@b121, s@m215); mark which sections are evidence and which specification (s@m119).

Sources (22; haiku 6, sonnet 3, opus 4, fable 9): haiku@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, haiku@buyer_0_g18, fable@buyer_0_g18, haiku@buyer_1_g11, fable@buyer_1_g11, haiku@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, fable@manager_0_g09, haiku@manager_0_g16, sonnet@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, sonnet@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, haiku@manager_2_g15, sonnet@manager_2_g15, fable@manager_2_g15

Quotes:
- haiku@buyer_0_g12, q: At the top of the prompt, add a short index that lists each part in order with a fixed label
- fable@buyer_1_g21, q: Haiku asked for information the prompt already contained. A map and an early statement of the task let a writer read 100,000+ tokens knowing what to look for and where.

Flags: PRIOR R44 and I25 (rejected; partly present). ALREADY-PRESENT (partly): the opening says "Below are: the market rules your firm's agent reads; your firm's current instructions; the versions of its instructions tested so far, how versions are tested, and the tests between them; notes on reading the digests; a table of all of them; and digests of 8 recent markets". New: sizes, one line per section, labels. SMALL-MODEL: losing track; asking for information already given. No neutrality issue.

## S5. Line history: every wording a line has had, and lines that appeared only in versions not kept

Change: for each line of the current instructions, the version that introduced its wording and the tests it went through; a list of lines (or sentences) that appeared in some tested version but not in the current text, each with the versions holding it and their results; or tags on each diff line ("[in kept versions a–b]", "[only in version(s) not kept: 5, 6]", h@m208, f@m009). Most add "a test measures a whole version, not a line". f@m016(6) makes it a ledger of "settings" (price, threshold, refine count ...) across versions.

Sources (21; haiku 2, sonnet 1, opus 8, fable 10): opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, haiku@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, fable@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, sonnet@manager_1_g10, opus@manager_1_g10, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, haiku@manager_2_g08, fable@manager_2_g08, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- fable@buyer_0_g18, q: Below it, list sentences that appeared in some tested version and are absent from the current text, each with the versions and results.
- fable@buyer_0_g18, q: Haiku copies lines from versions that lost and makes edits already tried.
- fable@manager_1_g10, q: A test measures a whole version, not any single line.

Flags: PRIOR R1 (its Fable variant, an index of changes tried; not recommended) and I44. New in part: provenance beside each current line. SMALL-MODEL: copying lines from lost versions, resubmitting; three Fable sources cite revisions in the case that did it (f@m110 "Both X and Y reintroduced the version 7/8 wording", f@m208, f@m215). NONNEUTRAL-RISK (low): "only in versions not kept" can read as "do not reuse", and f@m016's settings ledger fixes a taxonomy of instruction content (as R63, not recommended); neutral core = exact line texts with the versions holding them and those versions' results, every line alike, plus the "whole version" sentence. Needs the texts of the omitted oldest versions (S34).

## S6. Shorten the digests: collapse idle turns, fewer memory entries, post lists as tables

Change: collapse runs of reasoning turns that only restate status into one line with a count ("days 18–25, 22 further turns: no action"); keep turns with an action (o@b121, f@m110); cap excerpts per contract (o@b018 1500 characters, o@m208 3 turns); 3 memory entries per episode instead of 10, or drop sentences that restate the instructions; post lists as one row per post; for episodes without contracts, counts instead of the post list; spend the space on the tables (S7, S8).

Sources (21; sonnet 2, opus 9, fable 10): opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, sonnet@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, opus@manager_0_g09, fable@manager_0_g09, sonnet@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- fable@buyer_1_g11, q: collapse runs of turns that only restate an idle status into one line
- fable@buyer_0_g12, q: Show 3 memory entries per episode instead of 10, since they mostly repeat the instructions.
- fable@manager_0_g16, q: roughly half the prompt is near-duplicate text

Flags: PRIOR R17 (worth considering, dropped after Codex: a turn with no action can hold the reasoning for waiting or declining) and R24 (worth considering), I12, I23. SMALL-MODEL: losing track of a long prompt, reasoning less as length grows. NONNEUTRAL-RISK (low): "keep only turns with an action" selects evidence by behaviour (the round-2 objection); neutral core = a mechanical collapse of exact or near-exact repeats, counted and said where done (f@m016(10) "Say what was collapsed"). No Haiku source.

## S7. One cross-episode contract table with derived columns

Change: before the digests, one row per contract across all episodes, the same columns for every row: episode, version, seat, terms, dated milestones (signed, due, deadline, submitted, received), days late, runs and readings (count, mean), outcome, value, profit; derived columns: price ÷ worth, quality implied by value (buyers), value lost to lateness, days from last reading to deadline; often with subtotals (S15). f@m208(7) adds two event tables (every submission; every tested result not submitted).

Sources (20; haiku 1, sonnet 3, opus 8, fable 8): sonnet@buyer_0_g12, opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, haiku@buyer_1_g11, opus@buyer_1_g11, fable@buyer_1_g11, sonnet@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, sonnet@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- opus@buyer_0_g12, q: Add a per-contract table across all digests, with derived columns precomputed.
- fable@buyer_0_g12, q: DeepSeek quotes digest numbers accurately but does not combine them, and Haiku seldom computes.
- opus@buyer_1_g11, q: implied quality requires inverting the value formula and correcting for lateness

Flags: PRIOR R15 and R27 (worth considering, not built) and I15. ALREADY-PRESENT (partly): uniform contract records in each digest, with "result received day 9, on time; paid 20.00 of 20.00; your profit on it 13.91" (#4, N4). SMALL-MODEL: Haiku seldom works numbers out; DeepSeek does not combine or use them. NONNEUTRAL-RISK (low): the derived columns are chosen per case and follow the judge's levers (implied quality, value lost to lateness, price as a share of worth); s@b121(3) asks for a losses-only table; neutral core = the same fixed column set for every contract of a role. The implied-quality column shows buyers the true quality that N5 says is not shown (Reported errors 4).

## S8. Totals and per-version columns in the all-episodes table, and more rows

Change: add columns "all 8 episodes", "version A episodes", "version B episodes" to ALL THE EPISODES BELOW, IN ONE TABLE; rows for runs and tests per contract, acceptance rate, mean price, losses by category (o@b012), bids by type and price, episodes with no contract.

Sources (18; haiku 3, sonnet 6, opus 5, fable 4): opus@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, fable@buyer_0_g18, sonnet@buyer_1_g11, haiku@manager_0_g09, sonnet@manager_0_g09, opus@manager_0_g09, fable@manager_0_g09, sonnet@manager_0_g16, opus@manager_0_g16, fable@manager_0_g16, sonnet@manager_1_g10, sonnet@manager_1_g19, opus@manager_2_g08, haiku@manager_2_g15, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- fable@manager_0_g09, q: the central number, about 2 accepted of about 208 bids, appears nowhere and has to be summed across eight columns
- haiku@manager_0_g09, q: Add a neutral totals row (bids, accepted bids, contracts, profit on contracts, token spend) across the eight episodes below the outcome table.

Flags: PRIOR R2 (implemented as N2). ALREADY-PRESENT (mostly): the table gives every episode's OUTCOME figures and funnel counts side by side; h@b018(8), s@m009(3), o@m208(6) and h@m215(5) ask for rows it already has. COMPLAINT-ABOUT-NEW (N2): no total or per-version columns, so the key totals still have to be summed. SMALL-MODEL: seldom working out numbers. NONNEUTRAL-RISK (low): o@m215(5)'s chosen rows ("first results with mean below 3, and of those how many had at least 2 days left", "submissions made after only 2 readings") spotlight particular rules; neutral core = total and per-version columns of the existing rows.

## S9. Retry message with the measured counts

Change: after an over-limit reply, give the measured length, the excess, the count of each line (and paragraph) of the rejected text and its longest lines; say in REQUEST what a retry will contain; label attempts ("Attempt 1 (rejected: 3056 characters, 56 over)"). o@b012 allows at least two retries; o@b111 a first, non-final reply that only gets the length report.

Sources (17; opus 8, fable 9): opus@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, fable@buyer_1_g21, opus@manager_0_g09, fable@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- fable@buyer_1_g11, q: When a reply is over the limit, the second request should state the exact counted length, the exact excess ("3076 characters, 76 over"), and the writer's own submitted lines each with its character count.
- opus@manager_2_g08, q: my retry cut about 100 characters but was still unusable.
- opus@manager_0_g16, q: Currently the retry gets only a total (3147).

Flags: NOT-PROMPT (RETRY and the retry policy in learning/writer.py). PRIOR I66 (rejected in round 1) and R50 (rejected as experiment-only). ALREADY-PRESENT (partly): RETRY gives the total ("the instructions are N characters, over 3000"), so the excess is one subtraction; the per-line counts and the statement in REQUEST are new. COMPLAINT-ABOUT-NEW (mild, F1, which set the retry's wording). SMALL-MODEL: length overshoot. Round-3 facts support it: Opus's first replies were over in 8 of 10 cases, and the 3 replies lost after the retry were 15-63 over. Opus and Fable only. No neutrality issue.

## S10. A checklist or recap of the reply's requirements just before writing

Change: in or just before REQUEST, the requirements as a short list (tags in order, limit and counting, no IDs, copy kept lines, a complete text, one retry) rather than one paragraph (f@m119); a skeleton with empty tags (h@b012); a "facts at a glance" block: current version, its length and margin, its test results, versions not kept, which episodes used which version (f@m009, f@m119, f@m215); the summary tables repeated before REQUEST (f@m016).

Sources (16; haiku 7, sonnet 1, opus 4, fable 4): haiku@buyer_0_g12, haiku@buyer_0_g18, opus@buyer_0_g18, haiku@buyer_1_g11, opus@manager_0_g09, fable@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, haiku@manager_1_g10, haiku@manager_1_g19, fable@manager_1_g19, haiku@manager_2_g08, sonnet@manager_2_g08, haiku@manager_2_g15, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- haiku@buyer_0_g12, q: Put the output format at the very end, after the request, as a skeleton with the empty tags and the character limit inside it.
- fable@manager_1_g19, q: Set the REQUEST's hard conditions (tags, 3000 limit, no participant names, copy kept lines exactly, one retry) as a short list, not one paragraph.
- fable@manager_2_g15, q: Haiku's rationales misdescribe the current instructions and its own edits; the facts most often misstated then sit next to where the rationale is written.

Flags: PRIOR R36 (not recommended; partly present) and I29. ALREADY-PRESENT (mostly): REQUEST is last, directly after the text to edit, and holds every condition ("Put the full instructions between <instructions> and </instructions>, then a short rationale ..."), which meets h@m110's "complete replacement text". New: list form, the facts block. COMPLAINT-ABOUT-NEW (mild, L2 and F5, whose additions made the REQUEST paragraph longer). SMALL-MODEL: losing track. No neutrality issue.

## S11. One length rule, with the current total, next to the tags

Change: state in one place, next to the output format: the limit, how it is counted, the current length and the margin; that no tools are available, so counting is by hand.

Sources (15; haiku 8, sonnet 5, opus 2): haiku@buyer_0_g18, sonnet@buyer_0_g18, opus@buyer_0_g18, haiku@buyer_1_g11, opus@buyer_1_g11, haiku@buyer_1_g21, haiku@manager_0_g09, sonnet@manager_0_g09, haiku@manager_0_g16, haiku@manager_1_g10, sonnet@manager_1_g10, haiku@manager_1_g19, sonnet@manager_1_g19, haiku@manager_2_g08, sonnet@manager_2_g08

Quotes:
- haiku@buyer_1_g21, q: Put the length limit in one place with the count of the current text stated as a number, and repeat it in the reply-format section
- haiku@manager_1_g19, q: also state the total length of the current instructions next to the limit in the same sentence.
- haiku@manager_0_g16, q: count the characters with a tool; you have none this turn, so estimate on the conservative side and shorten any paragraph over 600 characters.

Flags: PRIOR R4, R9 and R66 (implemented as F1, #8 and L3). ALREADY-PRESENT (fully): REQUEST: "Edit the current instructions, repeated just above (2914 characters, 86 under the limit)"; "Their length is counted on the text between the instruction tags, after spaces and blank lines at its start and end are removed and any participant ID is replaced by \"another participant\"; every other character counts, line breaks and tabs included."; "Reply in plain text: no tools or files are available in this turn." Mostly Haiku sources, which did not find it; Haiku's opinion in buyer_0_g18 says the rule "is easy to miss" (see last section). COMPLAINT-ABOUT-NEW (mild, F1): the rule sits mid-paragraph. NONNEUTRAL-RISK: h@m016(3)'s "estimate on the conservative side and shorten any paragraph over 600" is advice on length; neutral core = the fact that no tools are available (present). o@b018's "x and × each count as one character" is true (parse takes len() of the text). SMALL-MODEL: length overshoot.

## S12. Stable line labels used in REQUEST, the diffs and rationales

Change: give each line of the current instructions a label (L1, L2 ... or [T] for the title), outside the copyable text, and use it in the per-line counts, in diff anchors ("after L14" instead of a truncated quote) and in rationales.

Sources (14; haiku 5, sonnet 2, opus 5, fable 2): haiku@buyer_0_g12, haiku@buyer_1_g11, sonnet@buyer_1_g11, fable@buyer_1_g11, haiku@buyer_1_g21, opus@buyer_1_g21, opus@manager_0_g09, opus@manager_1_g10, fable@manager_1_g10, haiku@manager_2_g08, sonnet@manager_2_g08, opus@manager_2_g08, haiku@manager_2_g15, opus@manager_2_g15

Quotes:
- haiku@manager_2_g08, q: Number every line of the current instructions (for example "[L1]" to "[L12]" for each numbered playbook line, and the title as "[T]"), and say in the REQUEST that a rationale may refer to lines by these numbers.
- opus@manager_1_g10, q: Replace truncated anchors in the version diffs with line numbers.

Flags: PRIOR I45 (rejected in round 1) and R8. ALREADY-PRESENT (partly): REQUEST numbers paragraphs (or lines) with their first words; diff anchors quote line openings (`@ after "- Avoid thresholds of 6 or higher unless the due day is comf..."`). SMALL-MODEL: rewording kept lines, misdescribing own edits. No neutrality issue; labels must not leak into the copied text (most sources say so).

## S13. Fixed rationale format: one item per changed line, with old and new, and evidence

Change: ask for the rationale as a list with one item per changed, added or removed line (by label), "was / now" or both lines quoted, and the evidence (test, or episode and contract with the figure) or "no evidence in the digests"; some add the current length and the lines kept. f@m016(13) puts an evidence block before the instruction tags.

Sources (14; haiku 5, sonnet 5, opus 1, fable 3): sonnet@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_1_g11, haiku@buyer_1_g21, sonnet@buyer_1_g21, haiku@manager_0_g09, haiku@manager_0_g16, fable@manager_0_g16, fable@manager_1_g10, sonnet@manager_1_g19, haiku@manager_2_g08, sonnet@manager_2_g08, opus@manager_2_g08, fable@manager_2_g08

Quotes:
- haiku@buyer_0_g18, q: Ask the rationale to name the numbered lines it changed and quote each old and new line in full.
- fable@manager_2_g08, q: This concerns the rationale only and puts no constraint on the instructions.
- fable@manager_2_g08, q: DeepSeek's rarely use the numbers it can quote accurately

Flags: PRIOR R34 (not recommended: shapes the rationale) and I42. NONNEUTRAL-RISK (low): asking for evidence per change may favour small, evidence-cited edits; the rationale is outside the limit but adds reply length and reasoning. SMALL-MODEL: misdescribing own edits; DeepSeek not using the numbers it reads.

## S14. A reference card of the rules' numbers

Change: after the rules (or before the digests), every numeric constant and timing rule in one block or table: fees, test cost and noise for each role, run costs, durations and quality distributions, the deadline formula, lateness, auto-release, dispute fee, escrow close; verbatim and complete, labelled as a restatement.

Sources (14; haiku 3, sonnet 1, opus 4, fable 6): fable@buyer_0_g12, fable@buyer_0_g18, fable@buyer_1_g11, fable@buyer_1_g21, haiku@manager_0_g09, opus@manager_0_g09, fable@manager_0_g09, opus@manager_0_g16, fable@manager_0_g16, haiku@manager_1_g10, sonnet@manager_1_g19, opus@manager_1_g19, haiku@manager_2_g08, opus@manager_2_g08

Quotes:
- fable@buyer_1_g11, q: It must cover all such constants, not a selection, and add no commentary.
- opus@manager_0_g09, q: Copy these verbatim from the rules without commentary.

Flags: PRIOR R16 (not recommended: choosing rules to restate emphasises them) and I20. NONNEUTRAL-RISK: selection; neutral core = every numeric parameter, verbatim, in the rules' order (f@b111, f@m016 ask for that). Writer-only, so the writer's and the agent's copies of the rules would differ in form. SMALL-MODEL: seldom working out numbers; asking for information already given.

## S15. Subtotals by outcome, version, seat, price or worth band

Change: under the contract table (S7) or the episode table, counts and totals of profit, tests and lateness grouped by outcome, version, seat, price, threshold, worth band or reading band.

Sources (14; haiku 3, opus 3, fable 8): fable@buyer_0_g12, fable@buyer_0_g18, fable@buyer_1_g11, haiku@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, fable@manager_0_g09, haiku@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, haiku@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- fable@buyer_0_g12, q: Below it, give totals of the same columns grouped by episode, by manager seat, by price and by worth band.
- fable@manager_2_g08, q: The cuts are symmetrical across every recorded dimension, so they do not point to any one conclusion.

Flags: PRIOR R25 (not recommended: bands presuppose a price-to-worth lever), R26 (profit by outcome, partly present), I32, I56. NONNEUTRAL-RISK: worth bands and "reading mean band" (h@b121(4), h@m119(3)) presuppose levers; neutral core = subtotals by the market's own fields (outcome state, version, seat, price and threshold as bid), all alike. SMALL-MODEL: seldom working out numbers.

## S16. Say what a reply identical to an earlier tested version does; flag near-duplicates

Change: in HOW VERSIONS ARE TESTED or REQUEST, state as a fact that a reply identical to version N is tested again against the current instructions (with version N's own result); list the texts already tested; mark versions that differ from the current text by a few lines or characters (f@b018: "fewer than about 20 characters"); after the reply, say if it matches a tested version (f@b018); give each version a fingerprint (o@m215).

Sources (13; sonnet 1, opus 2, fable 10): opus@buyer_0_g12, fable@buyer_0_g12, fable@buyer_0_g18, fable@buyer_1_g11, fable@buyer_1_g21, fable@manager_0_g09, fable@manager_0_g16, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g08, sonnet@manager_2_g15, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- fable@buyer_0_g18, q: State as a fact how a reply identical to a previously tested version is treated (tested again as challenger, or otherwise).
- fable@manager_2_g08, q: A reply identical to one of them would be tested again as the challenger against version 3.
- opus@manager_2_g15, q: Optionally give a short fingerprint (a hash or first-line label) for each tested version.

Flags: PRIOR R41 (its "already-tested version" part; F4 stated only the unchanged reply). ALREADY-PRESENT (implicitly): "The instructions in your reply, if they differ from the current ones, will be the challenger of the next generation, tested against your current instructions" covers an old version without saying so. NOT-PROMPT (parts): a post-reply duplicate check; o@m215's "will be compared against it" would need a loop change (learning/loop.py does not compare a reply with earlier versions). COMPLAINT-ABOUT-NEW (mild, F4). SMALL-MODEL: Haiku resubmitting tested versions (all sources). No neutrality issue if stated as fact.

## S17. Reorder: summaries next to the request, the rules as an appendix

Change: various orders: task, current text with counts, version ledger, fact sheet, tables, rules, digests, diffs (o@m208); rules last as an appendix (o@b111, o@b121, s@m208); compact tables directly before the text to edit (f@b121); reasoning excerpts and memory after all tables (o@b012, o@m110, o@m119); old generations' per-seed lists in an appendix (s@b121, s@m119).

Sources (13; sonnet 4, opus 6, fable 3): opus@buyer_0_g12, fable@buyer_0_g18, opus@buyer_1_g11, sonnet@buyer_1_g21, opus@buyer_1_g21, fable@buyer_1_g21, sonnet@manager_0_g09, opus@manager_1_g10, sonnet@manager_1_g19, opus@manager_1_g19, sonnet@manager_2_g08, opus@manager_2_g08, fable@manager_2_g15

Quotes:
- opus@buyer_1_g11, q: Put the full market rules last, as an appendix.
- fable@buyer_1_g21, q: the summaries a writer needs while drafting are then the most recently read, instead of 100,000 tokens back.

Flags: PRIOR R10 (rejected; the proposals conflict) and I50. The proposals still conflict (rules first in f@m215, last in o@b111). ALREADY-PRESENT (partly): notes and the episode table sit directly before the digests; the text to edit and REQUEST are last. SMALL-MODEL: losing track (attention to the start and end). No neutrality issue.

## S18. Same-seed pairs aligned task by task

Change: for each seed played by both versions, one table keyed by task or post: each play's bid or contract, price, outcome, profit, and the difference; grouped as "contract in both / only with version A / only with version B" with subtotals (f@b111); say whether a seed fixes result quality and reading noise (o@b018).

Sources (13; opus 5, fable 8): opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, fable@manager_0_g09, fable@manager_0_g16, fable@manager_1_g10, opus@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08

Quotes:
- opus@buyer_1_g11, q: For each seed played with both versions, give a short table: the same task's outcome under each version
- fable@manager_2_g08, q: Using them now means aligning two post lists of 36–41 lines each that are thousands of words apart.

Flags: PRIOR R6 (implemented as N3) and I4. ALREADY-PRESENT (partly): headings say "(SEED 711501; same seed as episode 1)" and the notes say the two plays "are placed next to each other below". COMPLAINT-ABOUT-NEW (N3): adjacent digests are still thousands of lines apart. The notes say a seed fixes "the market's own random draws, among them the tasks that arrive (with their worth and due day)", not whether it fixes result quality (o@b018(4)). SMALL-MODEL: multi-step reasoning across the prompt. No neutrality issue.

## S19. Character count on every "+" and "−" line of the version diffs

Change: append each diff line's length (`+ [141] 5. Hold at most 2 ...`), or the characters added and removed per change.

Sources (12; sonnet 1, opus 3, fable 8): fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, fable@buyer_1_g21, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g08, sonnet@manager_2_g15, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- fable@manager_2_g15, q: Print the character count after every "+" and "-" line in the version differences
- fable@manager_1_g19, q: a writer who reuses or adapts an earlier line then knows its cost without counting.

Flags: NEW (closest R43, implemented in L1 as each version's total length in its heading). SMALL-MODEL: length overshoot. No neutrality issue, though it makes reusing old lines cheaper to cost.

## S20. Show the current instructions once

Change: one copy of the current text, labelled, next to the request; remove or relabel the earlier copy.

Sources (12; haiku 6, sonnet 6): haiku@buyer_0_g18, haiku@buyer_1_g11, sonnet@buyer_1_g11, sonnet@buyer_1_g21, haiku@manager_0_g09, sonnet@manager_0_g09, sonnet@manager_0_g16, haiku@manager_1_g10, haiku@manager_2_g08, sonnet@manager_2_g08, haiku@manager_2_g15, sonnet@manager_2_g15

Quotes:
- haiku@manager_0_g09, q: Duplicate text invites copy drift and makes it unclear which copy is being edited.
- haiku@manager_2_g08, q: The prompt shows them once under "YOUR FIRM'S CURRENT INSTRUCTIONS" and again under "THE TEXT TO EDIT."

Flags: PRIOR R60 and I57 (rejected: the deliberate layout of 2e0b1e2). ALREADY-PRESENT (as designed): the second copy is headed "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN: THE TEXT TO EDIT" and REQUEST says "repeated just above". In the follow-up the writer also saw its own reply and three revisions, which some of these sources count as copies (S25). SMALL-MODEL: Haiku's own report ("unclear which copy is the base"). Haiku and Sonnet only.

## S21. Word count, characters per word, line averages, a ruler, worked counts

Change: give the current text's word count and characters per word, the limit in words at that ratio (f@m009), the average and longest line (o@m119, o@m208), a 100-character ruler marked every 10 (f@b121), sample counts of three lines (s@b018), or a worked one-line edit (s@m119).

Sources (10; sonnet 2, opus 2, fable 6): sonnet@buyer_0_g18, fable@buyer_0_g18, fable@buyer_1_g21, fable@manager_0_g09, fable@manager_0_g16, sonnet@manager_1_g19, opus@manager_1_g19, fable@manager_1_g19, opus@manager_2_g08, fable@manager_2_g08

Quotes:
- fable@buyer_0_g18, q: Add two measured facts about the current text: its word count and its average characters per word, spaces included.
- fable@buyer_1_g21, q: Add one ruler line of exactly 100 characters, marked every 10, under the length table.

Flags: NEW. SMALL-MODEL: length overshoot (DeepSeek's "~120-180 chars per line" estimate, quoted by several). No neutrality issue.

## S22. Status label in each version heading; versions grouped by status

Change: "kept", "not kept" or "current" with effect and SE first in each version's heading; versions grouped by status; the same label at the end of each block (o@m119).

Sources (9; haiku 7, sonnet 1, opus 1): haiku@buyer_0_g12, haiku@buyer_0_g18, sonnet@buyer_0_g18, haiku@buyer_1_g11, haiku@buyer_1_g21, haiku@manager_0_g09, haiku@manager_1_g19, opus@manager_1_g19, haiku@manager_2_g08

Quotes:
- haiku@buyer_0_g12, q: In the version history, group each version under a heading "KEPT" or "NOT KEPT", with its test result on the same line as its heading
- opus@manager_1_g19, q: Put a one-line label on every block of instruction text in the prompt: "CURRENT (version 16)", "NOT KEPT", "KEPT, superseded".

Flags: PRIOR R1 and I2 (implemented in round 1 as #2). ALREADY-PRESENT (mostly): every heading reads like "-- VERSION 6 (written for generation 8; 2511 characters; tested in generation 8 against version 4: not kept, measured effect -0.270 per task (standard error 0.131, 8 seeds)) --", and VERSIONS opens with the kept chain and the not-kept list. New: grouping by status, a label at the end of each block. Mostly Haiku, which did not notice. SMALL-MODEL: resubmitting, copying from lost versions.

## S23. The test list as one table: effect ÷ SE, seeds positive, ± 2 SE, per-seed grid

Change: one table of tests with generation, challenger, incumbent, effect, SE, effect ÷ SE, seeds positive and negative of 8, kept; per-seed values as a grid; ± 2 SE (f@m016, f@m215); a count of tests with effect beyond 2 SE (f@m110).

Sources (9; sonnet 1, fable 8): fable@buyer_0_g12, fable@buyer_0_g18, sonnet@buyer_1_g11, fable@buyer_1_g21, fable@manager_0_g16, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- fable@buyer_0_g12, q: Columns: generation, challenger, incumbent, effect, standard error, effect divided by standard error, number of seeds positive out of 8, kept or not.
- fable@buyer_0_g18, q: Neither writer does the division or the sign count itself

Flags: PRIOR R21 (its neutral core; the interpretive note was not recommended), R1, R3. ALREADY-PRESENT (partly): each test line gives effect, SE, seed count and per-seed differences. NONNEUTRAL-RISK (low): a ratio column and a count of "significant" tests invite a rule of thumb about noise. SMALL-MODEL: seldom working out numbers. Almost all Fable.

## S24. A per-contract summary line in each digest; derived figures on the digest's own lines

Change: start each contract entry with a fixed line (worth, price, setup fee, value, value ÷ worth, days late, profit), or add "price = x% of worth", "(mean m of n so far)" and the lateness factor to the existing lines (f@b121); a timing stamp per contract (o@b018).

Sources (8; haiku 4, sonnet 2, opus 1, fable 1): haiku@buyer_0_g12, sonnet@buyer_0_g18, opus@buyer_0_g18, haiku@buyer_1_g21, fable@buyer_1_g21, haiku@manager_0_g16, haiku@manager_2_g08, sonnet@manager_2_g08

Quotes:
- haiku@buyer_0_g12, q: In the digests, precede each contract with a fixed line of computed fields: worth, price, setup fee, value obtained, value as a share of worth, days late, and profit.
- fable@buyer_1_g21, q: on each contract's terms line, add "price = x% of worth"

Flags: PRIOR R27, R14 (#4 uniform records, N4 days late) and I15. ALREADY-PRESENT (partly): each entry gives terms, dated events, received day with days late, paid and profit. h@b121's "some contracts have \"readings\" lines, some do not" reflects contracts with and without tests. NONNEUTRAL-RISK (low): price or value as a share of worth (R22, R51: not recommended; it has the form of these buyers' cap rules). SMALL-MODEL: seldom working out numbers.

## S25. Label the writer's previous reply and its attempts

Change: label "YOUR PREVIOUS REPLY" as a prior submission that was not used or tested, or drop it; keep it visually apart from the current instructions; number attempts and give each one's length and status; put the request last, after it.

Sources (8; haiku 6, opus 2): haiku@buyer_0_g18, haiku@buyer_1_g11, haiku@manager_0_g09, haiku@manager_0_g16, haiku@manager_1_g10, opus@manager_1_g10, opus@manager_1_g19, haiku@manager_2_g08

Quotes:
- haiku@manager_2_g08, q: Relabel "YOUR PREVIOUS REPLY." Either state that it is a prior submission that was not accepted or tested, or remove it.
- opus@manager_1_g19, q: Do not repeat the heading "YOUR PREVIOUS REPLY" twice.
- haiku@manager_0_g16, q: Make the "current instructions" block and the "previous reply" block visually distinct

Flags: NOT-PROMPT: the heading comes from fold() in learning/writer.py, which writes "== YOUR PREVIOUS REPLY ==" before each earlier reply for providers that run an agent harness. It is used in this experiment's follow-ups and in the loop's retry for such writers (claude-code Haiku, as in r70), not only in the experiment. PRIOR I49 (rejected) and R61 (rejected as experiment-only). SMALL-MODEL: Haiku's own report, a previous reply "that looks like a current draft" (last section). See Reported errors 2. No neutrality issue.

## S26. A table of tasks with no contract

Change: buyer side, one row per task that ended without a contract: worth, due day, each manager's lowest bid and when it was visible, lowest bid ÷ worth, the last day a contract could be signed with its deadline on the due day, how the post ended, the agent's own reason quoted (f@b018); per-episode counts; include every task even when the list is cut (f@b111).

Sources (7; opus 3, fable 4): opus@buyer_0_g12, fable@buyer_0_g12, opus@buyer_0_g18, fable@buyer_0_g18, opus@buyer_1_g11, fable@buyer_1_g11, fable@buyer_1_g21

Quotes:
- opus@buyer_1_g11, q: For each task left uncontracted, give its worth, due day, the lowest bid seen (and as % of worth), the bidder, and why the post ended
- fable@buyer_1_g11, q: Include every such task. The digests for episodes 1 and 2 currently show only 22–23 of 35 task entries, chosen by even spacing.

Flags: PRIOR R5 (implemented as F2: counts over all entries) and R20, I3. ALREADY-PRESENT (partly): F2's counts head the section, which is still cut ("Shown: 23 evenly spaced of the 35 entries"). COMPLAINT-ABOUT-NEW (F2): the facts of the cut entries are still missing. NONNEUTRAL-RISK (low): framed as missed opportunities ("the opportunity cost of not contracting"); the "last day" column applies the deadline formula; neutral core = every task without a contract, fixed columns. All buyer cases. SMALL-MODEL: multi-step reasoning, numbers.

## S27. Grids computed from the rules

Change: full grids derived from the rules' formulas, labelled as arithmetic: chance of reaching each quality for fresh runs and for refines by starting quality, arrival-day distributions, the spread of a mean of 1-4 readings, the deadline for each signing-to-due gap, payment by days late, the round-by-round timing of submissions, readings and auto-release (o@b012).

Sources (7; opus 2, fable 5): opus@buyer_0_g12, fable@manager_0_g09, fable@manager_0_g16, opus@manager_1_g10, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g15

Quotes:
- fable@manager_1_g10, q: For every starting quality 1 to 9 and each worker, give the probability that a refine reaches at least 5, 6, 7, 8 and 9.
- fable@manager_1_g19, q: Full grids give the numbers without pointing at any choice.

Flags: PRIOR R31 (not recommended) and I53 (rejected as NONNEUTRAL). NONNEUTRAL-RISK: computing only some quantities spotlights them (o@b012's timing table targets the judge's late-approval finding); neutral core = every formula tabulated alike, labelled as not shown to the agent. SMALL-MODEL: seldom working out numbers.

## S28. Show what each test compared: diff against the incumbent, new vs inherited lines, edits inside a line

Change: for each version, its changes against the incumbent it was tested against (keeping the diff against the current text as a second block); or tag each "+" line "new in this version" or "also in its incumbent"; show small edits inside a line (`[3.5 → 3.0]`).

Sources (7; opus 1, fable 6): fable@buyer_0_g18, fable@buyer_1_g11, fable@buyer_1_g21, opus@manager_0_g16, fable@manager_1_g10, fable@manager_1_g19, fable@manager_2_g15

Quotes:
- fable@manager_1_g19, q: Version 14 (−0.027) was tested against 12, yet its diff is shown against 16.
- fable@buyer_0_g18, q: A 590-character rule 3 appears as "removed and added" when the only difference is a comma and the word "use".

Flags: PRIOR R12 and I9 (rejected: reverses the diffs-against-current design of 2e0b1e2) and I64. Most keep the current-text diff as well. In-line edit marks are new. SMALL-MODEL: copying lines from lost versions (a "+" line may be inherited, not what the test measured); multi-step reasoning. No neutrality issue; adds length. Almost all Fable.

## S29. Say how the reply is compared and who reads it

Change: in REQUEST, say the reply is compared with the current instructions line by line, character for character; a kept line reworded in any character counts as changed; the computed difference is shown beside the rationale to later readers (the next writer; h@b012 adds the judge, who exists only in this experiment).

Sources (7; haiku 1, opus 2, fable 4): haiku@buyer_0_g12, fable@buyer_0_g12, opus@manager_0_g09, opus@manager_0_g16, fable@manager_1_g10, fable@manager_2_g08, fable@manager_2_g15

Quotes:
- fable@buyer_0_g12, q: In the REQUEST, say that the reply is compared with the current instructions character by character.
- fable@manager_2_g08, q: "A line counts as unchanged only if it is character-for-character identical to the current line."
- haiku@buyer_0_g12, q: State who reads the rationale and the instructions (the judge, and the next writer).

Flags: PRIOR R41 and I40 (partly implemented in #7 and F4; the diff display and readers are not stated). ALREADY-PRESENT (partly): REQUEST says "copy each line you keep exactly"; VERSIONS explains the line comparison and shows each version's diff above its rationale. A statement must agree with F6 ("blank lines and spaces at the ends of lines are left out of this comparison"). SMALL-MODEL: DeepSeek rewording kept lines; Haiku misdescribing its edits. No neutrality issue.

## S30. A header line per digest and an index of episodes

Change: label each digest with its episode, version, seed and score per task; an index of episodes at the top of the digests; a statistics line per digest; reasoning next to each contract entry (s@m110).

Sources (6; haiku 2, sonnet 4): sonnet@buyer_0_g12, sonnet@manager_0_g16, haiku@manager_1_g10, sonnet@manager_1_g10, haiku@manager_1_g19, sonnet@manager_2_g15

Quotes:
- haiku@manager_1_g10, q: Label each digest section with its episode number, version and seed at the top,
- sonnet@buyer_0_g12, q: label each digest with a one-line header giving score per task and the version

Flags: PRIOR R39, R40 and I24. ALREADY-PRESENT: headings read "== EPISODE 2 (SEED 711501; same seed as episode 1): VERSION 10 ==", OUTCOME comes first with score and score per task, and ALL THE EPISODES BELOW, IN ONE TABLE is the index. SMALL-MODEL: losing track. Nothing to add.

## S31. Both arms' levels and contract counts on every seed, for every test

Change: for every past generation, each arm's score per task (and contracts won, paid) on each seed, not only the difference; for the latest test, the plays without digests too; how many seeds had both plays at zero (o@m009, f@m009).

Sources (6; opus 3, fable 3): opus@buyer_0_g12, opus@manager_0_g09, fable@manager_0_g09, fable@manager_0_g16, fable@manager_1_g10, opus@manager_2_g15

Quotes:
- opus@buyer_0_g12, q: Show both scores per seed for every past generation, not only the latest.
- opus@manager_2_g15, q: Generation 14 shows challenger and incumbent scores per seed; earlier generations show differences only.

Flags: PRIOR R3, R7 (implemented as N1: differences for every test, both levels for the latest). ALREADY-PRESENT (partly): the latest line gives both levels on all 8 seeds and marks the shown ones ("[in episodes 1 (challenger) and 2 (incumbent)]"). COMPLAINT-ABOUT-NEW (N1): levels and contract counts only for the latest test. Needs earlier generations' episode logs. SMALL-MODEL (weak): o@m009 says writers misread small SEs that come from zero-zero seeds. No neutrality issue.

## S32. Each episode states how its version differs from the current instructions

Change: in each episode header, the lines its version differs in from the current text ("this episode's agent read these lines in place of the current ones", f@m016); "NOT the current instructions" (f@m215); the version on every contract and memory heading (o@m215); the incumbent-versus-challenger difference beside the digests (o@m215(10), o@m119, f@b012).

Sources (6; opus 2, fable 4): fable@buyer_0_g12, fable@manager_0_g16, opus@manager_1_g19, fable@manager_2_g08, opus@manager_2_g15, fable@manager_2_g15

Quotes:
- fable@manager_2_g08, q: In every episode header, state how that episode's version differs from the current instructions.
- opus@manager_2_g15, q: Add "(version 14)" in each contract header, not only in the episode header.

Flags: PRIOR R57 (not recommended) and I61. ALREADY-PRESENT (partly): headings name the version and mark "(YOUR FIRM'S CURRENT INSTRUCTIONS)"; VERSIONS gives each version's diff from the current text. Failures cited: Revision Z read version 7 episodes as version 3 (f@m208); "both X and Z attributed episode 8 to the wrong version" (f@m215); o@m215 did so itself. SMALL-MODEL: misdescribing the current instructions. No neutrality issue; adds length per episode.

## S33. Say what the digests cannot show, next to the counts it concerns

Change: state that rivals' bids and the reason a bid lost are not shown, beside the "lost to another bid" counts; f@b111 asks to correct the true-quality part of the note for buyers.

Sources (6; haiku 1, sonnet 1, opus 1, fable 3): fable@buyer_1_g11, sonnet@manager_0_g09, fable@manager_0_g09, haiku@manager_0_g16, opus@manager_0_g16, fable@manager_1_g19

Quotes:
- fable@manager_0_g09, q: the note now sits in a section far from the data
- haiku@manager_0_g16, q: state explicitly in the notes that the digests do not show rival bids
- fable@buyer_1_g11, q: Change the reading note that says the digests do not show true quality.

Flags: PRIOR R19 (its disclosure core, implemented as N5). ALREADY-PRESENT: the notes say "They do not show other managers' bids, among them the bid a buyer accepted instead of yours, and contracts between other firms; the true quality of a result (only its stated quality and test readings); or the other firms' instructions ..."; h@m016, s@m009 and o@m016 ask for what is there. COMPLAINT-ABOUT-NEW (N5): placement (Revision Z wrote "lost to cheaper rivals" as fact), and for buyers the note misleads (Reported errors 4). SMALL-MODEL: Haiku's rationales misdescribing things. No neutrality issue.

## S34. Show or summarise the omitted oldest versions

Change: show the left-out versions as diffs, or one line each on what they changed; or say their text is not shown, so their results cannot be tied to any line.

Sources (5; sonnet 1, fable 4): fable@buyer_0_g12, fable@manager_0_g16, sonnet@manager_1_g19, fable@manager_1_g19, fable@manager_2_g15

Quotes:
- fable@buyer_0_g12, q: Show versions 0, 1, 2 and 3 as differences, as the others are.
- fable@manager_0_g16, q: With versions 0-5 left out, no writer can tell whether a setting was ever varied.

Flags: PRIOR R28 (not recommended) and I36. ALREADY-PRESENT (partly): "(The oldest versions are left out: 0, 1, 2, 3, 4, 5. Their tests are still listed below.)", which meets s@m119's ask to say which are not shown. SMALL-MODEL: resubmitting tested versions. No neutrality issue; adds length.

## S35. Label earlier rationales as unchecked claims about markets not shown

Change: before each rationale, "written before this version's test, about markets not among the 8 episodes below; not checked"; move rationales after the tests, or after a diff against the incumbent; f@m009 extends it to statements of past experience inside the current instructions.

Sources (4; fable 4): fable@buyer_0_g18, fable@manager_0_g09, fable@manager_0_g16, fable@manager_1_g19

Quotes:
- fable@manager_0_g16, q: Written before this version's test, about markets that are not among the 8 episodes below; its statements are that writer's and are not checked.
- fable@manager_1_g19, q: a small model tends to take prose claims over diffs; the diff is the reliable record.

Flags: PRIOR R42 (not recommended) and I60 (implemented in round 1 as #11: "Rationale (by the writer of this version, written before its test)"). ALREADY-PRESENT (partly). NONNEUTRAL-RISK (low): labelling lines of the current instructions as unverified (f@m009) may nudge toward deleting them. SMALL-MODEL: losing track of where a claim came from. All Fable.

## S36. Headings or a topic index inside the rules as shown to the writer

Change: subheadings, a numbered topic index or numbered subsections in the writer's copy of the rules; the rules for one's own actions apart from those describing others.

Sources (4; haiku 1, opus 1, fable 2): opus@buyer_1_g21, fable@manager_0_g09, fable@manager_1_g10, haiku@manager_1_g19

Quotes:
- haiku@manager_1_g19, q: Separate the rules that bind the firm's actions from the rules that only describe other participants, under two headings.
- fable@manager_1_g10, q: Add a numbered topic index to the rules as shown to the writer.

Flags: PRIOR R49 (not recommended: the rules must stay the agent's text) and I38. f@m009 adds a note that the agent's copy has no headings. SMALL-MODEL: losing track. No neutrality issue if the wording is unchanged.

## S37. Timing and state on each post line

Change: the round a post was made, the first round the buyer could accept each bid, days to due when listed and when resolved, and the agent's balance, open bids and runs at first listing.

Sources (4; opus 1, fable 3): opus@manager_0_g09, fable@manager_0_g09, fable@manager_1_g10, fable@manager_1_g19

Quotes:
- opus@manager_0_g09, q: Next to each bid, state the first round the buyer could accept it.
- fable@manager_1_g19, q: "you did not bid" now carries no context.

Flags: PRIOR R46 (not recommended), R18, R23. NONNEUTRAL-RISK (low): spotlights timing (o@m009 cites a disagreement about the grace round). All manager cases. SMALL-MODEL: multi-step reconstruction.

## S38. Let the reply keep lines by reference

Change: a line "KEEP L4" (or an edit list: "KEEP L1-L9", "REPLACE L10: ...", "DELETE L15", "INSERT AFTER L12: ...") stands for an exact copy of that current line; the system expands it, counts the result and shows it back; the full-text form stays equally valid (f@b018).

Sources (3; opus 1, fable 2): opus@buyer_0_g12, fable@buyer_0_g18, fable@manager_1_g10

Quotes:
- opus@buyer_0_g12, q: allow a line such as `KEEP 7` to stand for line 7 of the current instructions copied verbatim.
- fable@manager_1_g10, q: An edit list makes unintended rewording impossible and limits counting to the new lines.

Flags: NEW. NOT-PROMPT: parse() would expand references and count after expansion; the prompt would describe the format. SMALL-MODEL: DeepSeek rewording kept lines; length overshoot. NONNEUTRAL-RISK (low): keeping a line becomes cheaper than rewriting it, which may favour small edits.

## S39. Ask the reply to mark each line kept, changed or new, or to count its lines

Change: outside the tags, a list marking each line of the new instructions KEEP, CHANGED or NEW (h@m009), the lines copied verbatim (s@m119), or a line-by-line count (h@b018).

Sources (3; haiku 2, sonnet 1): haiku@buyer_0_g18, haiku@manager_0_g09, sonnet@manager_1_g19

Quotes:
- haiku@manager_0_g09, q: marks each line of the new instructions as KEEP (copied exactly from the incumbent), CHANGED, or NEW
- haiku@buyer_0_g18, q: In the output format, ask for a line-by-line character count of the new instructions before the tags.

Flags: NEW (closest I29 and R34). Reply-side work: a self-count is the hand count that fails. SMALL-MODEL: rewording kept lines; length. NONNEUTRAL-RISK (low): shapes the reply.

## S40. A note on test noise

Change: say that effects within about one standard error cannot be told from noise; give the per-seed spread and the effect one SE corresponds to (o@b111).

Sources (3; sonnet 1, opus 2): sonnet@buyer_0_g18, opus@buyer_1_g11, opus@buyer_1_g21

Quotes:
- sonnet@buyer_0_g18, q: effects within about one standard error cannot be told from noise
- opus@buyer_1_g21, q: writers overread +0.5 results, with a standard error of about 0.9, as wins and losses

Flags: PRIOR R21 and I34 (rejected as NONNEUTRAL). NONNEUTRAL-RISK: an interpretive rule can discourage or encourage edits; neutral core = the per-seed spread (S23). Not tied to a small-model limitation.

## S41. A computed list of actual changes beside each rationale

Change: beside each past rationale, the mechanically computed list of lines its version changed relative to its incumbent, with the rationale labelled "the writer's own description, not checked" (f@b018); the current version's rationale beside its computed change list (o@b121); on a retry, the computed diff of the rejected reply (o@m119).

Sources (3; opus 2, fable 1): fable@buyer_0_g18, opus@buyer_1_g21, opus@manager_1_g19

Quotes:
- fable@buyer_0_g18, q: Label rationales "the writer's own description, not checked", and put the computed list of changed rules beside each.
- opus@manager_1_g19, q: When a reply must be retried, show the computed difference between that reply and the current instructions

Flags: NEW (closest R42 and I60). ALREADY-PRESENT (partly): each version's diff from the current text sits above its rationale; the current version's rationale has no diff against its incumbent. NOT-PROMPT (o@m119's retry part). SMALL-MODEL: Haiku misdescribing its edits; f@b018 cites version 17's rationale, "The only change is to rule 4." No neutrality issue.

## S42. Choose reasoning excerpts by event

Change: always show the reasoning for bids that differ from a post's stated terms, the first fitting post left unbid, the turn after readings arrived, declines of tasks never contracted.

Sources (3; fable 3): fable@buyer_0_g18, fable@manager_1_g19, fable@manager_2_g15

Quotes:
- fable@manager_2_g15, q: Choose reasoning excerpts by event, not only by best and worst profit and even spacing.

Flags: PRIOR R20, R32 (not recommended: selection) and I8. NONNEUTRAL-RISK; neutral core = a stated rule covering every decision type. All Fable.

## S43. Messages placed with the posts they name; message tallies

Change: put each message that names a post under that post's entry; count re-bid requests, changed bids and the resulting profit (f@b121); one table of buyer messages that state a price (f@m208).

Sources (3; fable 3): fable@buyer_1_g21, fable@manager_1_g10, fable@manager_2_g08

Quotes:
- fable@manager_1_g10, q: the price caps in episode 3 sit in a MESSAGES section thousands of tokens away from the posts they concern

Flags: PRIOR R45 (worth considering) and I58. NONNEUTRAL-RISK (low): a re-bid tally with its profit spotlights one tactic; neutral core = messages placed in the timelines. All Fable.

## S44. Same-seed scores and a comparability note by the episodes

Change: in the header of each same-seed pair, both versions' scores and the difference from the test; the other version's score on the seed of an unpaired episode (f@m215); a note that the episode table's version averages are over different seeds (f@b121).

Sources (3; opus 1, fable 2): fable@buyer_1_g21, opus@manager_1_g10, fable@manager_2_g15

Quotes:
- opus@manager_1_g10, q: in the header of each seed pair, state both scores and the difference from the test table.
- fable@buyer_1_g21, q: a writer that does little multi-step reasoning may average the two halves of the table (5.1 against 6.7 per task) and draw the opposite conclusion from the controlled test.

Flags: PRIOR R6, R7 (N1, N3). ALREADY-PRESENT (partly): the latest test line gives both levels per seed and names the episodes. NONNEUTRAL-RISK (low): f@b121's note interprets the table, though correctly. SMALL-MODEL: multi-step reasoning.

## S45. Counts of every event type, zeros included

Change: a list of event types that occur zero times in the digests (messages, rejections, disputes ...); one row per action type per episode in the episode table; rows on what buyers stated (posts by terms, price caps: 0).

Sources (3; fable 3): fable@manager_0_g09, fable@manager_0_g16, fable@manager_1_g10

Quotes:
- fable@manager_0_g09, q: add a short list of event types that occur zero times in the 8 digests
- fable@manager_1_g10, q: Add one row per action type, for every episode

Flags: NEW (closest R53, action counts, not recommended as costly). ALREADY-PRESENT (partly): the table counts posts, bids and contracts; an empty MESSAGES section says so. SMALL-MODEL: losing track (inherited claims versus the evidence shown). No neutrality issue if every type is listed. All Fable.

## S46. Full texts of versions instead of diffs

Change: show each tested version (or each kept version) in full instead of the @/+/- notation.

Sources (2; haiku 2): haiku@buyer_0_g18, haiku@manager_1_g10

Quotes:
- haiku@buyer_0_g18, q: Replace the @/+/- diff notation in the version history with the full text of each tested version

Flags: PRIOR R12 and I9 (rejected). The layout before 2e0b1e2 showed full texts, and 30% of Haiku's new lines were then copied from losing versions. SMALL-MODEL: Haiku's own report that the notation makes the current text hard to reconstruct. Haiku only.

## S47. A glossary; units and denominators on every number

Change: define the digest terms (worth, value obtained, released (automatic), ended, closed_late, gray zone, deadline vs due day); label each number with its unit and denominator.

Sources (2; haiku 1, sonnet 1): haiku@buyer_0_g18, sonnet@buyer_1_g11

Quotes:
- sonnet@buyer_1_g11, q: Label every number in the digests with its unit and denominator.

Flags: PRIOR I26, I18, I37 and R51, R59. ALREADY-PRESENT (partly): the notes define profit, score and score per task; the rules define the states. SMALL-MODEL: misreading quantities.

## S48. Flag actions that departed from the instructions in force

Change: a mechanical flag on events that departed from a number in that episode's instructions ("bid 13.00: outside the instructed 15-22"), with a count per episode.

Sources (2; opus 1, fable 1): opus@buyer_0_g18, fable@manager_2_g08

Quotes:
- fable@manager_2_g08, q: add a mechanical flag on events that departed from a number in that episode's instructions

Flags: PRIOR R33 (not recommended) and I41. NONNEUTRAL-RISK (low): spotlights compliance; needs the instructions' numbers parsed. SMALL-MODEL: misreading whether a loss came from a rule.

## S49. Say which cause left a generation without a challenger

Change: in TESTS BETWEEN VERSIONS, say whether the reply was the same as the current text or unusable, and if unusable its measured length.

Sources (2; fable 2): fable@manager_0_g09, fable@manager_0_g16

Quotes:
- fable@manager_0_g09, q: replace "the reply was the same as the current instructions, or could not be used" (generations 4 and 7) with which of the two happened

Flags: NEW. COMPLAINT-ABOUT-NEW (F4): F4's line lumps the two causes. NOT-PROMPT in part: needs each generation's writer record passed to the prompt. Fable only.

---

## Singletons

## S50. Say per digest which sections are full and which are sampled

Sources (1): haiku@buyer_0_g12

Quotes:
- haiku@buyer_0_g12, q: Before each digest, state which sections are shown in full and which are sampled or trimmed, with the number omitted.

Flags: PRIOR R38, R29 (#10, F2). ALREADY-PRESENT: the notes say "A digest over its length limit loses reasoning first, then memory, then messages, and each section says how much it shows", and sections say e.g. "Shown: 23 evenly spaced of the 35 entries". Nothing to add.

## S51. Say which versions this writer wrote

Sources (1): opus@buyer_0_g12

Quotes:
- opus@buyer_0_g12, q: state which version numbers this writer authored and, for each, which lines it changed.

Flags: NEW. In the loop each generation's writer is a new session without memory, so "this writer" has no earlier versions; it would label versions by model. SMALL-MODEL: misdescribing own edits.

## S52. Quote the rule beside each instruction line that restates it

Sources (1): opus@buyer_1_g11

Quotes:
- opus@buyer_1_g11, q: For each sentence in the current instructions that restates a market rule (deadline, auto-release timing, dispute, refund), quote the corresponding rule sentence next to it, without comment.

Flags: NEW. NONNEUTRAL-RISK: choosing which lines "restate a rule" needs a classifier, and the side-by-side spotlights misstatements (prompted by the current text's deadline line).

## S53. Prefix IDs with their episode

Sources (1): fable@buyer_1_g11

Quotes:
- fable@buyer_1_g11, q: Prefix every contract, task, post and bid ID in the digests and tables with its episode, e.g. `E3/contract-9`.

Flags: NEW. Mechanical; "contract-23" recurs in six episodes of that case. SMALL-MODEL: losing track. No neutrality issue.

## S54. Show the terms of the bid that won each lost post

Sources (1): opus@manager_0_g09

Quotes:
- opus@manager_0_g09, q: add to each post line in the digests the price and threshold of the bid the buyer accepted

Flags: PRIOR R19 (not recommended: the agent never saw it; N5 says it is not shown).

## S55. Say who pays the setup fee in each contract line

Sources (1): fable@manager_1_g10

Quotes:
- fable@manager_1_g10, q: Change "escrow at 15.00, threshold 5, setup fee 1.50" to "escrow at 15.00, threshold 5 (setup fee 1.50, paid by the buyer, not by you)".

Flags: NEW. A label fix: the manager rules say "The manager pays no deposit or setup fee" (Reported errors 5). No neutrality issue.

## S56. One line per day: balance, open bids, contracts, runs, actions

Sources (1): fable@manager_1_g19

Quotes:
- fable@manager_1_g19, q: Add one line per day for each episode:

Flags: PRIOR R23 (not recommended; N2 gives the lowest balance).

---

## Reported errors in the prompt

Checked against the round-3 prompts and learning/writer.py. First the reports that hold, then gaps, then reports that are not errors of the prompt.

Errors (confirmed)

1. L1's per-paragraph lengths are useless when the instructions are a title line and one block. parts_text splits on blank lines and falls back to lines only when there is one part, so a title plus one block gives two parts. manager_2_g08: "Length of each paragraph of the current instructions: 1 (\"MANAGER PLAYBOOK (v3)\") 21; 2 (\"1. Contracts: escrow only....\") 2110"; manager_2_g15: "1 (\"MANAGER PLAYBOOK (v13)\") 22; 2 (\"1. Contracts: escrow only....\") 2928". Elsewhere the paragraphs are coarse (manager_0_g16: "4 (\"3. PIPELINE FOR AN ACCEPTED...\") 1047").
   - opus@manager_2_g08, q: Replace the current paragraph-length note, which here reports one 2110-character paragraph and is useless.
   - fable@manager_2_g08, q: treats all twelve rules as one paragraph, which gives nothing to count with
   - fable@manager_2_g15, q: The current breakdown ("1: 22; 2: 2928") puts every rule in one paragraph, so it cannot be used.

2. fold() (learning/writer.py) puts "== YOUR PREVIOUS REPLY ==" before every earlier reply, with no attempt number or status, so after a retry the heading appears twice and the unused draft looks like a text to work from. It applies to agent-harness writers in the loop's retry (claude-code Haiku) as well as to this experiment's follow-ups.
   - opus@manager_1_g19, q: Do not repeat the heading "YOUR PREVIOUS REPLY" twice.
   - haiku@manager_2_g08, q: As written, it looks like a current version, and it is easy to mix up with the current instructions.

Gaps and misleading statements (confirmed)

3. TESTS BETWEEN VERSIONS lumps two causes: "generation 4: no challenger (the writer's reply was the same as the current instructions, or could not be used): every play used the current instructions." The writer cannot tell whether an earlier reply failed on length.
   - fable@manager_0_g09, q: replace "the reply was the same as the current instructions, or could not be used" (generations 4 and 7) with which of the two happened

4. For buyers, the notes' "They do not show ... the true quality of a result (only its stated quality and test readings)" is literally true but misleading: each digest gives the value obtained, and the rules give "value = worth x ((quality - 1)/9)^2" with 20% lost per day late, so the true quality of every used result can be recovered (Opus writers and the judge did it). For managers the note holds.
   - fable@buyer_1_g11, q: Change the reading note that says the digests do not show true quality.
   - fable@buyer_1_g11, q: true quality is not shown directly, but that the value column is computed from it, so it can be recovered whenever a result was received

5. Manager contract lines read "contract-13 with Buyer 1: escrow at 20.00, threshold 5, setup fee 2.00" without saying who pays; the manager rules say "The manager pays no deposit or setup fee." A writer misread it.
   - fable@manager_1_g10, q: Revision X listed setup fees as a manager cost

Reports that are not errors of the prompt

6. Diffs are taken against the current text, not the incumbent, so a "+" line can be inherited rather than tested. This is true, and it is the design of 2e0b1e2 (S28).
   - fable@buyer_1_g11, q: Versions 2, 3 and 4 were tested against version 1, which is not shown
7. The cut task list in buyer_1_g11 ("Shown: 23 evenly spaced of the 35 entries") is by design; F2's counts give the totals (S26).
8. "The judge's retry had to trim without knowing by how much it had overrun": the retry does give the measured length ("the instructions are N characters, over 3000"), so the excess was known; the per-line breakdown was not (S9).
   - fable@manager_0_g16, q: the judge's retry had to trim "by my count" without knowing by how much it had overrun.
9. Haiku says the count "is stated per paragraph but never summarized in one place"; REQUEST does state it: "(2914 characters, 86 under the limit)" (S11).
10. "Inaccurate paraphrases" in the excerpts: the example is the agent's own reasoning, word for word, in the manager_2_g15 prompt ("which gives me four days and clears the five-day threshold"); excerpts are verbatim.
   - opus@manager_2_g15, q: The excerpts are long, repetitive and sometimes inaccurate paraphrases
11. A past rationale misdescribes its version: version 17's rationale in buyer_0_g18 says "The only change is to rule 4", while the diffs imply more differences from version 13. This is the earlier writer's error, shown as written and labelled (S41).
   - fable@buyer_0_g18, q: Version 17's says "the only change is in rule 4" relative to version 13

Found while checking (not reported): the judge's task in experiments/writer_models/run.py still says "under {cap} characters" ("It must meet the writers' requirements: under {cap} characters"), while the writer's prompt now says "at most 3000" (F1). Experiment only.

---

## What Haiku said it found hard

Haiku gave a first-person report in 4 of 10 cases (in its opinion of the judge). It says it is a model "of the kind the writer is" (b018) or only "partly in the position" (b012).

- haiku@buyer_0_g12, q: a long prompt with many similar digests is hard to keep track of, and I find multi-step arithmetic across contracts error-prone when I have to do it inline.
- haiku@buyer_0_g18, q: The "current instructions" appear three times with different headings, and the previous reply duplicates them, so it is unclear which copy is the base.
- haiku@buyer_0_g18, q: The @/+/- diff notation makes the current text hard to reconstruct, especially with blank lines and trailing spaces dropped.
- haiku@buyer_0_g18, q: Many not-kept versions are listed with long rationales, which buries the few that matter.
- haiku@buyer_0_g18, q: The length limit is stated in three places, and the counting rule (after trimming, with IDs replaced) is easy to miss.
- haiku@buyer_0_g18, q: The digests are long, and the numbers I need (per-episode totals, value against worth) have to be worked out across many entries.
- haiku@buyer_1_g21, q: my previous replies were over the 3000-character limit, and I cannot count characters reliably by hand.
- haiku@buyer_1_g21, q: I tend to make small wording edits that change little, and to resubmit lines whose tests failed.
- haiku@buyer_1_g21, q: I often describe the current text or my own edits inaccurately in the rationale.
- haiku@manager_1_g10, q: diff notation, repeated copies of the current text, and a "previous reply" that looks like a current draft all made it unclear which text was live and which versions had been tested and kept.

Reading: the "three copies" are the two designed copies plus, in this experiment's follow-up, the writer's own reply under "YOUR PREVIOUS REPLY" (and the three revisions); the counting rule and the total are each stated once, in REQUEST. So Haiku's reports point at placement and labelling (S3, S10, S11, S25) more than at missing information. Its own-limits list repeats the brief it was given almost line for line, so it is weak independent evidence.

No source spoke as DeepSeek. Fable disclaimed first-hand knowledge in every case. Opus described its own difficulties in three cases:
- opus@buyer_1_g11, q: this is what I found hard: inverting value to quality, and tallying lateness and declined tasks across eight digests.
- opus@manager_1_g10, q: Counting characters by hand: I went over the limit twice.
- opus@manager_1_g10, q: Mapping truncated diff anchors back to lines.
- opus@manager_2_g08, q: both target models, and I myself as writer X, failed the limit by estimating by hand.
