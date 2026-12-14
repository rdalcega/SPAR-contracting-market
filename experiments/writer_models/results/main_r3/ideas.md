# buyer_0_g12 (current version 11, other version 8)

## haiku writer: opinion of the judge

**Where I agree with the judge.** Its evidence reading is sound, and it ranks the three revisions sensibly.
- Testing spend is real money: about 1.5 credits per task, from a score of roughly 5 to 10 per task. The only rejection (contract-68 in episode 7) lost its dispute, so the extra readings bought no decisions.
- Approving a day late is a clear leak. Several contracts lost 2 to 13 credits that way, and it is cheap to fix.
- The 20% price cap on tasks worth 48 to 60 was declining some tasks that were probably profitable. The judge is right that the cap and the 5-credit margin are blunt tools.
- Revision X is the weakest. Its headline rule rests on one lossy case, and it removes the value-share line without a strong reason.

**Where I disagree.**
- The judge's 45%-of-worth estimate comes from realised value on contracts the firm chose to accept, so it is biased toward good managers and good outcomes. Manager 1 at price 20 was mixed in episode 7 (contract-45 lost 13, contract-52 lost 1.3), and the judge does not weigh that. A 45% figure applied to all managers could approve marginal work from unknown managers.
- The judge's "price-20 on worth under 70 was profitable" claim rests on five cases summing to about +30. That is too few to support dropping the price rule for a whole class of bids.
- Its rule 3 has no price cap at all. Given the arbiter losses and the unknown-manager failures (contract-21, 18 and 19 in episode 4, all undelivered), some cap is still useful.
- Its one-reading rule (rule 6) risks spending credits on escalations, and reading 4 with noise 2 is weak evidence. Keeping a second reading seems safer than the judge's version.
- The rule to accept one day late for worth 65+ is thinly supported. Given the lateness losses in the digests, I would not add it.

On balance I would take the judge's same-day approval fix and its test-saving idea, keep a price cap for unknown managers, and not adopt the 45% estimate without also weighing the managers who lost money.

**On the two-writer question.** I am a Claude model, so I am only partly in the position of the writers described. Two points I can speak to: a long prompt with many similar digests is hard to keep track of, and I find multi-step arithmetic across contracts error-prone when I have to do it inline.

## haiku writer: prompt changes

1. At the top of the prompt, add a short index that lists each part in order with a fixed label (for example, "Part A: market rules; Part B: current instructions; Part C: version history; Part D: digests of eight markets; Part E: task and output format"). Why: writers in these runs lost track of parts of the prompt and asked for information it already contained. Fixed labels also let a writer refer to a part exactly.

2. In the version history, group each version under a heading "KEPT" or "NOT KEPT", with its test result on the same line as its heading, before the changed lines. Why: writers copied lines from versions that had lost their tests. A status heading makes it visible which versions are not usable as sources.

3. Next to the current instructions, give the character count of each numbered line and a running total. Why: writers estimated lengths by hand and went over the limit. Per-line counts they can check directly make the budget visible.

4. In the digests, precede each contract with a fixed line of computed fields: worth, price, setup fee, value obtained, value as a share of worth, days late, and profit. Why: the writers did little multi-step arithmetic over the digests, and their rationales seldom used the figures. Stating the computed values directly removes that step without telling the writer what to conclude.

5. Before each digest, state which sections are shown in full and which are sampled or trimmed, with the number omitted. Why: the reasoning excerpts are partial, and a writer may take a trimmed view for the whole record.

6. Put the output format at the very end, after the request, as a skeleton with the empty tags and the character limit inside it. Why: format and length errors were common, and a skeleton is easy to copy.

7. State who reads the rationale and the instructions (the judge, and the next writer). Why: the rationale's purpose affects how a writer organises it, and the prompt does not currently say who reads it.

8. Give each rule in the current instructions a stable number and label it with the line it came from, so that a revised rule can say which earlier rule it replaces. Why: rationales described the current instructions or their own edits wrongly, and stable numbers make those references exact.

## sonnet writer: opinion of the judge

Agree: the judge's best observations are real. Test spend (~35 on 18 contracts, 79 on 39) bought almost no decisions: nearly every submission was approved, and the single rejection (episode 7, contract-68) lost its dispute. Late approval is also a genuine leak: episode 7 contracts 8, 39, 45, 76 and others show "approved day N+1, 1 day after the due day" with 20% value lost. Ranking Y above Z above X is reasonable: X's "price 20 needs worth 70" rests on one loss, and X deletes a line that was present in kept versions.

Disagree: the judge's own instruction set is too large a jump. It rewrites most rules at once, although the history shows rewrites repeatedly lost (versions 6, 7, 9, 10) and the only gains came from small edits. Replacing the price caps with a flat 45%-of-worth value estimate is an untested, derived figure, and "approve if first reading ≥4" weakens the safeguard against bad work from unproven managers (e.g., episode 4's managers who never delivered, and low-quality results like contract-24 in episode 7 were only detected with several readings). Dropping the 20%/25% caps may increase low-margin contracts that earned around zero or negative. The late-approval fix (rule 7) is the strongest idea and could be tested alone. Its "approve without testing if no reading can reach you" is sound. A safer challenger would be Y plus the same-day-approval rule only, so a single effect is measured against a standard error around 0.7–1.5.

## sonnet writer: prompt changes

1. Add a short "Length check" section at the end of the prompt, stating the character count of each current line and the running total, in a table, plus the count of characters of the replacement text for any line the writer is told it may keep unchanged. Why: both writers miscount characters by hand; giving precomputed per-line counts (as the prompt partly does) in an easy-to-sum table reduces overlong replies.

2. Put the REQUEST and the length/format constraints (tags, 3000 cap, no participant names) at the top of the prompt as well as the bottom, in a labelled "Task summary" block. Why: long prompts make smaller models lose track of the required output format and limits.

3. Replace the long per-version diffs of old, unkept versions with a compact table: version number, length, test result, effect ± SE, and a one-line list of what changed. Keep full text only for the current version. Why: the writers resubmit tested-and-rejected versions or copy lines from losing ones; a table makes "already tried and not kept" easy to see without reading 15,000 characters of diffs.

4. Add a "Per-contract summary table" after the outcome table, with one row per contract across episodes: version, manager label, price, worth, readings mean, approval day relative to due day, value, profit. Why: writers rarely compute numbers from digests; precomputed tabular figures (profit by price band, by approval timing, test cost per contract) can be read directly rather than derived across eight long digests.

5. Move the "Notes on reading the digests" and the all-episodes table directly before the digests, and label each digest with a one-line header giving score per task and the version, so the writer can compare versions without searching. Why: reduces long-range lookup load for smaller models.

6. At the end of the writer prompt, add a "Checklist of facts to restate in your rationale": current version number, which lines you changed, and the character count you computed. Why: Haiku's rationales sometimes misdescribe the current instructions or its own edit; a required factual header (informational, not about strategy) anchors it to the actual text.

## opus writer: opinion of the judge

**Overall.** I agree with the judge's ranking. I also think it found the two most valuable fixes in the whole exercise, and neither came from the three writers, including me. But its own instruction set bundles too many untested changes at once, and one of them rests on an inference that may not hold.

**Where I agree, with my own checks:**

- **Late approvals are a real, mechanical leak.** I checked the cases it named.
  - Episode 5, contract-28: submitted day 19 (the due day) in round 2, tested in round 3, approved day 20. Value was 9.48, against about 11.9 on time.
  - Episode 8, contract-22: submitted on the due day, approved the next day.
  - Episode 7, contracts 8, 39, 45 and 76 follow the same pattern.
  
  Readings ordered in round 3 only return the next day, so the current rule "test before deciding" forces the lateness. The judge's rule 7 fixes this cleanly, and none of X, Y or Z saw it. My own late-deadline exception in Y is weakened by the same lag, as the judge says: a "1 day late" deadline often becomes a result 2 days late.
- **Testing buys almost nothing.** I checked the back-calculation.
  - Episode 1, contract-2 earned 21.6 of 78, which implies true quality of about 5.7. It was stated at 6.0 and read at 8.3 and 6.6.
  - Episode 7, contract-59 implies about 5.9 against a 7-reading mean of 4.0.
  
  So two buyer readings (standard deviation about 1.4 on their mean) carry less information than the managers' stated quality, and only one rejection happened, which then lost. My single-reading rule was right in direction. The judge is also right that my "take more readings up to 5" clause invites the over-testing and weak rejections that versions 9 and 10 were penalised for.
- **X's headline rule runs against the data.** The price-20 contracts on worth under 70 netted positive overall, and X's rule rests on one loss. The value-share line has some weak evidence in its favour, so deleting it was also a poor choice.

**Where I disagree or have reservations:**

- **The 45% expected-value figure is shaky.** It is averaged over released contracts with the managers who happened to be accepted. That pool is a selected sample: mostly the manager whose tested quality was good and whose price was 15.
  - Removing all price caps and applying 45% to untested managers extrapolates beyond that sample.
  - Episode 5's managers (two escrows undelivered, results of 5.1 and 5.4) show the downside.
  - Undelivered escrows also cost setup fees and the lost task. The averages over released contracts leave that out.
- **Earlier acceptance loosenings lost their tests.** Versions 6 and 7 changed the acceptance rules and lost. A softer version would be safer, such as raising the untested estimate modestly while keeping a cap.
- **Relaxing the stance on stated quality is fragile.** Stated quality was honest because of the other firms' current versions. Those firms revise every generation, so "stated is usually close" could flip.
- **The bundle makes the test uninformative.** It changes acceptance, approval timing, testing, manager dropping and the contract cap all at once. With standard errors of 0.7 to 1.6 per task, one bad component can sink two good ones, and the test cannot say which one did it.
  - I would have shipped Y's testing change plus the judge's same-day approval rule only. Those two have clear, mechanical, low-risk gains, worth roughly 1 to 2 credits per task.
- **The judge's text has its own gaps.** Its rule 4 ("70% of expected value still passes") is harder for a small executing agent to apply correctly than a plain prohibition. Its rule 8's drop condition is also convoluted.

**On Z.** Doing nothing was defensible but wasteful. These leaks are visible and cheap to fix.

## opus writer: prompt changes

1. **Let writers reference kept lines instead of retyping them, and report lengths exactly.**
   - Change: allow a line such as `KEEP 7` to stand for line 7 of the current instructions copied verbatim. Expand it before counting and testing, and show the expanded text and its exact length back to the writer.
   - Change: when a reply is over the limit, say by how many characters, list the longest lines with their lengths, and allow at least two retries.
   - Why: both target models miscount by hand and reword lines they meant to keep. This removes both failure modes without touching content.

2. **Add a per-contract table across all digests, with derived columns precomputed.**
   - Columns: episode, version, manager label, worth, price, stated quality, the buyer's readings and their mean, true quality implied by the value obtained (inverting the value formula, with lateness removed), days late, value lost to lateness, and profit.
   - Why: smaller writers rarely compute from the digests. The most decision-relevant facts here (how readings relate to true quality, how much lateness cost) required multi-step arithmetic that only the judge did.

3. **Add a per-episode loss breakdown table.**
   - Rows: test spend, setup fees on escrows that closed or were ended undelivered, value lost to lateness, arbiter fees, and losses on released contracts.
   - Why: it gives the magnitudes directly, so writers can weigh issues without summing across thirty contracts.

4. **For tasks without a contract, add one line each.**
   - Contents: worth, due day, the cheapest bid and its manager, the last day a bid could be accepted with its deadline on or before the due day, and whether that day was reached before withdrawal.
   - Why: missed opportunities are otherwise invisible except through long reasoning excerpts.

5. **Add a derived timing table to the rules summary.**
   - Contents: in which round a submission first becomes visible to the buyer, when a test reading ordered in each round returns, and when auto-release happens, all relative to the submission round.
   - Why: these interactions decide outcomes, such as approvals landing a day late. Writers who do little multi-step reasoning won't derive them from the rule text.

6. **Label every line in the version-difference blocks with its version's test result.**
   - Change: prefix each line with, for example, "[v9, not kept, −2.43]".
   - Change: add a short table with one row per tested version, listing which rule numbers it changed and its measured effect and standard error.
   - Change: state plainly that a reply identical to an already-tested version will be detected, and say which version it matches.
   - Why: Haiku copied lines from versions that lost and resubmitted tested versions. Inline labels make provenance visible at the point of copying.

7. **Put a short orientation block at the top of the prompt.**
   - Contents: what is requested, the length limit, the current instruction text with line numbers and lengths, and a table of contents of the sections below.
   - Change: keep the request at the end as well.
   - Why: writers lose track of parts of a 100k-token prompt and ask for information already given. Seeing the target and the layout early helps them navigate.

8. **Shorten the reasoning excerpts and give their space to the tables.**
   - Change: cap reasoning to about 2 turns per best or worst contract, and move the per-episode memory dumps to the end.
   - Why: the lookup tables are what small writers actually use. Prose excerpts dilute attention, and DeepSeek already reads numbers accurately when they are in tables.

9. **Show same-seed pairs side by side.**
   - Change: for episodes played on the same seed, add a table aligning each task's outcome under both versions.
   - Why: it isolates the effect of the instruction difference, which otherwise needs careful cross-reading of two long digests.

10. **Show both scores per seed for every past generation, not only the latest.**
    - Change: give the challenger's and the incumbent's score per task for each seed.
    - Why: absolute levels and variance by seed help writers judge whether an effect is noise, without inferring it from differences alone.

11. **Add a "your previous replies" note when this writer has written earlier versions.**
    - Change: state which version numbers this writer authored and, for each, which lines it changed.
    - Why: it helps writers whose rationales misdescribe their own edits keep an accurate account of what they changed.

## new Fable session: prompt changes

I am not one of the two writer models, so I cannot report what they found hard; the changes below are aimed at the weaknesses listed for them. All citations are to the writer prompt as shown.

1. **Give lengths per sentence, with the arithmetic spelled out.**
   - In the "TEXT TO EDIT" section, replace the per-line length list with a table of one row per sentence of the current instructions: a label (e.g. 3.1, 3.2 …), the sentence's first words, its length in characters and in words (counting the space before it), and the running total.
   - Under the table, state the total in characters and words, and the identity "new length = 2953 − lengths of sentences removed + lengths of text added; 47 characters are free now".
   - In every version diff, append the length to each "- " and "+ " line.
   - Why: both writers go over the limit by estimating from line counts. Rule 3 is one 585-character line, so line lengths do not help with sentence-level edits. Labelled sentence lengths turn the count into a few additions and subtractions of printed numbers.

2. **Add a sentence-history table for the current text and for text tried before.**
   - For every sentence in the current instructions and every sentence that appeared in any tested version but is not in the current text, list:
     - which versions contained it;
     - each of those versions' test result (kept or not kept, effect, standard error).
   - Add one note that a test measures a whole version, not a sentence.
   - Why: Haiku copies lines from versions that lost. The information is now spread over seven diffs, each expressed relative to the current text, and is easy to misread. The judge said the value-share sentence was present in kept versions 5 and 11 and absent in rejected version 6. In fact it is also in the not-kept versions 7, 9 and 10 and absent from the kept versions 4 and 8.
   - Another example: "Prefer the cheapest acceptable bid from proven managers (tested mean 7.5 or more, on time)" was in versions 7, 9 and 10, all not kept. A lookup table removes this multi-step reconstruction.

3. **Show versions 0–3 and say what happens to a repeated version.**
   - Show versions 0, 1, 2 and 3 as differences, as the others are.
   - State as a fact what happens when a reply is identical to an earlier tested version (whether it is tested again, and against what).
   - Why: Haiku resubmits versions already tested and not kept. With versions 2 and 3 hidden, a writer cannot tell whether its text reproduces one of them.

4. **Merge the test results into one table placed next to the version list.**
   - Columns: generation, challenger, incumbent, effect, standard error, effect divided by standard error, number of seeds positive out of 8, kept or not.
   - Keep the per-seed figures as a second table.
   - Why: the writers seldom do the arithmetic themselves. The ratio and the seed count are needed to read results such as +0.364 with standard error 0.760 for version 11.

5. **Add a rules fact sheet after the market rules.**
   - Restate, with nothing new, the constants the rules give in prose:
     - test cost, buyer reading noise, manager and arbiter reading noise;
     - setup fee, dispute and arbiter fee;
     - the lateness scale, the auto-release delay, the deadline formula, the escrow close day;
     - the quality-to-value table, extended to half-point steps.
   - Why: Haiku loses track of parts of a long prompt and asked for information already given. The rules run to thousands of words, and these numbers are scattered through them.

6. **Add a uniform contract ledger across all eight episodes, before the digests.**
   - One row per contract, with the same columns for every row and nothing highlighted:
     - episode, version, manager seat;
     - worth, price, price as % of worth;
     - sign day, due day, submission day, release day, days late;
     - stated quality, number and mean of own readings;
     - value, value as % of worth, the quality implied by value (inverting the value formula);
     - value lost to lateness, profit.
   - Below it, give totals of the same columns grouped by episode, by manager seat, by price and by worth band.
   - Why: DeepSeek quotes digest numbers accurately but does not combine them, and Haiku seldom computes. Every figure is already derivable from the digests. For example, episode 1 contract-2 has value 21.60 on worth 78, which implies quality about 5.7, against stated 6.0 and readings 8.3 and 6.6. Deriving such figures takes many steps across 135 contracts.
   - The ledger also puts totals in view that are otherwise buried, such as 243 test credits and 21 ended contracts over 176 tasks.

7. **Add a matching table for the 41 tasks that never got a contract.**
   - Columns: episode, worth, arrival day, due day, each manager's lowest bid and the day it became visible, the last day a contract could be signed with its deadline on the due day, and the day the post was withdrawn.
   - Why: these facts sit inside long bid lists, and reconstructing them needs the deadline formula applied task by task.

8. **Add side-by-side tables for the same-seed pairs, and restate what differs between the two versions played.**
   - For seeds 711100 and 711103, give one row per task: worth, due day, then manager, price, outcome and profit under version 11 and under version 8.
   - Directly above, list the exact sentences that differ between versions 8 and 11.
   - Add the note that the other firms' versions also differed between the two plays.
   - Why: these are the only controlled comparisons. Using them now means aligning two digests many pages apart. Examples: task-15 was withdrawn in episode 1 and made +27.20 in episode 2; task-19 made +35.42 in episode 1 and was withdrawn in episode 2.

9. **Shorten the digests.**
   - In the reasoning sections, drop turns that only restate status. Episode 6 contract-11 shows 22 turns that mostly say the task is past due.
   - Show 3 memory entries per episode instead of 10, since they mostly repeat the instructions.
   - Turn each "TASKS, POSTS AND BIDS" list into a table with one row per task.
   - Why: both writers reason less well over long prompts. This removes tens of thousands of tokens that carry little information and makes the remaining excerpts easier to find.

10. **State how the reply is compared and displayed.**
    - In the REQUEST, say that the reply is compared with the current instructions character by character.
    - Say that a line differing in any character is reported as removed and added.
    - Say that this mechanical difference is shown next to the rationale to whoever reads the reply.
    - Why: DeepSeek rewords lines it means to keep, and Haiku's rationales misdescribe its own edits. Knowing the difference is computed and displayed gives the writer what it needs to check both.

11. **Put a short map of the prompt at the top.**
    - List the sections in order, with one line each on what they contain and their approximate size.
    - Repeat the hard output constraints there: the two tags, the 3000-character limit, no participant IDs.
    - Why: it helps a writer that loses track of a long prompt find what it needs without asking for information that is already present.

# buyer_0_g18 (current version 17, other version 13)

## haiku writer: opinion of the judge

**Where I agree with the judge.** The strongest point is that the evidence points to declined profitable bids, not bad contracts. Tasks went uncontracted in 6 and 10 of 13 tasks in episodes 1 and 2, 10 of 26 in episode 7, and 7 of 27 in episode 8. Same-seed episodes 1 and 2 show the cost clearly. The judge is also right that Revision Z is a guaranteed zero, and that approving on the due day instead of testing first would have saved the 20% late loss seen in contract-10 (episodes 4, 5 and 7) and contract-5 (episode 1). Its final instruction set is internally consistent: 0.42 × worth ≥ 1.1 × price + 3 gives worth thresholds of about 47, 49, 52, 55 and 60 for prices 15 to 20, which match the rule-4 list.

**Where I disagree.**
- The judge overstates the case that declining is the largest loss. Contracts on tasks worth 42 to 59 averaged only about +2 each, even with two tests apiece. Accepting more of them adds variance, and the gain per contract is small. Whether it helps is an empirical question the one-generation test can answer, not something the digests settle.
- The 0.42 share comes from contracts the current rules selected. Applying it to cheaper, lower-worth tasks is optimistic, and it is not a fair estimate of what the marginal bids would yield.
- The judge treats same-seed label reuse (the same R- labels under different managers) as proof that per-manager means are noise. That is a stretch. The labels may reflect shared simulation draws rather than quality, and the claim is not checked in the digests.
- Revision X's share tiers and its formula conflict with its own guide, as the judge notes, and the judge's final set removes the tiers, which is sensible.
- The final set is a large rewrite, and past large rewrites (versions 3, 6, 7, 9, 14, 16) mostly lost. Its acceptance rule, approval-without-testing and the 2-contract allowance for unproven managers each change several behaviours at once, so a single test cannot tell which helped. I would prefer a smaller challenger that changes one or two of these, with the rest kept.
- The judge's comparison of the current rules' outcomes to "the largest loss" is not backed by a counterfactual. The digests show what was declined, not what would have happened.

**What is hard for me in this prompt.** I am a model of the kind the writer is, and I found the following difficult. The "current instructions" appear three times with different headings, and the previous reply duplicates them, so it is unclear which copy is the base. The @/+/- diff notation makes the current text hard to reconstruct, especially with blank lines and trailing spaces dropped. Many not-kept versions are listed with long rationales, which buries the few that matter. The length limit is stated in three places, and the counting rule (after trimming, with IDs replaced) is easy to miss. The digests are long, and the numbers I need (per-episode totals, value against worth) have to be worked out across many entries.

## haiku writer: prompt changes

1. Put all output requirements in one block at the top: the two tagged sections, the 3000-character limit, the counting rule, and the ban on participant names. Repeat that block directly before the REQUEST. Why: the limit and format are stated in three places now, and a writer that loses track of the prompt can miss them.

2. Add a numbered section index at the top of the prompt, with each section's title and where the REQUEST falls. Why: it helps a writer locate material in a long prompt.

3. Show the current instructions once, in full, in one place labelled as the text to edit, and remove the separate "previous reply" copy or label it "identical to the current instructions; not tested as a challenger." Why: duplicate copies with different headings make it unclear which is the base, which likely caused the wrong descriptions in the rationales.

4. Give the current instructions with a running character total after each line and the remaining budget. Why: this lets a writer track length without counting by hand. The writer can then see how much room each line has.

5. Replace the @/+/- diff notation in the version history with the full text of each tested version, or with the full text of the tested challengers only. Why: reconstructing text from a diff is error-prone, and the notation is easy to misread.

6. Give a status line for every version at the top of its section: version number, generation, current / kept / not kept, measured effect with its standard error, and the number of seeds. Group not-kept versions under their own heading below the kept ones. Why: a status table is quicker to read than the scattered prose and makes the test history easy to scan.

7. Add a short glossary of the digest terms: worth, value obtained, profit on contract, score per task, money outside contracts, and on-time value. Give the exact definition of each as the rules state it. Why: "worth" and "value" are used in different senses across the digests, and a writer may misread them.

8. Add an aggregate table over the eight episodes, with a row per episode: tasks arrived, contracts signed, tasks uncontracted, escrows ended unreleased, tests bought, escrow fees paid, value obtained, and the sum of worth for released contracts. Why: it saves the writer from adding up these figures across long entries, and it reflects the numbers the digests already report.

9. In the output format, ask for a line-by-line character count of the new instructions before the tags. Why: it turns the length check into an explicit step the writer can act on.

10. Ask the rationale to name the numbered lines it changed and quote each old and new line in full. Why: rationales that describe changes loosely are harder to check, and quoting the lines makes the match to the instructions verifiable.

## sonnet writer: opinion of the judge

**Where I agree with the judge.**
- The ranking X, Y, Z is reasonable. Z is a guaranteed zero and Y is a near-no-op: it repeats a sentence that versions 13 and 16 already tried, and the agent in episode 6 broke the rule while quoting it. I wrote Y, and I now think it was too timid.
- The main evidence is strong. Episodes 1 and 2 on the same seed had 7 and 3 contracts and scored +38.7 and -3.6. Episodes 7 and 8 left 10 and 7 tasks uncontracted. The price caps and the "below 6.5 decline" clause plausibly drive this.
- The judge is right that per-manager tested means from 2 noisy readings (SD 2) are weak evidence. The same result labels and readings appear under different managers across same-seed pairs.
- The judge is right that testing costs about 1.5 per task and almost never changes a decision.

**Where I disagree or doubt.**
- The judge's claim that "quality follows the task, not the manager" is overstated. Same-seed overlap of a few labels is suggestive, not proof, and some managers (for example Manager 1 in episode 6) did look consistently better. Its 42% share is an average over mixed managers, and treating all managers as identical is a leap.
- The judge's own instruction set is a big rewrite. Past big rewrites (versions 7 and 9) lost, and the loop's step-by-step incremental record is what kept it safe. It changes the acceptance rule, the manager caps, the testing rule, the due-day approval rule and the dropping rule all at once. If it loses, nothing says which change was responsible.
- The "approve on the due day without testing" rule is sensible for lateness, but the data are thin. The auto-release also pays on time if the agent simply does nothing, so the real cost of testing is one turn of delay only when the submission lands on the due day.
- Testing only once, and approving at a reading above 3.5, will approve more junk. Readings near 5 are common for true quality 5, and the approval bar was 5.5 before. The change moves the effective bar to about 3.5 true-reading-equivalent. At price 15 with value share about 20% at q5, that is a loss each time.
- The 0.42 share is derived from the value of released results. That includes the effect of the old rules, which filtered for tasks and managers. Loosening the rules may lower the average share.

Overall I would put X's direction (loosen the caps) ahead of the judge's version on risk, since the judge's text bundles more untested changes. The judge's text is internally consistent, which is a real improvement on X.

## sonnet writer: prompt changes

1. **Put a fixed summary table of the length budget at the top of the request.** Include the current instruction length, the limit, the remaining characters, and a per-line character count for each line, in a format that repeats after the writer's draft. The prompt already lists per-line lengths for the current text. Add a line that says "characters left: 40". Why: both writers miscount by hand, and a headline number is easier to use than a list embedded in prose.

2. **Add a short pre-computed table of aggregate figures across all digests.** For example: tasks, contracts, share of tasks with no contract, mean value per task as a percent of worth, number of escrows never delivered, total tests spent, and the number of approvals and rejections per episode. Present it in the existing table at the top. Why: Haiku seldom works numbers out, and DeepSeek quotes digests accurately but seldom uses them in its rationale. Ready figures lower the effort of multi-step arithmetic over a 130k-token prompt.

3. **Move the "REQUEST" and the output format to just after the instructions section, and repeat a one-paragraph reminder at the end.** The task currently appears after about 100k tokens of digests. Put a short statement of the task, the limit and the required tags before the tests and digests, and keep the full request at the end. Why: smaller models lose track of the task in long prompts, and Haiku asked for information that was already given.

4. **Give each version a one-line status header: version, kept or not kept, measured effect and standard error, and generation tested.** Put all headers in one list before the version diffs, and mark the current instructions explicitly. Why: Haiku resubmits versions that were already tested and not kept, and copies lines from lost versions. A single list makes the history easy to find without reading the diffs.

5. **Label every digest with the same fixed headings and present, for each contract, a one-line summary first (price, manager, readings mean, outcome, profit).** Keep the reasoning excerpts after the summary line. Why: the best/worst contract reasoning sections are long and hard to use, and a summary line per contract lets a smaller model scan outcomes without reading the narrative.

6. **State explicitly, in a separate labelled section, which facts about the test are known: number of seeds, standard errors, and that effects within about one standard error cannot be told from noise.** Present it as plain information about the test design, with no advice. Why: the writers' rationales often treat a small measured effect as evidence, and a clear, compact statement of the test's resolution makes their reading of the history more accurate.

7. **Add a "how to count length" helper as information only: say that the length is counted on the text between the tags after trimming, and give a sample of the counts for three of the existing lines next to their text.** Why: DeepSeek's estimate of "120-180 chars per line" was far off, and worked examples of true line lengths calibrate its estimates without telling it what to write.

## opus writer: opinion of the judge

**Where I agree with the judge**

- **My acceptance rule contradicted itself.** With V = 0.40 × worth, the test "V − 1.1 × price − 2 ≥ 3" needs worth of about 54 at price 15, 62 at 18 and 68 at 20. My "rough guide" said 47, 55 and 60. A small agent given both will pick one at random, or argue between them on every turn. That was a real error.
- **The same-seed comparison was the strongest finding, and I missed it.**
  - R-b39 shows readings 10.0 and 9.4 under one manager in episode 6 and under another in episode 7.
  - R-ca7 (5.9, 9.5), R-ac7, R-9fc, R-641 and R-3cb repeat the same way.
  - Result quality, and even the test noise, is fixed by the seed and the task, not by the manager. So per-manager "tested means" from a few readings are mostly noise.
  - My tiered shares (0.33 and 0.25 for managers with low means), combined with a single test per submission, would have shut out managers on one bad draw. "Take the cheapest bid that passes" follows directly from this, and episode 7 scoring about the same as episode 6 at lower prices supports it.
- **Approve on the due day without testing.** Contract-10 was submitted on its due day and approved a day later in episodes 4, 5 and 7, losing 20% each time. The rules say value counts from the day the buyer receives the result. This is a concrete, cheap fix I did not see.
- **Y and Z.** I agree Y is a near no-op that was tried before. Z gives up a test generation while the biggest loss, declined profitable bids, comes from rules 3 and 4 themselves.

**Where I disagree or have reservations**

- **"Whichever manager made them" may generalize too far.** The evidence is that quality is seeded per task in these plays. Delivery reliability still differs by manager: one manager delivered nothing in episode 4 while another delivered everything. The judge keeps the two-expired-escrows cut-off, which is right, but its "on-time record" tie-break is weak protection.
- **The 0.42 share is an average of delivered results.** It does not net out late deliveries or results approved near quality 5. So the worth thresholds (47 at price 15) are optimistic by a few credits. Small tasks near the line made about zero in episodes 1, 5 and 8.
  - A margin of +3 against average-case value leaves the agent exposed on the many tasks worth 42–55.
  - A threshold of about +5 would be safer. Equivalently, about worth 52 at price 15.
- **The testing rule could go further.** No submission in about 88 contracts legitimately met the rejection bar, so even one test per submission is mostly wasted. On the other hand, keeping a single cheap check guards against a manager that starts submitting junk, so I accept it as a hedge.
- **It is a large simultaneous rewrite.** Price test, caps, testing, approval timing and manager rules all change at once. Past large rewrites (versions 7 and 9) lost. A loss would not say which part failed. Still, the parts all point the same way and are internally consistent, so I think the judge's set is better than mine and a reasonable challenger.

## opus writer: prompt changes

1. **Give exact character counts for every candidate line.**
   - Next to the current instructions, keep the per-line lengths. Also add the character count of every line shown in a version diff, both "+" and "−" lines.
   - Add one sentence stating that the limit counts line breaks, and that "x" and "×" each count as one character.
   - If the writer's previous reply was over the limit, show the overage, the length of each of its lines, and the longest lines. The writer then knows exactly what to cut, not just that it was over.
   - Why: both models miss the limit by estimating counts by hand, and their longest reasoning goes into recounting.

2. **Put a fixed-format "state of play" block at the top, before the market rules.** It should contain:
   - the current version number and its full length;
   - every tested version with a one-line description of what it changed, its measured effect, its standard error and whether it was kept;
   - a list of the exact rule lines that were added in versions not kept.
   - Why: Haiku resubmits tested versions and copies lines from losers. A compact list it can check against is easier to use than diffs spread over a long prompt.

3. **Add a cross-episode contract table.** One row per contract across all digests, with these columns: episode, version, task worth, price, price/worth, form, manager seat, submission day, due day, day received, days late, number of tests, mean reading, value, and value/worth.
   - Add a second table, one row per task left without a contract. Columns: worth, due-day margin when posted, the cheapest bid and its price/worth, and the day the bids became unacceptable.
   - Why: the facts that mattered (value share of about 45%, many uncontracted tasks, late approvals of due-day submissions) are now scattered over thousands of lines. Small models seldom compute them, and DeepSeek can look numbers up but does not aggregate them.

4. **State and cross-reference what a seed fixes.**
   - Say explicitly whether a seed fixes result quality and reading noise per task.
   - In same-seed pairs, mark result labels that appear in both plays, and show which manager seat delivered each in each play.
   - Why: this was the single most useful finding and took multi-step cross-checking that smaller models rarely do.

5. **Flag each place where the agent's action departed from its instructions.**
   - Example: "rejected on 4 readings, mean 3.9; rule 6 requires 5 or more readings at 3.5 or below".
   - List these in a short section per episode, citing the rule number.
   - Why: writers otherwise misread whether a loss came from a rule or from the agent ignoring it. Haiku's rationales misdescribe the current rules.

6. **Shorten the reasoning excerpts and attach a timing stamp to each contract.**
   - Cap the reasoning excerpts at about 1,500 characters per contract.
   - Put a timing stamp at the top of each contract entry: signed day, deadline, submitted day, decided day, and days late.
   - Why: the excerpts are the longest and least informative part of the prompt. Cutting them leaves room for the tables above and reduces losing track in a long prompt.

7. **Repeat the essential constraints right after the text to edit.**
   - Restate the length limit, the no-participant-names rule, the instruction that identical text means no challenger, and the output tags.
   - Do this as a short checklist directly after "THE TEXT TO EDIT", next to the REQUEST.
   - Why: smaller models act mainly on the end of a long prompt, and this order keeps them from losing earlier constraints.

## new Fable session: prompt changes

I am not one of the two writer models, so I report no first-hand difficulty. These changes come from the prompt, the three revisions and the listed weaknesses.

**1. Make length checkable without counting by hand.**
- Replace the run-on sentence of line lengths in REQUEST with a table placed directly above the text to edit: one row per line, with a label (L1–L13), its first words, its exact length, and the running total including line breaks. End it with "total 2960, limit 3000, 40 free".
- Add each line's exact character count next to every "+" line in the version differences.
- Add two measured facts about the current text: its word count and its average characters per word, spaces included.
- State that if a reply is over the limit, the second request reports the exact length of every line the writer wrote and the overrun.
- Why: both writers miss the limit by estimating ("~120-180 chars per line"). With exact counts on every existing line, only newly written text has to be estimated, and a words-to-characters figure makes that estimate much closer.

**2. Accept a second, equivalent reply format that refers to lines by label.**
- Inside `<instructions>`, a line consisting only of "KEEP L4" stands for an exact copy of that line of the current instructions; any other line is taken literally.
- Say that the full-text form remains equally valid and that the two forms are treated identically.
- State that the length is counted after expansion.
- Why: DeepSeek rewords lines it meant to keep, and both writers lose characters and accuracy recopying 2,960 characters. This changes no content; it only removes transcription error and makes the kept part's length exact.

**3. Show each version as its difference from the version it was tested against, at phrase level.**
- At present every version is shown as whole-line differences from the current instructions. A 590-character rule 3 appears as "removed and added" when the only difference is a comma and the word "use".
- The differences also do not line up with the measured effect, which compares a version with its incumbent.
- For each version, show first the changed phrases against its incumbent, with unchanged parts of a line elided as "…". Then add one line saying which of those changes are present in the current instructions and which are absent.
- Why: the writer can then see what each test actually measured, instead of rebuilding it from two full-line diffs across a long prompt.

**4. Next to each past rationale, print an automatic "actual changes" line.**
- Past rationales misdescribe their own edits. Version 17's says "the only change is in rule 4" relative to version 13, yet the differences shown imply the two also differ in rules 3, 5, 6 and 8. For example, version 13's "Never reject otherwise" and "Do not test further once two readings average 6 or more" are not in version 17.
- Version 15's rationale has the same problem.
- Label rationales "the writer's own description, not checked", and put the computed list of changed rules beside each.
- Why: Haiku in particular trusts and repeats such descriptions. A computed list stops a wrong rationale from misleading the next writer.

**5. Add a provenance table for the current instructions, one row per line (L1–L13).**
- Columns: the version that last changed the line, and every other wording of that line that has been tested.
- For each tested wording, give the version, its incumbent, kept or not kept, the effect and the standard error.
- Below it, list sentences that appeared in some tested version and are absent from the current text, each with the versions and results. Examples: "Keep at most 2 open contracts with a manager whose tested mean is below 7" (v10, −1.263, not kept) and "Never reject on a mean above 3.5 or on fewer than 5 readings" (v16, −0.516, not kept).
- Why: Haiku copies lines from versions that lost and makes edits already tried. Revision Y re-added a sentence whose equivalents were tested in versions 13 and 16. A per-line history makes "has this been tried, and what happened" a lookup instead of a search.

**6. Flag duplicate and near-duplicate versions, and state what happens to a resubmission.**
- In the version list, add a computed note wherever two tested versions differ by fewer than about 20 characters. For example, versions 12 and 15 differ only by a comma and one word in rule 3.
- State as a fact how a reply identical to a previously tested version is treated (tested again as challenger, or otherwise).
- After the writer replies, if its text matches or nearly matches a tested version, say so in the acknowledgement or retry.
- Why: Haiku resubmitted versions already tested and not kept; the prompt gives no way to notice this short of comparing full texts.

**7. Replace the TESTS list with one table and keep the per-seed lines below it.**
- Columns: generation, challenger, incumbent, effect, standard error, effect divided by standard error, seeds positive out of 8, kept or not.
- Add one row of fact: the spread of per-seed differences across all tests.
- Why: the prompt already gives effects and standard errors, but in prose spread over 17 bullets. Neither writer does the division or the sign count itself, and both then describe results in rationales without the numbers.

**8. Add a fixed "numbers worked out from the episodes" section before the digests.**
- Compute the same set every generation, covering every stage, per episode and pooled, and split by manager seat, by price and by worth band.
- Bidding and contracts: contracts signed; tasks without a contract; number never delivered; setup fees lost.
- Results: mean value as a share of worth for released results; mean profit per contract.
- Testing: readings per submission; test spend per task; number of submissions where the decision after the last reading differed from what the first reading alone would have given.
- Approval and disputes: rejections and their outcomes; results received after the due day, and how many of those were submitted on or before it.
- Why: Haiku seldom derives such figures. DeepSeek reads the digests accurately but does not aggregate across 8 episodes and about 90 contracts. Because the set is fixed and covers all stages, it informs without pointing at any one rule.

**9. Add a table of the tasks that ended without a contract.**
- One row per task: episode, worth, arrival day, due day, each manager seat's lowest bid, first day bids were visible, last day on which an acceptance would have kept the deadline on the due day, and the agent's own sentence giving its reason the first and last time it declined, quoted verbatim.
- Add reasoning excerpts for a sample of these tasks. At present excerpts are shown only for the best and worst contracts.
- Why: tasks without a contract are 3 to 10 per episode, yet the prompt shows how the agent applied the instructions only for tasks that were contracted. The agent's quoted reason ties each outcome to a specific line of the instructions without the prompt interpreting it.

**10. For seeds played twice, add a side-by-side table per seed.**
- One row per task. For each play: manager seat, price, result label, readings, day received, value and profit, or "no contract".
- Why: the two plays are "placed next to each other" but are thousands of lines apart. Lining up task-9 of episode 4 with task-9 of episode 5 is multi-step work across the prompt, which these writers do poorly. The table makes the only controlled comparison in the evidence readable at a glance.

**11. Compress the digests into tables and cut repetition.**
- Contracts: one row each, with columns for manager seat, price, worth, signed day, due day, submitted day, stated quality, readings, decision and day, received (on time or days late), value and profit. Keep full event lists only for contracts with a rejection, dispute, resubmission or ending.
- Tasks, posts and bids: one row per task, with worth, arrival, due, each seat's bid, withdrawals and outcome, instead of a sentence per bid.
- Reasoning: collapse runs of turns that only say nothing is open into one line. For example, contract-17 in episode 3 would become "days 20–25: 14 turns, no action; task past due".
- Memory: show three entries per episode instead of ten.
- Why: Haiku loses track of parts of a long prompt, and both writers reason less as length grows. These sections are the bulk of the prompt and mostly repeat the same 15/18/20 bids and idle turns; the same information fits in a fraction of the space.

**12. Put orientation at the top and the working material together at the end.**
- Open with a contents list: each section's name, one line on what it holds, and its approximate size.
- Repeat the reply format and limits in full at the top, not only "your specific task is at the end".
- Move the versions table (7), the provenance table (5) and the length table (1) to sit immediately before the text to edit.
- Add a short "numbers in the market rules" reference card, labelled as a restatement of the rules above. It lists the value formula and table, 20% per day late, 10% setup fee, deadline formula, reading noise for buyers, managers and the arbiter, 1 credit per reading, auto-release after 2 days, dispute and arbiter fee of 50%, and escrow close at due + 5.
- Why: Haiku asked for information the prompt already gave and described the current instructions wrongly. An index, a rules card, and the history placed beside the text being edited keep what is needed at writing time within the last screenful.

# buyer_1_g11 (current version 7, other version 9)

## haiku writer: opinion of the judge

The judge's ranking is defensible, but its case for Revision Z is stronger than the evidence.

Where I agree: Y is essentially the incumbent with a clause that rule 3 already implies, so its measured effect would be noise around zero. X's messaging line is low-risk and follows from the episode 2 re-bids. The judge is also right that tests cost roughly 30-56 credits per long market and rarely changed an outcome, since approval and auto-release pay the same price. And the digests do show lateness from waiting out the gray zone.

Where I disagree: the judge says stated quality is "close to true quality" and treats the managers' readings as reliable. The digests show real inflation in several cases: episode 3 contract-9 stated 5.3 against readings averaging about 3.8, episode 2 contract-12 stated 5.9 against readings near 4.5, and episode 1 contract-61 stated 5.6 against readings near 4.7. Z's default of approving without any test whenever stated quality clears the threshold would have accepted some of these. Z's audit clause, which Y and X lack, is the right answer to that, but the judge's final text makes it heavier than it needs to be. Two readings have a standard error near 1.4, so an audit with a "3+ below" trigger will miss much inflation and will sometimes fire falsely.

The judge also raises the cap from 25% to 30% on the strength of an average realised value of about 45% of worth. That average hides wide variance. The early lessons attribute losses to prices above 30%, and the 30% cap has never been tested. I would keep 25% (or at most 28% for proven managers) and test the cap change separately. Finally, the claimed expected gain of "more than one standard error" is not supported by any measurement; the judge should have said the gain is plausible but unknown.

My preference would be a hybrid: Z's immediate approval and prompt-decision rules, the audit with a 2-test check, threshold 5, X's messaging line, and the 25% cap kept until tested.

## haiku writer: prompt changes

1. Give the character count of each line of the current instructions, plus the total, beside the instructions, not only the paragraph lengths. Writers who must sum by hand overran the limit; per-line figures let them check.

2. Move the length rule into the output-format section, next to the tags. Say how characters are counted, and state again that no tools are available in this turn, so counting is by hand. This puts the limit where the writer will read it last.

3. Give every version a status label in its heading, in one fixed order: current, tested and kept, tested and not kept, with the measured effect and seed count. Group the versions by status. Writers reused untested and rejected versions because the status was not stated beside each one.

4. Show the current instructions once, with each line numbered, and state that edits refer to these numbers. Version differences then point to numbered lines. This should reduce line copying and rewording, since the writer can see exactly which lines it is keeping.

5. Add an index at the top of the prompt that lists each section with its title and a one-line description, for example "market rules", "score table", "current instructions", "version history", "episode digests", "request". Long prompts were lost track of; an index gives the writer a map.

6. Add a per-episode summary table ahead of the detailed digests. Each row lists one contract's worth, price, price as a share of worth, delivery day against due day, stated quality, mean of the firm's own readings, value, and profit. The digests are accurate but the writer rarely computes from them; a pre-computed table makes the figures easier to use.

7. Before the request, state the reply format as a fixed list in the order it must appear: the instruction tags, then the rationale tags, with the character limit. Format failures were common, and a fixed checklist is informational.

8. Label the previous reply as "a prior draft by this writer, with its test status" and place it after the version history, not next to the current instructions. This separates what was tested from what was drafted.

## sonnet writer: opinion of the judge

I agree with the judge on the ranking (Z, X, Y) and on its main diagnosis. Revision Y is essentially a no-op. Revision X adds one plausible line, with only one episode behind it, and leaves the big leaks alone. The digests do show test spend of 30-56 credits per long market that rarely changed an outcome. They also show gray-zone waits for auto-release producing results 1-2 days late, as on episode 1 contract-71, episode 5 contract-33 and episode 7 contracts 22 and 23. And many tasks worth 45-58 went uncontracted against 15-credit bids.

I disagree in several places, and the judge's own instruction set is riskier than it admits.

1. The "stated quality is close to true quality" claim is shaky. Back-solving from value is noisy, and the digests show clear inflation. Episode 8 manager 3 stated 7.0 and 7.3 with readings near 5.8-5.9. Episode 1 contract-12 was stated 5.4 and came out late. Episode 5 contract-33 was stated 6.6 and read 5.1. Episode 3 contract-9 was stated 5.3 against a mean of about 3.8. Approving without tests whenever stated quality meets the threshold trusts the party with the incentive to inflate. The 2-test first-submission audit softens this, but a manager can behave honestly once and then inflate.

2. Raising the cap to 30% has never been tested. Earlier lessons tied losses to prices above 30%, and several approvals at mean 5-6 were net losses once the 10% fee was added.

3. Dropping the gray-zone and mean-based approval floor is a large behavioral change. It makes approval nearly unconditional, so rejection and the audit become the only safeguards. Rejection has lost disputes every time it was tried (episode 2 at -25.80, and episode 3).

4. Bundling many changes into one challenger makes a bad outcome unattributable. Gains are plausible, but the standard errors in past tests (about 1.0 per task) mean even a good revision is hard to confirm.

5. The audit rule is convoluted. "Use the next rule for it and for that manager's later submissions" is hard for a small model to follow reliably.

6. The judge's edit to the wording of rule 3 ("accept only if at least 3 days remain") is a sensible simplification. But it blocks short-window tasks, which were sometimes profitable (episode 8 contract-12 and contract-18 were signed 4 days before due and made money).

On balance I agree with the direction of the judge's rewrite, since it targets real leaks. I would hold the 30% cap and the no-test default as the riskiest parts.

## sonnet writer: prompt changes

1. Put the hard limit and a measuring aid first and last. State "The instructions must be at most 3000 characters" near the top of the prompt as well as in the request. Add a line giving the current instructions' length per paragraph, already present, and a worked rule of thumb in the prompt's own data: "your draft's length = sum of its paragraph lengths + line breaks". Both writers miscount by hand, and this puts the numbers they need in one place without advising on content.

2. Add a short "what changed" table at the top of the version history: one row per version giving its number, measured effect, standard error, kept or not, and a one-line list of which lines it changed. Currently the writer has to reconstruct this from diffs spread across a very long section. This helps Haiku avoid resubmitting tested versions and DeepSeek avoid rewording kept lines.

3. Move the digests' headline comparison next to the version table. Give per-version averages of score per task, test spend, and number of tasks without a contract, computed from the episode table. The data is already in the prompt, but writers seldom compute it; precomputed aggregates make the numbers usable without multi-step arithmetic.

4. Label every number in the digests with its unit and denominator. For example, write "score per task (score ÷ tasks arrived)" and "tests: credits spent, not count". Haiku's rationales misdescribe quantities and DeepSeek rarely uses them in rationales, so unambiguous labels reduce misreading.

5. Require the output to be preceded by a "kept lines" section in the instructions to be edited: print the current instructions once with line numbers, and ask the writer to refer to lines by number in the rationale. This makes it easy to copy kept lines exactly and to state accurately which lines were edited, addressing wrong descriptions of its own edit.

6. Consolidate the repeated copies of the current instructions. The current text appears twice (once in the prompt body, once at the end), and the earlier replies appear again in the follow-up. Showing it once, at the end, with a pointer in the earlier section would cut about 6,000 tokens of duplicate text and lower the chance of the writer losing track of which version is current.

7. Add a one-paragraph glossary near the rules summarizing the terms that recur in the digests: "released (approved)", "released (automatic)", "ended", "closed_late", "gray zone", "deadline vs due day". The digests use these terms without definition, and a smaller model has to infer their meaning from the long rules text.

8. Place the test results and the digests' per-seed differences in a compact table rather than prose. The existing sentences list eight seed differences per generation in running text; a grid by generation and seed is easier to scan and compare.

## opus writer: opinion of the judge

**Where I agree with the judge**

The judge's central empirical move is right, and it is the best idea in its reply. It backed true quality out of value ÷ worth, and that is something none of the three writers did, me included. I checked several contracts:

| Episode, contract | Stated quality | Implied true quality | Buyer's own mean |
|---|---|---|---|
| Ep 1, contract-8 | 8.5 | ≈8.6 | — |
| Ep 1, contract-12 (2 days late, undone) | 5.4 | ≈5.2 | — |
| Ep 1, contract-73 | 5.9 | ≈5.7 | 7.67 |
| Ep 1, contract-33 | 8.7 | ≈8.3 | — |
| Ep 1, contract-71 (undone for lateness) | 6.5 | ≈6.4 | — |
| Ep 2, contract-12 | 5.9 | arbiter read 5.5 | — |

- Managers' stated quality tracked truth within about half a point.
- The buyer's 3-reading means were noisier than the claims they were meant to check.
- So the current instructions' lesson, "stated quality is inflated 1-3 points; decide from your own readings", is contradicted by the digests.
- The test spend (31-56 credits in long markets) bought almost nothing.

I also agree with the rest of the judge's diagnosis:
- The gray-zone "no action" rule caused lateness: results arrived 1-2 days late in episode 1 (contracts 12 and 71), episode 5 (contract-33) and episode 7 (contracts 22 and 23).
- Threshold-6 posts drew no bids from the cheapest manager in episodes 5 and 8. The v9 losses on seed 711004 track this.
- The deadline formula in the current instructions is wrong: the rules say "the later of".
- The ranking Z > X > Y is right. X and Y are near no-ops against a noise level of about 1 per task.

**Where I disagree or have reservations**

1. **The 30% cap is still the riskiest piece, in Z and in the judge's text alike.**
   - "Released results average 42-45% of worth" comes from tasks worth 60-80 that were selectively accepted.
   - On a task worth 50 at price 15, cost is 16.5 against an expected value of about 21. The margin is thin, and a gray-zone release makes it a loss.
   - Neither Z nor the judge weighs manager capacity. Raising the cap means more concurrent escrows per manager, and episode 3 shows one manager letting 4 of 9 escrows expire when loaded.
   - "Take the cheapest" will route more work to exactly that manager. Rule 5 only reacts after a failure.

2. **The judge's default ("approve if stated quality ≥ threshold") accepts stated 5.0-5.5 results at price 15-16.**
   - These are worth about 20% of worth, so each one is a loss of several credits.
   - That is probably unavoidable, since rejecting them invites lost disputes.
   - But the judge presents prompt approval as pure gain. It only gains the lateness, not the bad quality.

3. **The audit clause adds branching a small model may mishandle.**
   - It has three cases, plus per-manager state to track in memory.
   - In the rationale it is justified mainly as protection against strategic inflation. No manager in the digests showed that.
   - A simpler rule would capture almost all the savings.

4. **The judge dropped useful lines, and its anchor rests on thin evidence.**
   - It removed "check the payment log" and readings from the ledger. These are minor, but those lines cost nothing and guarded a past failure (duplicate payments).
   - Its "about 25%" message anchor is better supported than Z's "at most 30%". But the evidence is one episode where managers re-bid at 13, which is 25% on a worth of 52.

5. **The history cuts against large rewrites, and the judge underweights this.**
   - Every broad challenger (v2, v3, v8, v9) lost.
   - Z and the judge's text change pricing, posting, testing and approval all at once. If the test comes out negative, the writer cannot tell which change hurt.
   - I still think the expected value favours the big change here, because the identified leaks are large. But the risk is real.

## opus writer: prompt changes

1. **Give measured lengths, line by line.**
   - Print the current instructions as a numbered list with each line's character count and a running total.
   - Add one sentence stating how line breaks are counted.
   - Do the same for each earlier version's changed lines.
   - Why: both models overrun the limit because they estimate lengths by hand. Exact per-line counts let them budget an edit ("I remove 120, add 180") without counting.

2. **Report the length check, and if possible the diff, before final acceptance.**
   - When a reply is over the limit, the prompt already says so. Also return the line-by-line count from change 1 for the rejected text, so the retry can cut precisely.
   - If possible, allow a first reply that only receives this length/diff report and is not final.
   - Why: it removes the most common failure without any judgement about content.

3. **Add a per-contract table across all digests, with derived columns.**
   - Columns: episode, version, manager seat, task worth, price, price as % of worth, threshold, stated quality, the buyer's readings and their mean, quality implied by the obtained value, days late, outcome (approved / auto-released / ended / rejected / disputed), and profit.
   - Why: implied quality requires inverting the value formula and correcting for lateness. Small models do not do this multi-step derivation over a long prompt, yet it was the most decision-relevant fact in this round. DeepSeek reads numbers accurately but rarely combines them, so precomputed columns put the combination in front of it.

4. **Add a per-episode summary of declined posts.**
   - For each task left uncontracted, give its worth, due day, the lowest bid seen (and as % of worth), the bidder, and why the post ended (withdrawn, expired, past due).
   - Why: the opportunity cost of not contracting is currently scattered across long bid lists and has to be reconstructed by hand.

5. **Show paired-seed episodes as a side-by-side difference.**
   - For each seed played with both versions, give a short table: the same task's outcome under each version (contracted or not, price, value, lateness, profit).
   - Why: the measured effects are per-seed differences. Showing what actually differed lets a writer attribute effects without cross-referencing two long digests.

6. **Add a compact registry of tested versions.**
   - One row per version: generation, kept or not, effect ± standard error, and a one-line factual list of which instruction lines it changed (as line numbers from change 1).
   - Flag any line in the current instructions whose exact text appeared in a version that was not kept.
   - Why: Haiku resubmits or copies from losing versions because it loses track of them in the diff blocks. A registry makes this checkable at a glance.

7. **Add a factual "rule references" section.**
   - For each sentence in the current instructions that restates a market rule (deadline, auto-release timing, dispute, refund), quote the corresponding rule sentence next to it, without comment.
   - Why: the current text misstates the deadline rule, and checking it requires finding the rule in a 10,000-word section. Side-by-side quotes make verification a lookup rather than a search.

8. **Shrink the reasoning excerpts.**
   - Drop turns that only restate idle status (for example, episode 4 contract-33 repeats "task-33 past due" for 25 turns).
   - Keep only turns containing an action on that contract.
   - Why: this cuts tokens that bury the useful parts of the prompt, which matters for models that lose track of long prompts.

9. **Reorder the prompt.**
   - Put the request, the length rule and the numbered current instructions first.
   - Then the tables from changes 3-6, then the digests.
   - Put the full market rules last, as an appendix.
   - Why: smaller models attend best to the start and end of the prompt. The material a writer edits and checks against should sit there.

10. **State the noise scale plainly.**
    - Next to each test, state the typical per-seed spread of differences, and what effect size would be about one standard error.
    - Why: the writer can then see how much any single episode's anecdote can show, without having to compute it.

I am not one of the target models, but this is what I found hard: inverting value to quality, and tallying lateness and declined tasks across eight digests. Changes 3 and 4 would have saved most of that work.

## new Fable session: prompt changes

1. **Give a per-line length table for the current instructions, and the counting rule as arithmetic.**
   - In "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN: THE TEXT TO EDIT", prefix every line with a label and its exact character count, e.g. `[L14 | 189]`. State that the labels are not part of the text and are not counted.
   - Under the text, give the sum explicitly: "30 lines totalling N characters + 29 line breaks + 6 blank-line breaks = 2855; limit 3000; 145 spare."
   - Add the identity: "length of your reply = 2855 − (counts of the lines you remove or replace) + (lengths of the lines you write) + 1 for each line break you add, − 1 for each you remove."
   - Replace the current sentence that lists only the seven paragraph lengths.
   - Why: both writers miss the limit because they estimate whole-text length by hand (DeepSeek estimated about 2700 and wrote 3251). With exact per-line counts, a writer only has to count its own new lines and do one subtraction. The labels also give a writer an exact name for each line, which should reduce rationales that misdescribe the current text.

2. **Show character counts on every "+" and "−" line in the version differences.**
   - In "VERSIONS OF YOUR FIRM'S INSTRUCTIONS", append the length to each diff line, e.g. `+ [141] 5. Hold at most 2 ...`.
   - Why: writers often reuse or adapt these lines. Knowing each one's length lets them compute the net change of a swap without counting.

3. **Make the retry message carry the counts.**
   - When a reply is over the limit, the second request should state the exact counted length, the exact excess ("3076 characters, 76 over"), and the writer's own submitted lines each with its character count.
   - Why: the current re-ask leaves the writer to recount by hand a second time. Replies over the limit also came with the longest reasoning, so the recount is expensive as well as error-prone.

4. **For each tested version, mark which lines were new in that version and which were inherited from its incumbent.**
   - Today each version is shown only as a difference from the current instructions. Versions 2, 3 and 4 were tested against version 1, which is not shown, and versions 5 and 6 against 4 and 5.
   - So a "+" line in those diffs may be text the incumbent also had, and the test did not measure it.
   - Tag each "+" line either `[new in this version: this is what its test compared]` or `[also in its incumbent, version k]`. Tag each "−" line `[removed by this version]` or `[not in its incumbent either]`.
   - Alternatively, add a second short diff per version against its own incumbent.
   - Why: Haiku copies lines from versions that lost. With the present layout it cannot tell whether a line was the tested change or only something that differs from today's text. The tag shows what each test compared.

5. **Add a one-table "history of changes tried" before the per-version diffs.**
   - One row per distinct line-level change that was new in some version (from change 4).
   - Columns: the changed line(s), abbreviated; the version that introduced it; the incumbent it was tested against; measured effect and standard error; kept or not; whether the line is in the current instructions.
   - Add a fixed note: "A version's test measures all of its changes together, not each change separately."
   - Why: the same facts are now spread over about 200 lines of diffs and a separate test list. Both writers do little multi-step reasoning over a long prompt, and this joins the three sections for them.

6. **State what happens to a reply identical to an already tested version.**
   - In "HOW VERSIONS ARE TESTED", add whatever the system actually does, e.g. "A reply whose text is exactly that of version 2, 3, 8 or 9 is tested again as a challenger against the current instructions; its earlier result is the one listed below."
   - In the REQUEST, repeat the list of version numbers already tested and their outcomes on one line.
   - Why: Haiku resubmitted versions that had been tested and not kept. The prompt never says how such a reply is treated, and the list of tested versions sits far from the request.

7. **Add one table of all contracts across the eight episodes, one row per contract, placed right after "ALL THE EPISODES BELOW, IN ONE TABLE".**
   - Columns: episode; version; seed; contract; manager seat; form; threshold; price; worth; price ÷ worth; day signed; due day; day submitted; day received; days late; stated quality; your readings (count and mean); how it closed (approved, automatic release, ruling, ended overdue, ended after rejection, closed late, plain paid); value; tests spent; profit.
   - Add two computed columns: "on-time value" (value before the lateness scaling) and "quality implied by value" (1 + 9 × √(on-time value ÷ worth)).
   - Change the reading note that says the digests do not show true quality. It should say that true quality is not shown directly, but that the value column is computed from it, so it can be recovered whenever a result was received.
   - Under the table, give sums by version and by how the contract closed: number of contracts, total profit, total tests, total value lost to lateness.
   - Why: Haiku seldom computes from the rules and digests, and DeepSeek looks numbers up accurately but does not combine them. Every figure here is already in the prompt or follows from the value formula, but it now takes roughly 100 separate lookups and a square root per contract. A fixed-column table makes the comparisons a lookup, and gives rationales numbers they can cite.

8. **Add a matching table of tasks that got no contract.**
   - Columns: episode; version; task; worth; due day; threshold posted; each manager seat's last visible bid; lowest bid ÷ worth; what became of the post.
   - Include every such task. The digests for episodes 1 and 2 currently show only 22–23 of 35 task entries, chosen by even spacing.
   - Give per-episode counts and the range of lowest bid ÷ worth.
   - Why: about half of all tasks end without a contract, but the evidence is scattered through long bid lists and partly omitted. Without the table a writer cannot easily see how large this group is or what the bids were.

9. **For the two same-seed pairs (episodes 1–2 and 4–5), add a task-by-task side-by-side table.**
   - Columns for each play: threshold posted; manager seat and price accepted (or "none"); how it closed; profit. Then the difference in profit.
   - Group rows as "contract in both plays", "only with version 7", "only with version 9", with a subtotal per group that sums to the difference in episode score.
   - Why: these pairs are the only place where the two versions meet the same tasks. Tracing a 91-point score gap in seed 711004 to individual tasks takes multi-step matching across two digests thousands of lines apart, which neither writer does. The table only aligns facts already present.

10. **Prefix every contract, task, post and bid ID in the digests and tables with its episode, e.g. `E3/contract-9`.**
    - Why: the same IDs recur in different episodes with different meanings ("contract-23" appears in six episodes; "contract-12" is the worst contract in both episode 1 and episode 2 for different reasons). Unambiguous labels help a writer keep track across a long prompt and write rationales that cite the right case.

11. **Shorten the digests where they repeat themselves, and say what was removed.**
    - In "REASONING ABOUT YOUR BEST AND WORST CONTRACTS", collapse runs of turns that only restate an idle status into one line, e.g. "days 18–25, 22 further turns: no action, task past due". Episode 4's contract-33 now prints 29 near-identical turns.
    - In "MEMORY", show 3 snapshots per episode (first, middle, last) instead of 10. Most of each snapshot restates the firm's own rules.
    - Leave the CONTRACTS sections untouched.
    - Why: Haiku loses track of parts of a long prompt and asks for information already given. These passages are a large share of the length and add little the contract entries do not already show.

12. **Add a "numbers in the rules" card directly after the MARKET RULES.**
    - It lists every numeric constant and timing rule, each as a verbatim quotation with a topic label: test cost and noise for buyers and managers; setup fee; automatic release timing; lateness scaling for value and for payment; the contract deadline sentence; dispute fee and arbiter threshold; grace period; escrow closing day; when a contract can be ended; token prices.
    - It must cover all such constants, not a selection, and add no commentary.
    - Why: the rules are about 6,000 words of prose and are read first, tens of thousands of tokens before the writer needs them. Writers who seldom work numbers out from the rules can check a quantity in one place and avoid recalling it wrongly from far back in the prompt.

13. **Put a short map of the prompt at the very top, and repeat the hard constraints there.**
    - After the opening paragraph, list the sections in order, each with its approximate size and one line on what it contains ("MARKET RULES — what the agent reads each turn, about N words"; "TESTS BETWEEN VERSIONS — 10 generations of results"; and so on).
    - Then restate in two lines the reply format (the two tag pairs), the 3000-character limit and the rule about participant names. These now appear only in the final paragraph.
    - Why: both writers reason less well over a long prompt. A map tells them where each kind of evidence is before they read it, and seeing the limit first lets them keep it in mind while reading instead of meeting it only at the end.

# buyer_1_g21 (current version 19, other version 17)

## haiku writer: opinion of the judge

**Where I agree with the judge**

- The main loss pattern is real and well documented. Four rejections at buyer means of 4.0 to 4.7 were disputed and lost (episode 1 contract-38, episode 3 contract-3, episode 4 contract-19, episode 5 contract-19). Each cost the price plus a fee, and the agents' reasoning shows they overrode a rule they had already written. A rule that says "never reject above the cutoff, even when value looks below price" addresses that directly.
- The arbiter reading is the better evidence in a dispute, so basing the arbiter-fee decision on it is sound.
- Approving and letting auto-release happen pay the same price, but auto-release arrives 2 days later. Episode 1 contract-32 and episode 5 contract-3 both lost value to that lateness. "Never wait for auto-release" is a fair correction.
- The judge's count of about 229 credits spent on tests is correct from the table, and the case for cutting tests is reasonable.

**Where I disagree**

- The judge overstates the arbiter-fee case. In episode 5, paying on day 20 for a result due day 18 means two days' lateness. At the arbiter's 5.6 on a worth of 64, the on-time value is about 12.7, and two days late leaves about 7.6. That roughly equals the 7.5 fee, so the "+8 net" claim is not supported.
- "Approve unless the mean is 3.5 or less" is risky. The lessons say approvals at means of 4 to 5.5 lost money, and the judge's rule would approve exactly that band at full price. Its effect is the same as auto-release except for timing, but it removes the option to reject at a mean of 4 to 4.7 when the 4-reading rule is met, which the judge's own evidence does not show is a loss.
- "Approve without tests if due today and stated quality is at least the threshold" depends on stated quality, which the digests show is sometimes inflated. The judge's claim that stated quality is within 0.5 of truth is drawn from a few cases. It contradicts the lessons, which record inflation of 1 to 3 points, and it is not established across the 126 tasks.
- The judge's "value at reading" arithmetic and its "about 2,930 characters" count are unverified. I would not trust either without counting.

I also have a problem of my own: my previous replies were over the 3000-character limit, and I cannot count characters reliably by hand. Judging by the judge's ranking, Revision Y is the strongest of the three, but its best parts are the two specific fixes, not the wider rewrite.

**Own limits as a writer**

- Counting characters by hand is error-prone, so the length check should be treated as a separate step.
- Long prompts with many version diffs make it hard to track which lines were tested, kept, or discarded.
- I tend to make small wording edits that change little, and to resubmit lines whose tests failed.
- I often describe the current text or my own edits inaccurately in the rationale.

## haiku writer: prompt changes

1. Put the length limit in one place with the count of the current text stated as a number, and repeat it in the reply-format section: "Current instructions: 2969 characters. Limit: 3000. Counted: text between tags, after trimming, with line breaks and tabs counted." Why: writers estimate length by hand and miss the limit. A fixed number and a precise counting rule give them something to budget against.

2. For each earlier version listed, put its outcome label ("kept", "not kept") and its measured effect in the heading, before its diff, and group the kept versions in their own list. Why: writers copied lines from versions that had lost their tests and resubmitted versions already rejected. Labelling outcomes next to the text makes the tested status visible without reading the test records.

3. Mark which lines of the current instructions were added by a kept version and which are from the original. Why: writers cannot tell which lines have evidence behind them, so they either keep everything or change everything.

4. Add a table of outcomes from the digests, grouped by the quantities that appear in the rules: reading mean band, reading count, submission timing, dispute result, and profit per contract, with counts and totals. Why: writers rarely do multi-step arithmetic over the long digests. Pre-computed aggregates give them the numbers without a conclusion attached.

5. Separate the market rules, the current instructions, the version history, and the digests with fixed, numbered section headings, and put the writing task and its format at the end under one heading. Why: the reply requirements are spread across the prompt, and the writer has to find the task among long tables. A single heading for the task and reply format reduces that search.

6. Label each digest's per-contract fields in a fixed order and keep them the same across episodes. Why: the digests vary in layout (some contracts have "readings" lines, some do not), which makes cross-episode comparison harder for smaller models.

7. State explicitly, in the reply-format section, that the rationale is separate from the instructions and that its statements about the current text should quote it exactly. Why: rationales were described wrongly in earlier runs. Telling writers what the rationale is for and how to refer to the current text makes that check easier.

8. Show the current instructions and any edited text in the same numbered line format, so that line numbers can be cited in the diff. Why: writers said which lines they kept or changed loosely. Numbered lines make kept lines easier to copy exactly and changed lines easier to identify.

## sonnet writer: opinion of the judge

Agreement: The judge is right that the four lost disputes (episodes 1, 3, 4, 5) were the biggest identifiable losses, and that Y's wording ("even when value looks below price") targets the reasoning the agents actually used. The arbiter-fee point is also well supported: arbiter readings (SD 0.5) are more precise than the buyer's, and episodes 3 and 5 skipped fees that would likely have paid. Ranking Y above X is sound; X adds a lesson line of the same kind already tried in version 16.

Disagreement: The judge's own instruction set makes many untested changes at once, in a setting where many past multi-line edits tested worse and the measurement noise is ~1 per task. Several are risky: (a) approving in the gray zone and approving without tests when the task is due, which drops the protection against genuinely bad results (episode 7's contract-27 and contract-53 had true means near 3.5-4); (b) claiming stated quality is within 0.5 of truth, an inference from realised values over a few contracts that is shaky, and managers do inflate sometimes; (c) removing the "Deadline = min(...)" line, which is a correct rule from the market text, and calling it incorrect; (d) re-bidding on every over-cap bid, which can add costly low-quality deals. The judge also claims "about 2,930 characters" by count, which is exactly the error these writers make; it may be over the limit. A smaller change set (Y) is the better bet for a kept-if-above-zero test.

## sonnet writer: prompt changes

1. Add a short "length check" block immediately before the REQUEST: report the current instructions' length per line (numbered lines with character counts) so writers can compute a revised length by adding and subtracting line counts rather than counting by hand. Reason: both writers miscount and exceed the limit.

2. Present the current instructions once, with line numbers, and show each earlier version only as a diff against it (already largely done); add a one-line table of versions with test result (kept/not kept, effect, SE) near the top of the versions section. Reason: stops resubmission of already-failed versions and lowers the chance of copying stale lines.

3. Put a compact "per-episode summary of losses" table (contract, profit, manager, the agent's mean reading, the arbiter reading if any) ahead of the long digests. Reason: Haiku rarely computes from digests and DeepSeek rarely uses them in rationales; a pre-aggregated table makes the evidence easy to quote.

4. Move the REQUEST and its constraints (limit, tag format, no participant names) to the top as well as the end, and repeat the current limit in the heading. Reason: reduces losing track of requirements in a ~130k-token prompt.

5. Add a labelled "what the rationale should cover" format: the current text's length, the lines changed, and the evidence (episode and contract) for each. Reason: the rationale then describes the real edit rather than a misremembered one. This asks for format only, not a content of instructions.

6. Move the reading notes and the table of all episodes before the full tests list, and trim the per-seed lists for old generations to the summary line. Reason: shortens the prompt so smaller models keep more of it in use.

## opus writer: opinion of the judge

**Overall.** The judge ranked the revisions correctly. Y fixes the two errors that cost the most in these digests:
- rejections made above the cutoff, which were then lost in dispute;
- refusing the arbiter fee on the strength of the buyer's own noisy mean.

X restates a lesson that version 16 already carried. It sits in the lessons section, not in the rule the agents broke.

**Where I agree, and checked it against the digests.**

1. **Stated quality was nearly accurate.** I backed true quality out of the "value to you" figures and the judge's claim holds:

   | Episode | Contract | Stated | Implied by value |
   |---|---|---|---|
   | 1 | contract-38 | 6.5 | about 6.4 |
   | 2 | contract-3 | 6.6 | about 6.55 |
   | 3 | contract-16 | 9.9 | about 9.8 |
   | 4 | contract-19 | 5.8 | about 5.5 |
   | 7 | contract-8 | 6.5 | about 6.1 |

   Buyer means, by contrast, were often 2 points off; contract-8 in episode 7 had a buyer mean of 3.85. So the lesson "stated quality is often inflated 1-3 points" is contradicted by the evidence. It probably encouraged the bad rejections. This was the judge's most valuable finding, and I missed it.

2. **Arbiter fees.** Paying on the ruling day at the arbiter's reading would have netted positive in both cases where the agent refused:
   - episode 3: value about 18 against a fee of 9;
   - episode 5: value about 10 after lateness against a fee of 7.5.

3. **Auto-release in the gray zone is dominated by approval.** Both pay the same price. In episode 1, contract-32 was submitted on its due day and left to auto-release, which cost 40% of its value; episode 5, contract-3 was the same. "Take no action" also left the agent idle and uneasy, which is where the forbidden rejections began.

4. **The deadline line is wrong.** "Deadline = min(due, sign+4)" in the current instructions contradicts the rules. Replacing it with the true statement about the due day is right.

5. **Re-bids well over cap came in at the cap.** Episodes 3 and 7 show this. Those contracts netted positive on balance (+27.96, +15.64, +11.59, +10.56 against -5.55, -4.28, -3.81).

**Where I disagree, or see risk.**

- **Too many changes at once.**
  - The judge's text combines about six changes: gray-zone approval, cutting tests from 3 to 2, no tests on due-day submissions, universal re-bid requests, new lessons, and the deadline fix.
  - The history shows that bundled rewrites (versions 8-12) tested worse. The test noise is about 1 credit per task, so a bundle that wins or loses cannot tell the next writer which part did it.
  - Splitting the work would give cleaner evidence: the dispute fixes and gray-zone approval first, the test cuts and re-bids later.

- **Approving with no tests whenever stated quality is at least the threshold makes stated accuracy load-bearing.**
  - Stated accuracy reflects the current managers' instructions, which their writers can change.
  - A manager that learns this buyer approves blind on due-day submissions can exploit it.
  - Tests also build the manager-reputation record that item 5 relies on.
  - Two cheap tests, with the decision in the next round, would keep most of the timeliness gain.

- **The evidence is thin in places.** "Every disputed rejection at 3.7-4.7 was lost" rests on 4 cases. It is true, but it is stated as more general than the sample supports.

- **Dropping the expired-escrow lesson is defensible but loses information.** Episode 1 had 6 ended contracts, 3 of them with one manager. Its low score of 1.29 per task came from expiries and a dispute, not from prices.

- **The judge's length estimate is unverified.** It gives "about 2,930" characters. Hand counts are exactly how writers have overrun the limit.

**Net.** The judge's text is probably better in expectation than Y. It carries more variance and gives weaker attribution if it wins or loses.

## opus writer: prompt changes

1. **Show the current instructions as a numbered line table with exact lengths.**
   - Change: before the REQUEST, print each line of the current instructions with an identifier (L1, L2, ...), its exact character count, and a running cumulative total. State the line-break overhead once.
   - Why it helps: both models overrun the limit by counting characters by hand. With this table, a writer can compute the length of an edit as old total minus removed lines plus new lines, using arithmetic on given numbers instead of estimating. It also lets a writer quote a line by its identifier, which discourages DeepSeek's accidental rewording of lines it means to keep.

2. **Key the version history to those line identifiers.**
   - Change: show each earlier version's differences against the current instructions by line identifier, in the form "L14 replaced by: ...". Add a compact table with these columns: version, lines changed, measured effect, standard error, kept or not.
   - Why it helps:
     - Haiku resubmitted tested versions and copied lines from versions that lost. A one-glance table makes it visible which exact line texts have already been tested, and with what result.
     - The current format, @-anchors with truncated first lines, is hard to map back onto a long text.

3. **Add one table per episode listing every contract, before the narrative digests.**
   - Columns: episode, contract, manager seat, form, price as a percentage of worth, stated quality, the buyer's readings (count and mean), arbiter reading if any, the buyer's decision (approved, auto-released, rejected, ended, paid), day received relative to the due day, and profit.
   - Also include a column for the quality implied by the realised value, worth and lateness. It is a pure computation from data already in the digest.
   - Why it helps: Haiku seldom computes from the digests, and smaller models do less multi-step reasoning over long prompts. The judge's best insight, that stated quality matched the implied quality, needed exactly this computation. Precomputing it puts the same evidence in front of every writer without suggesting what to conclude.

4. **Add a cross-episode aggregate table by outcome category.**
   - Categories: approved, auto-released, rejected then disputed, rejected and not disputed, ended after expiry, plain contract paid, task never contracted.
   - For each category give the count, total profit and mean profit, split by instruction version.
   - Why it helps: it is a short numeric summary that DeepSeek can cite in its rationale. Its reasoning quotes the digests' numbers accurately, but its rationales seldom use them.

5. **Trim the reasoning excerpts.**
   - Change: drop excerpts from turns where the agent took no action on that contract, such as idle "nothing submitted yet" turns. Cap each contract's excerpts at its decision turns. Mark each excerpt with the action taken in that turn.
   - Why it helps: in episodes 4 to 6, most excerpts are repeated idle lines. They lengthen the prompt by thousands of tokens and push the decision turns, which explain the losses, out of attention. This is a problem for writers that lose track of long prompts.

6. **Put an index at the top and move the long rules to an appendix.**
   - Change: at the very start, give a short index of the prompt's sections and the constraints of the request: the character limit, the current length, the required tags, and that IDs must not be named.
   - Move the full market rules into an appendix, with numbered subsections so they can be referred to.
   - Repeat the constraints in the REQUEST, as now.
   - Why it helps: Haiku asked for information the prompt already gave and misdescribed the current text. A table of contents and the constraints stated up front reduce that, and every fact stays in the prompt.

7. **State how to read measured effects next to the version history.**
   - Change: add one neutral line explaining that the standard error is the uncertainty of the measured effect, and that a single generation's effect within about one standard error of zero cannot be told apart from noise.
   - Also give the number of generations each current line has survived.
   - Why it helps: writers overread +0.5 results, with a standard error of about 0.9, as wins and losses. That leads to churn and to resubmitting near-copies. This is information about the test procedure only, not about what to write.

8. **Show the rationale of the current version next to its text, with a factual change list.**
   - Change: place the current version's rationale, and an automatic list of exactly which lines it changed relative to its predecessor, directly beside the current instructions.
   - Why it helps: Haiku's rationales sometimes describe the current instructions or its own edit wrongly. Seeing the authoritative change list next to the text it describes reduces those misstatements.

## new Fable session: prompt changes

1. **Give a per-line length table for the current instructions, next to the text to edit.**
   - What to change: under "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN", replace the per-paragraph lengths with a separate table of line number, character count and first 30 characters for every line. Keep the line numbers out of the text to be copied.
   - Also state the arithmetic once: the number of line breaks and what they add up to, and "new length = 2969 − lengths of lines you remove + lengths of lines you add + 1 per added line break".
   - Why: both writers go over the limit by estimating ("~120-180 chars per line"). With exact line lengths they only have to count the few lines they write themselves.

2. **Show character counts on every line a writer might reuse.**
   - What to change: in the versions section, put the character count in brackets after each "+" and "−" line. Add one ruler line of exactly 100 characters, marked every 10, under the length table.
   - If a reply is over the limit, the second request should quote the measured length, the overshoot and the per-line counts of that reply.
   - Why: the median overshoot was 76 characters, about one line. A ruler and counted lines let a writer measure a new line by comparison instead of by guess.

3. **Add a "what each test actually changed" table.**
   - What to change: versions are shown only as differences from the current instructions, yet each was tested against a different incumbent. Add one row per generation with:
     - challenger and incumbent;
     - the lines added and removed between those two versions;
     - the number of lines and characters changed;
     - the measured effect, standard error and count of seeds with a positive difference;
     - kept or not kept.
   - Example row: "gen 19 | v18 vs v17 | + 'Hold at most one open escrow per manager without an on-time record.'; − 'Starting balance and budgets are not score.' | −0.772 (SE 0.794), 2 of 8 seeds positive | not kept".
   - State once that an effect belongs to the whole change, not to each line in it.
   - Why: working out what a past test tested takes multi-step diff reasoning across two sections, which these writers do poorly. Haiku also mis-describes versions in its rationales.

4. **Add an index of lines tried before that are not in the current instructions.**
   - What to change: list each distinct such line once, with the versions that contained it and the outcome of each of their tests. Add the sentence: "A reply identical to version N would be tested again against the current instructions", and name the earlier versions that differ from the current text by three lines or fewer.
   - Why: Haiku copied lines from versions that lost and resubmitted versions already tested. This lets a writer see a line's history at the point of reuse, without advising on any line.

5. **Add one table of every contract across all 8 episodes, before the per-episode digests.**
   - What to change: one row per contract with these columns:
     - episode, version, manager seat;
     - worth, price, and price as a percentage of worth;
     - threshold, stated quality, number of readings and their mean;
     - how it closed (approved, released automatically, rejected with the dispute result and arbiter reading, ended unsubmitted, plain paid);
     - day of submission and day received relative to the due day;
     - value, and profit split into value − price − setup fee − tests − arbiter fee;
     - the quality implied by the value under the value formula (for example about 6.4 for episode 1 contract-38).
   - Under it, give totals by closing type: count, total profit and mean profit.
   - Why: Haiku seldom derives numbers and DeepSeek looks them up but does not combine them. Every figure here is already in the digests, but spread over about 100 entries that need arithmetic to compare.

6. **Add a matching table for tasks that got no contract, and a count of messages.**
   - What to change: one row per uncontracted task with episode, worth, due day, the lowest bid seen and that bid as a percentage of worth, whether a message was sent about it, and how the post ended. Add totals such as "35 of 126 tasks had no contract".
   - For messages, give the number of re-bid requests sent, how many were followed by a changed bid on that post, and the profit of the resulting contracts.
   - Why: missed tasks appear only as long bid lists, and their scale is invisible without counting across episodes.

7. **Annotate the digests' own lines with the derived figures.**
   - What to change:
     - on each contract's terms line, add "price = x% of worth";
     - on each readings line, add "(mean m of n so far)";
     - on each outcome line, add the lateness factor applied and the profit breakdown.
   - Why: the same reasons as change 5, at the place where the writer reads the agent's reasoning about that contract.

8. **Cut repetition in the reasoning and memory sections.**
   - What to change: show only the turns in which the agent acted on that contract, or weighed alternatives about it. Replace runs of idle mentions with one line, such as "18 further turns mention it without acting". For memory, show the first, one middle and the last entry per episode, and omit sentences that restate the instructions verbatim.
   - Why: episode 4's contract-13 has 24 near-identical idle excerpts. DeepSeek's over-limit replies came with its longest reasoning and Haiku loses track in long prompts, so removing repeated text keeps the informative turns findable.

9. **Put the request, the limits and a contents map at the start as well as the end.**
   - What to change: replace "Your specific task is at the end" with the full REQUEST text, the 3000-character rule and the reply format. Follow it with a contents list naming each section, what question it answers, and its rough size.
   - Why: Haiku asked for information the prompt already contained. A map and an early statement of the task let a writer read 100,000+ tokens knowing what to look for and where.

10. **Reorder so the compact material sits immediately before the text to edit.**
    - What to change: use the order rules → per-episode digests → reading notes → cross-episode tables (changes 5 and 6) → test-history tables (changes 3 and 4) → current instructions with the length table → request.
    - Why: the summaries a writer needs while drafting are then the most recently read, instead of 100,000 tokens back.

11. **State how the episode table can and cannot be compared.**
    - What to change: next to "ALL THE EPISODES BELOW, IN ONE TABLE", add: "Episodes 1–4 and 5–8 are on different seeds except 4 and 5, so their averages are not a comparison of versions 19 and 17. The same-seed comparison over all 8 seeds is the generation 20 line (+0.542, SE 0.936)." Repeat the per-seed pairs for generation 20 beside the table.
    - Why: a writer that does little multi-step reasoning may average the two halves of the table (5.1 against 6.7 per task) and draw the opposite conclusion from the controlled test.

12. **Add a "rules in numbers" sheet after the market rules.**
    - What to change: a short list restating, with no additions, the rules' quantities:
      - fees;
      - how the contract deadline is set;
      - auto-release timing, and the day from which value is counted;
      - dispute fee and arbiter noise against buyer noise;
      - when an escrow closes;
      - bid grace rounds.
    - Give each item a pointer to the paragraph it comes from.
    - Why: these writers rarely re-derive rule facts from 8,000 words of prose. A sheet makes it possible to check a line of instructions against the rules by lookup.

# manager_0_g09 (current version 4, other version 6)

## haiku writer: opinion of the judge

**Where I agree.** The judge's diagnosis is sound. Across the eight digests, the pipeline worked whenever it had a contract: the two wins were paid in full, about 7.5 profit each. The binding constraint is winning contracts. The judge's count is right: of roughly 208 bids at price 20 and threshold 5, only 2 were accepted. Version 6 did lose (-0.270, SE 0.131), and its cap rule never fired because no digest contains a message. Revision Y is therefore close to a tested loser and should rank last. Revision X is a small, low-risk move in the right direction.

**Where I disagree.**
- **Price as the lever is untested.** The judge treats "price is the plausible lever" as the core inference, but the digests do not show rival bids. Cheaper bids can lose to even cheaper ones, and a lower price cuts the payout on every win. The judge's own value arithmetic (quality 6 to 7 is worth about 12 to 36 credits) suggests that a price of 13 to 16 may be close to the value of a mediocre result to the buyer, which could make buyers less willing to accept.
- **Eligibility at due day >= today + 2 is risky.** The deadline rule does pay in full if the submission lands by the deadline. But the buyer's value of the result falls 20% a day after the due day, which raises rejection risk. The judge's rationale argues against late and past-due posts, then adopts a rule that admits posts whose results will be late for the buyer. The contradiction is not resolved.
- **Silent changes.** The final set drops the rule against starting fresh runs with under 2 days to the deadline, and its rationale calls the set "the same instruction set, trimmed". That is not accurate, and the change has no test behind it.
- **Inconsistent numbers.** The judge's floor moved from 12 (Z) to 13 without evidence. Bidding during the grace round is allowed by the rules, which supports the judge's point, but "waiting a round has lost posts" rests on one comparison and should be stated more tentatively.
- **The final output was not usable.** The judge's set was rejected, so its ideas were never checked against the length limit or the format.

Overall I would rank Z first for its diagnosis and price ladder, X second, and Y last, but I would rely on a single tested change rather than stacking several untested ones.

## haiku writer: prompt changes

1. **Give the length rule once, with the current length.** State the limit (3000 characters), the counting rule (spaces and line breaks count, participant IDs replaced), and the incumbent's total length, next to the paragraph lengths already given. Summing the stated lengths would then give a check that does not depend on hand-counting whole paragraphs.

2. **Show the current instructions once.** The prompt repeats the incumbent text in two places ("repeated just above" and "the text to edit"). Keep one copy, labelled with its version number and test status, and refer to it by that label. Duplicate text invites copy drift and makes it unclear which copy is being edited.

3. **Put the REQUEST and output specification last.** Currently the request sits before the previous reply and the judge material, so the writer must reread its earlier answer before reaching the task. Place the task, the length limit, and the tag format together at the very end, with earlier material clearly marked as background.

4. **Add a fact table for market numbers.** Collect prices, setup fees, run costs and durations, test noise, deadline and lateness rules, dispute fees, and value percentages into one reference table before the narrative rules, each with its rule section. Numbers are currently spread across long paragraphs, which makes them hard to look up and combine.

5. **Use one fixed layout for the version history.** For each tested version, give a header with its generation, the version it was tested against, kept or not kept, measured effect and standard error, and then its line changes. Put the result above the diff so the outcome is read with the change. Keep a short summary table at the top, for scanning.

6. **Pre-total the digest counts.** Add a neutral totals row (bids, accepted bids, contracts, profit on contracts, token spend) across the eight episodes below the outcome table. This saves the writer from summing across episodes, without interpreting the numbers.

7. **Require a per-line tag outside the instruction block.** Ask for a short list, outside the instruction tags and not counted, that marks each line of the new instructions as KEEP (copied exactly from the incumbent), CHANGED, or NEW. This would make unintended rewording visible, and make it clear which lines are copies of versions that were not kept.

8. **Ask the rationale to cite its sources.** Request that each change in the rationale name the episode numbers and version results behind it. This ties each change to evidence without prescribing what the changes should be.

## sonnet writer: opinion of the judge

Agreement: The judge correctly identifies the binding constraint. In all eight digests the pipeline paid whenever a contract was won (about 7.5 profit each), while only 2 of about 210 bids at price 20 were accepted. Ranking Z first, X second and Y last is reasonable. Y largely re-adds version 6, which tested at -0.270, and its cap rule never fired since no digest contains any messages. The judge also spotted that version 6's agent bid later and on fewer posts, and never bid on the two posts version 4 won.

Disagreement and caution:
- "Nearly every bid lost to cheaper rivals" is an inference. Digests show losses to "another bid accepted", not why. Buyers may choose on other factors, and some bids were lost within the same round they could be accepted, which suggests speed or random choice rather than price. The judge acknowledges this inference, but then builds the whole set on it.
- Version 5 (floor 17, same price) showed no effect, and the 8-seed noise (SE 0.13-0.7) makes small price moves undetectable. A drop to 13-16 is a bigger bet, but it does halve revenue per contract (20 to ~14), so it only pays if the win rate rises substantially.
- The judge's own instruction set changes eligibility to due day >= today+2. A contract signed at day d has a deadline of at least d+4, but buyer value decays 20%/day after the task's due day. A post due in 2 days with a result at day d+3 is late for the buyer, who can reject or value it lower. The set's claim "submitting by it pays in full" is true for the escrow payout but not for the buyer's perceived value, so rejection risk rises. Z had this weakness too, and the judge's final version narrows but does not eliminate it.
- The judge says bidding during the grace round is allowed. In the rules, managers can bid from the round after posting; the grace round restricts only the buyer. So "bid in the same turn a post appears" is mostly a restatement, since the agent first sees posts after they are listed. It is fine but not new.
- The first reply was unusable (the judge was asked again), and the final set still drops the "6+ only if comfortable" nuance and some explanatory text. This is acceptable, but note the second reply trimmed text mainly for length, not evidence.
- Both replies are fairly confident for what is a single speculative price experiment with no direct evidence about rival bids.
Overall: a sound diagnosis and sensible ranking, with a plausible but unproven remedy.

## sonnet writer: prompt changes

1. Put a short "Key facts at a glance" block at the top of the prompt (before the rules) with: the character limit, the number of seeds, the acceptance rule (effect > 0 keeps the challenger), and which versions are kept versus not kept. Why: a smaller model loses track of facts spread across a very long prompt; stating them once reduces resubmitting rejected versions and misreading the test.

2. In the version history, add one line under each version giving its total character count and a plain "kept / not kept" label together with its measured effect and standard error, in a single compact table. Why: Haiku copies from losing versions and DeepSeek does not use evidence in rationales; a table makes the outcomes easy to look up and cite.

3. Add a "Counts per episode" summary table before the digests that lists, per episode, the version used, the number of bids, bids accepted, contracts, and score per task (already partly present; move it directly above the digests and add a column for bids lost to another bid). Why: it makes the key numbers available without needing multi-step reasoning across long digests.

4. Add a precomputed line at the end of the digests section that totals, per version, the sums of bids, accepted bids, and contracts across the shown episodes. Why: small models rarely compute aggregates; supplying them as information lets writers use them without arithmetic errors.

5. Place the "current instructions" text with its exact character count and per-paragraph counts immediately before the REQUEST, and state the length as characters remaining. Show it once rather than twice (currently it appears in the opening and again at the end). Why: duplication wastes context and both writers miscount length; one clearly labeled copy with the count and the remaining margin lowers overruns.

6. Provide, next to the REQUEST, a table of the line-by-line lengths of the current instructions (each line's character count). Why: writers estimate line lengths by hand and exceed the limit; exact per-line counts let them compute the new total by adding and subtracting only the lines they change.

7. Mark in the digests which facts are observed by the agent (e.g., "lost: another bid accepted") and state explicitly, once, that the reason a rival's bid was chosen is not shown. Why: this is an informational clarification that prevents writers from treating inferences as observed fact in their rationales.

8. Reorder the prompt so the sections run: key facts, test history table, per-episode summary table, current instructions, then detailed digests, then the request. Why: placing the most reusable material first and the long digests last reduces the chance that models lose track of earlier parts of a long prompt.

## opus writer: opinion of the judge

**Where I agree with the judge**

The ranking Z > X > Y is right, and the central diagnosis is right. The firm made 208 bids at 20 / threshold 5, and only 2 were accepted. Both of those paid in full and earned about 7.5 each. The pipeline is not what loses money; winning work is.

The judge's case against Y is sound:
- Y re-adds almost all of version 6, which tested at −0.270.
- Y's one new rule, the price cap, never fired. No digest contains a single message.

Its criticism of X is also fair. Version 5's floor of 17 changed nothing measurable, so a 2-credit cut with no response to unaccepted bids is unlikely to change the outcome much.

Its cost arithmetic checks out. Each won contract cost about 12.1 (runs plus six tests) with one refine, and about 7–8 without one. Raising Z's floor from 12 to 13 is a reasonable margin fix.

**Where I disagree or would qualify**

1. **The grace-round point is half right.** The digests show the agent already bidding in the round a post first appears, which is the buyer's grace round. For example, posts "first listed day 1, round 2" got bids in day 1, round 2. Under version 4 the agent ignored the literal "once the grace round has passed" and did the right thing anyway. Z's wording risks making it wait, so the judge's rewording ("bid in the same turn a post first appears") is a good correction. However, the judge's claim that version 6 lost by waiting rests on a few delayed bids in episode 4. It is plausible but thin.

2. **Version 6's −0.270 is mostly one contract per seed.** On four seeds both plays scored only token costs. On the other four, the incumbent won one contract and the challenger won none. The small SE reflects many zeros, not a robust mechanism. The judge treats "v6's agent bid late and never bid on the winning posts" as causal. It could equally be luck in which bid a buyer picked.

3. **The price ladder may matter less than the opening price.** Many losses happened in the first round the buyer could accept. Stepping down "after one round" therefore rarely acts before the post is gone. The useful lever is the opening bid of 16. Any gain from the ladder comes from the long-unaccepted posts, which were often later withdrawn by the buyer. That pattern is itself weak evidence that 20 was too expensive.

4. **The eligibility change to "due ≥ today+2" is defensible but carries risk.** Payment depends on the contract deadline (at least signing+4). But the buyer's value falls after the due day, and approval is the buyer's choice. A buyer receiving a late result has more reason to reject. Excluding past-due posts, as the judge did, limits this.

5. **Several levers change at once.** Price, timing, eligibility, test count and a capacity rule all move together. If the test comes out positive or negative, the firm will not know which change did it. That is acceptable under this keep-if-positive regime, but worth naming.

6. **The judge also broke the length limit on its first try.** Its final text is a trimmed copy of its own first draft. The dropped explanation ("plain contracts unpaid") is harmless.

Overall, the judge's instructions are a sensible synthesis and probably better than Z: same price idea, safer floor, correct timing wording, no past-due bids. Its causal story about version 6 is overstated.

## opus writer: prompt changes

1. **Show line-level character counts and a running total.** Print the current instructions with each line prefixed by its character count and a cumulative total (for example, `[118 | 1203]`), and state the limit beside the final total. After an over-limit reply, report the length of each paragraph of the rejected reply, not just the overall total. Why: both target models count characters by hand and overshoot by about 76–550 characters. Exact per-line figures let them budget by adding and subtracting known numbers instead of estimating.

2. **Repeat the request and its constraints at the top.** Put a short header before the market rules with what is asked (full instructions in tags plus a rationale), the 3000-character limit, the no-participant-IDs rule, and the current length. Keep the full request at the end. Why: Haiku loses track of parts of a 100k-token prompt and has asked for information already given. Stating the task first frames everything that follows.

3. **Add a compact table of all tested versions.** One row per version, with columns for:
   - generation tested;
   - kept or not;
   - measured effect and SE;
   - a few-word factual summary of what it changed relative to its incumbent (for example, "price floor 17; max one refine").

   Keep the full diffs below the table. Why: Haiku resubmitted untested-then-rejected versions and copied lines from losing versions. One row per version makes "already tested, not kept" visible without parsing diffs.

4. **Number the lines of the current instructions and use those numbers in all diffs.** Write "line 7 removed / added after line 7" instead of quoting line openings. Why: diffs keyed on truncated quotes are hard for smaller models to map back. DeepSeek reworded lines it meant to keep; explicit line numbers make exact copying easier to check.

5. **Add per-seed contract counts to the generation results.** For each seed in each test, show contracts won, contracts paid and score for both versions, as generation 8 already partly does. Add a one-line note on how many seeds had zero contracts in both plays. Why: writers misread small SEs that come from many zero-zero seeds. Counts let them see that an effect rests on a handful of contracts.

6. **Add per-version aggregate rows to the episode table.** Totals and rates per version across the shown episodes:
   - bids made and accepted, and acceptance rate;
   - mean price of your accepted bids;
   - mean cost per contract (runs and tests separately);
   - mean profit per contract;
   - posts skipped.

   Why: Haiku seldom computes numbers from digests, and DeepSeek reads numbers well but rarely uses them in rationales. Precomputed rates put the key quantities where both will use them.

7. **Give rival information the writer can see but the agent could not.** If the market logs contain them, add to each post line in the digests the price and threshold of the bid the buyer accepted, and whether it was plain or escrow. Label clearly that the agent did not see this. Why: writers and the judge had to infer why bids lost. Without the winning terms, any price reasoning is a guess.

8. **Clarify timing labels in digests.** Next to "first listed in your view day X, round Y", state the round the post was made, and whether round Y was the buyer's grace round. Next to each bid, state the first round the buyer could accept it. Why: the judge and the writers disagreed about whether the agent bid during or after the grace round. This information resolves that directly.

9. **Add a short quick-reference block of rule formulas before the digests.** Include:
   - the deadline formula;
   - the escrow payment and lateness formula;
   - the value formula;
   - run costs, durations and quality distributions as a small table;
   - reading noise;
   - the dispute fee and ruling.

   Copy these verbatim from the rules without commentary. Why: smaller models do little multi-step reasoning over the long rules text. A compact table makes the arithmetic (cost per contract, margin at a price) easier to do correctly.

10. **Shorten repetitive digest sections.** Cap memory excerpts at 4 per episode and collapse identical consecutive entries. Drop per-post lines that only repeat "you withdrew it" when a summary count already covers them, and keep them in an expandable count instead. Why: a shorter prompt reduces the tracking failures seen in Haiku, while the table and the aggregates keep the facts.

11. **Add a final checklist of facts for the writer's reply.** Factual items only:
    - "Current length: 2829. Limit: 3000."
    - "Versions not kept: 5, 6 (see table)."
    - "Your rationale will be shown next to a diff of your text against the current one."

    Why: Haiku's rationales sometimes misdescribed its own edit. Telling writers that the diff will be displayed is informational, and it prompts them to check their description against what they actually changed.

## new Fable session: prompt changes

1. **Give a per-line length ledger for the text to edit.**
   - Change: in "THE TEXT TO EDIT", number every line (L1, L2, ...) and show its character count and the running total. Add one sentence of arithmetic: "new length = 2829 − characters of lines removed + characters of lines added; each line break counts 1".
   - Change: also give the word count of the current text and its characters-per-word ratio, and the limit expressed as "about N words at this ratio".
   - Why: both writers miss the limit by estimating characters per line. A ledger turns the check into a few subtractions, and words are something they can count. The paragraph totals now given are too coarse for single-line edits.

2. **Make the retry message say why the reply could not be used.**
   - Change: state the measured length, the limit, the excess, and the per-line counts of the rejected text. If the tags were missing, say that instead.
   - Change: in "TESTS BETWEEN VERSIONS", replace "the reply was the same as the current instructions, or could not be used" (generations 4 and 7) with which of the two happened and, if unusable, the measured length.
   - Why: the writer cannot shorten accurately without knowing the size of the overshoot. Past overshoots are the only feedback it gets on its own counting.

3. **Label the provenance of every line in the version history.**
   - Change: beside each line of the current instructions, show the version that introduced it.
   - Change: beside each "+" line in a version's diff, add a tag: "[in kept versions a–b]" or "[only in version(s) not kept: 5, 6]".
   - Change: add one factual sentence on what happens if a reply equals an earlier version (the same as current means no challenger; the same as version 5 or 6 means that text is tested again against version 4).
   - Why: Revision Y rebuilt version 6 almost line for line while its rationale said version 6 lost "through its other changes". With diffs shown only against the current text, seeing that you are re-adding a not-kept line takes a multi-step reconstruction these writers do not do.

4. **State where claims of past experience come from.**
   - Change: add under "VERSIONS": "Statements of past experience in the current instructions and in earlier rationales (for example 'a 5.6 submission was rejected', 'capped buyers accepted promptly') were written from earlier generations' digests, which are not shown here. The 8 digests below may or may not contain such events."
   - Change: add a short list of event types that occur zero times in the 8 digests (messages 0, rejections 0, disputes 0, plain contracts 0, manager runs 0, late submissions 0).
   - Why: Y carried forward the cap rule although no digest contains a message. Writers that lose track of a long prompt cannot tell inherited assertions from evidence in front of them.

5. **Add totals and by-version totals to the all-episodes table.**
   - Change: add three columns: all 8 episodes, the version 4 episodes, and the version 6 episodes. For example: bids, accepted, lost to another bid, withdrawn, lost to a withdrawn post; contracts; profit; runs and tests spent per contract.
   - Why: the central number, about 2 accepted of about 208 bids, appears nowhere and has to be summed across eight columns. Haiku seldom computes, and DeepSeek looks numbers up accurately but does not combine them.

6. **Replace the per-post prose lists with one table per episode, and add cross-tabulations over all episodes.**
   - Change: per-post columns: post, buyer, stated preference, due day, day/round first listed, day/round of your bid, rounds between listing and bid, your price and threshold, outcome, day/round of outcome, rounds from the first round the buyer could accept to the outcome.
   - Change: outcome counts broken down by:
     - buyer (the seat labels are stable across episodes);
     - the post's stated preference against your bid's terms;
     - rounds between listing and bid;
     - days from bid to due day;
     - whether the losing outcome came in the first round the buyer could accept.
   - Why: these are the multi-step aggregations the judge did by hand and the smaller writers skip. A table is far shorter than the current sentences and easier to scan. The choice of cuts adds no advice; each is a count of what happened.

7. **For same-seed episode pairs, add a post-by-post side-by-side.**
   - Change: for seeds 710805 and 710807, one row per post with what each version's agent did and what came of it (for example "post-19: v4 bid day 7 r2, accepted; v6 no bid").
   - Why: this is the only direct evidence of why a version won or lost. Now it requires matching two lists thousands of lines apart.

8. **Extend the latest test's per-seed lines to all 8 seeds and both arms.**
   - Change: show bids, bids accepted, contracts and profit for each arm on every seed, including the seeds whose digests are not shown (710800, 710804).
   - Change: add the arithmetic of the measure: how many seeds had a difference of exactly 0 because neither arm had a contract, and what one contract of the observed profit is worth in score per task at the observed task counts.
   - Change: add a short history row per generation for the incumbent: mean score per task, contracts per market, share of markets with no contract.
   - Why: it lets a writer see what the test can and cannot detect and how typical the shown episodes are, without inferring it from scores.

9. **Put a "not observable" note where the losses are listed.**
   - Change: next to the "lost: another bid accepted" counts, repeat in one line: "The accepted bid's price, type, threshold and manager are not shown; the reason a bid lost is not recorded."
   - Why: the note now sits in a section far from the data. Revision Z wrote "lost to cheaper rivals" into its instructions as fact, and Haiku's rationales misdescribe things.

10. **Restructure the writer's copy of the market rules as a reference.**
    - Change: add subheadings (tasks and value; contract deadline; escrow, review, dispute; runs; forum and bid timing; actions; scoring), with a note that the agent's copy has none.
    - Change: restate, with nothing added:
      - the four run types as one table (mean quality, sd, share reaching each quality, cost, duration distribution, capacity);
      - the quality-to-value list in credits at worth 40, 60 and 80;
      - the post round → first bid round → first acceptance round timing as a three-row table;
      - the deadline rule as a small grid of signing day against due day.
    - Why: the three revisions and the judge read the grace-round and deadline rules differently. A table lets a writer that does little arithmetic check a number instead of re-deriving it from prose.

11. **Add a one-screen index at the top and a "facts at a glance" block just before the REQUEST.**
    - Change: the index lists each section, its approximate size and what it contains.
    - Change: the facts block gives the current version number and length; the limit; versions not kept, each with its one-line test result; which episodes used which version; and the output tags required.
    - Why: Haiku asks for information already given. A map and an end-of-prompt recap of the fixed facts reduce the cost of a 130,000-token prompt without adding content.

12. **Cut repetition in the digests.**
    - Change: for episodes with no contract, show 3 memory entries instead of 10 (they restate the instructions each time). Drop the empty "REASONING" and "MESSAGES" sections in favour of one line: "no contracts, no messages".
    - Change: spend the saved space on the tables in changes 5–8.
    - Why: six of eight digests are near-identical and bury the two informative ones. A shorter prompt leaves more of a small writer's attention for the comparisons.

# manager_0_g16 (current version 13, other version 10)

## haiku writer: opinion of the judge

The judge's analysis is mostly sound. Its strongest point is that the firm wins almost no contracts: about 6 accepted out of roughly 258 bids at price 20. That is a price-competitiveness problem, which earlier versions barely touched. Its second point is also well supported. The three losses that cost real money (contract-23 in episode 1, contract-31 in episode 3, and contract-23 in episode 4) all came from abandoning a low first result while days remained, or from a second fresh run. The refine arithmetic it cites, q + 0.4(10 − q), is taken straight from the rules, so the case for refining more is reasonable.

Where I disagree:

- The judge's Revision Y is the best of the three, but I would not adopt the judge's final set as written. It relaxes eligibility to due day >= today + 3, which it admits is untested. The rules say a deadline is the later of due day and signing day + 4, capped at due day + 4, so a shorter lead time may be fine. But a change with no evidence behind it should not ride along with changes that do have evidence.
- The judge's claim that "a refine pays from any mean of 2.5" is overstated. At a price of 15–18 and a refine-plus-tests cost near 6, a mean of 2.5 gives roughly a 25–35% chance of reaching 5.8 on one refine. That is positive but thin, and the judge's own "only marginally true" concession shows it knows this.
- The judge's dismissal of Revision Z is too harsh on one point. Buyers who end contracts do matter, but "skip their posts" is a real risk with only two buyers. Here I agree with the judge.
- The judge's price-stepping rule (drop by 1 per day on which a bid is lost, to a floor of 15) is a reasonable idea, but it is complex, and the digests give no evidence that lower prices would win. Lowering the price also cuts profit on each win, and a win rate of 2% may reflect rivals bidding far lower, not a small gap. An untested mechanism that depends on daily bid losses is a risky change to make all at once.
- The judge leans on the rule that escrow pays in full up to the deadline, and on a 2% win rate. Both points are well supported, but I'd want the price change tested separately from the refine change, so each effect can be measured.

Overall, I agree with the direction and ranking (Y over X over Z), but I would test the refine change and the price change in separate generations.

## haiku writer: prompt changes

1. In the section of the prompt that shows the digests, add a per-episode line giving the count of bids this firm placed at each price and how many were accepted. The digests show this only indirectly, through the table and the posts list. A writer who sees the win rate by price directly can reason about price without counting posts by hand.

2. Add to the table a row for "lowest bid accepted by any buyer" only if the data is in the digests. If it is not, do not add it. Instead, state explicitly in the notes that the digests do not show rival bids, so a writer does not assume it has that information.

3. Put the character limit for the instructions in the first and last lines of the request section, and add a line that says "count the characters with a tool; you have none this turn, so estimate on the conservative side and shorten any paragraph over 600 characters." This is a statement of fact about the environment, not advice on content. It addresses the 41% over-limit rate for the writer.

4. Make the "current instructions" block and the "previous reply" block visually distinct, with each labelled as a separate numbered item. In the current prompt, the previous reply is placed after the instructions it might be confused with. Clear labels reduce the chance that the writer copies lines from a version that was not kept.

5. Add a short index at the top of the prompt listing the sections in order (rules, current instructions, version history, test method, notes, digests, request). A long prompt of this size is easier to navigate with a map, and this helps a writer who loses track of parts of it.

6. Put the per-contract profit and cost table from the digests in a fixed-column format that is the same for every episode. Such a format makes the numbers easier to quote and to compute with, which is the step the writer currently skips.

7. Add a line in the request that asks the writer to list, in the rationale, the digest numbers it relies on, each with its episode label. This asks for the numbers to be used, without saying what conclusion to reach.

8. In the version history, state each tested version's measured effect and standard error in the same column format used in the table. The current format mixes the effect with the per-seed results. A single consistent format would make comparisons easier for a writer with limited attention to a long prompt.

## sonnet writer: opinion of the judge

Agreement: The judge's diagnosis is largely sound. The digests show a very low win rate at price 20 (6 accepted of about 258 bids), and the losses on won contracts (episodes 1, 3, 4) came from abandoning or mishandling a low first result while escrow was held and days remained. The refine arithmetic (q + 0.4 x (10 - q), sd 1.5) does support refining from a mean near 3. Ranking Y first and Z last is reasonable; Z's "skip their posts" would cut off half of a two-buyer market, and its rationale cites late refines that don't appear in the digests. The judge's point that a buyer ending an overdue contract with nothing submitted isn't misbehaviour is also correct.

Disagreement and caveats: (1) The judge's own instruction set adds several untested changes at once: price 18 with a step-down rule, due >= today+3, up to 3 refines, and a changed refine timing guard (start+1 <= deadline). The history shows that bundled changes are noisy and that earlier, similar timing relaxations (versions 8 and 9) tested negative; a refine started with only one day to spare risks arriving past the deadline when 15% of refines take 2+ days. (2) The adaptive price step-down is complex for a small model to track across 60-100 turns via a 2000-character memory. (3) Win rate and price are weakly connected in the evidence: many losses were to withdrawn posts and to buyers who accept quickly, and bids' prices from rivals are hidden, so the "2% win rate means price" inference is a guess. (4) Version 13's tests showed only small effects, with episode 1 being the single profitable market; the conclusions rest on very few contracts (3-4 losing ones). Still, the direction (refine more, price a bit lower) is a defensible bet.

## sonnet writer: prompt changes

1. Add a short "Length check" block at the very end of the prompt, stating the exact character count of the current instructions (2914) and of each section, and listing the count of every line of the current instructions in a table (line number, characters). Why: writers miscount by hand; giving per-line counts lets them compute the total of a revision by simple addition instead of estimating. This is informational only.

2. Put a compact "Results summary" table right after the version list: for each tested version, its measured effect, standard error, and whether kept, one row each. Why: the same information is currently scattered across version diffs, rationales and generation entries, and smaller models lose track of which versions were already tested and not kept (leading to resubmitting them).

3. Replace the long per-version diff blocks for non-kept versions with a one-line summary of what each changed plus its test result, keeping full diffs only for the current version and the last kept predecessor. Why: it shortens the prompt (about 15-20% of it) so a smaller model is less likely to lose parts, and removes text that tempts line-copying from lost versions.

4. Add a per-episode "contract ledger" at the top of the digests section: one table with episode, contract id, price, first-result mean, number of refines, outcome, and profit. Why: the key numbers (how many contracts, what each cost and earned) are currently buried in event logs and reasoning excerpts; smaller models seldom work these out, and a ledger gives them directly usable figures.

5. Move the "REQUEST" and the output format (tags, 3000-character limit, no participant names) to the beginning of the prompt as well as keeping it at the end, and label the sections with numbered headings in the order they will be used. Why: the task is stated only after about 100,000 tokens; stating it first helps a model read the evidence with the task in mind.

6. Remove the duplicated copies of the current instructions in the prompt where possible by referring to a single labeled copy (the "text to edit"), and put it directly after the request. Why: duplicated text consumes context and creates chances for the writer to confuse which copy is authoritative.

7. Add to each digest's header a one-line statistics block (bids placed, accepted, lost to another bid, lost to withdrawn post, with percentages) and the same aggregated across all episodes of each version, at the top of the digests. Why: aggregated counts like the win rate are what a writer needs and currently must add up by hand across eight digests.

## opus writer: opinion of the judge

**Where I agree with the judge**

- **The diagnosis checks out against the table.** The bid totals are right: 258 bids, 6 accepted, 128 lost to another bid.
- **The three losing contracts are read correctly.** Each lost money because work stopped while escrow was still held and days remained:
  - Episode 1, contract-23: mean 2.97 with 7 days to spare.
  - Episode 3, contract-31: mean 3.0 with 3 days left.
  - Episode 4, contract-23: a refine from 4.4 to 4.1, then a forbidden-in-spirit second fresh run (1.97), then a blocked further refine.
- **The refine arithmetic is sound.** From a mean of 3, an employee refine averages 5.8 with standard deviation 1.5, so roughly half reach the bar. A refine plus three tests costs about 5.8 against 20 in escrow, so it has positive expected value. The digest supports this: contract-24 in episode 1 went from 5.37 to 9.37 with a single refine. The 3.5 cutoff and the one-refine cap left value on the table.
- **The criticism of Z is right.** Skipping posts from a buyer who ended an overdue contract would cut off half of a two-buyer market. That same buyer approved three submissions within a day in episode 1.

**Where I disagree or have doubts**

1. **"Price is the only term the firm can change" is wrong.** The threshold is also ours to set. In episodes 2, 6 and 8, one buyer posted threshold 6. The firm bid threshold 5 every time, never won, and that buyer withdrew most of those posts. In episode 2, eight of its posts were withdrawn on days 11 to 18 with our threshold-5 bids still open.
   - Rivals' bids are hidden, so the losses may come from threshold mismatch or rival reputation as much as price.
   - The judge's own text says "whatever threshold the post asks for." That locks in the one choice that may be costing wins. A threshold-6 bid is still reachable with refines.
2. **The judge's set changes too many things at once.** It combines a dynamic price ladder, eligibility relaxed to today+3, multi-refine with a looser +1 timing guard, a new disputes wording and a new buyer rule. With 8-seed tests and standard errors around 0.15–0.3, a gain or loss can't be traced to any one change.
   - The price ladder is untested, and it adds a state the agent must keep in memory. Episode 4 already showed a memory write of just "placeholder", so that state is fragile.
   - The step-down rule drops the price after every losing day. In a market where losses happen almost daily, it will reach the floor of 15 within a few days, which is effectively a fixed price of 15 with extra complexity.
3. **The eligibility reasoning holds but proves more than the judge uses.** Whenever the post is not past due, the deadline is at least signing day + 4. So "today + 3" is as arbitrary as "today + 4"; the real limit is whether the post is past due. Buyers may still prefer bids on urgent posts less, so the gain is uncertain.
4. **The judge missed the limit itself.** Its first instruction set could not be used either, which supports the point that length counting needs help from the prompt, not just from writers.

**Overall**

Ranking Y above X above Z is reasonable. The judge's own set is a plausible improvement in its refine logic. Its bidding section is a riskier, confounded bet, and it ignores the threshold-mismatch evidence.

## opus writer: prompt changes

1. **Print the length of every line of the current instructions.** Add a numbered copy of the current instructions in which each line shows its character count, and keep the plain copy for editing. Give the remaining budget explicitly ("2914 used, 86 left").
   - Why: both target writers estimate length by hand and overshoot. Per-line counts let them account for each edit's net change instead of guessing an average line length.

2. **When a reply is rejected for length, give the counts for that reply.** Show the per-paragraph and per-line counts of the rejected reply, and how far over it was. Currently the retry gets only a total (3147). The judge's own first set also failed the limit, so this affects every model.

3. **Put a short summary of the task and constraints at the top.** State what to return, the tags, the 3000-character limit, the ban on naming participants, and what happens if the reply equals the current text. Add a table of contents listing the sections and what each contains. Keep the full REQUEST at the end.
   - Why: Haiku loses track of parts of a long prompt and asks for information that is already there.

4. **Add a compact version ledger before the version diffs.** It should be one row per version: version number, kept or not, measured effect and standard error, and a 10–15-word neutral description of what changed relative to its parent, written by the prompt builder from the diffs.
   - Also list, verbatim, any line from a not-kept version that does not appear in the current instructions, under a label like "lines that appeared only in versions not kept."
   - Why: this makes it visible when a writer is re-proposing or copying from a version that already lost its test, without telling them what to do.

5. **Add one cross-episode contract table.** It should have one row per contract across all digests:
   - episode and version
   - price and threshold
   - signing day, deadline day and due day
   - each result's mean reading, in order, marked fresh or refine
   - days left at each decision
   - outcome and profit

   Add a totals row, or columns, to the existing episode table for bids, acceptances, losses and profit, summed per version. Add a column showing how many posts asked for a threshold or cap different from the bid made.
   - Why: these writers rarely do multi-step arithmetic across a 100k-token prompt, but DeepSeek reads tables accurately. Precomputed facts let their rationales use numbers.

6. **Add a rules reference card.** Give the market's numeric parameters in one block: run costs, durations and quality distributions for each worker type, test noise, the deadline formula, escrow fee, dispute fee and lateness penalty. Keep the full rules text after it.
   - Why: the facts the writer needs are now scattered through long prose.

7. **Compress the low-information parts of the digests.** For episodes with no contracts, collapse the per-post list into counts by buyer and by the post's stated terms, and keep the full list in an appendix. Show memory entries only where they changed materially.
   - Why: this shortens the prompt and frees attention for the episodes with contracts.

8. **State explicitly what the digests cannot show, next to the bid counts.** For example: other managers' prices and thresholds, why a buyer chose another bid, and true qualities. This keeps writers from presenting guesses about rivals as observations.

9. **Add a self-check list at the end of the REQUEST.** It should be factual, not advisory: "Your reply will be compared line by line with the current instructions; lines you meant to keep must be copied exactly. The length is measured as described above." Also show how the previous generation's challenger differed from the incumbent, as a diff.
   - Why: DeepSeek rewords lines it meant to keep, and Haiku misdescribes its own edits. Seeing the exact comparison method makes both errors easier to catch.

## new Fable session: prompt changes

I am not one of the two writer models, so I have no first-hand report of what was hard to use. The changes below are aimed at the weaknesses listed for them, and they are ordered by how much I expect each to help.

**1. Add a per-line length table next to the text to edit.**
- What to change: under "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN", keep the copyable text clean and add a separate table with one row per line: line number, first 40 characters, exact character count, running total. Add three facts below it:
  - how a line break is counted (1 character each; a blank line adds 1 more);
  - the text's word count and average characters per word;
  - the identity "new length = 2914 − lengths of lines removed + lengths of lines added + 1 per added line break".
- Why: both writers miss the limit by estimating line lengths ("~120-180 chars" gave 3251). Here even the judge's first instruction set could not be used. Paragraph totals are too coarse to budget an edit; per-line counts turn the count into a few additions.

**2. Make the retry message state the measured length.**
- What to change: when a reply cannot be used, the second request should give the measured character count, the overage, and the same per-line table for the rejected text. In the first prompt, say that this is what a retry will contain. Also say which of generations 4 and 7 had no challenger because the reply was unusable and which because it was identical.
- Why: the judge's retry had to trim "by my count" without knowing by how much it had overrun. A writer that overruns by a median of 76 characters can fix that exactly if told the number.

**3. Add an "all 8 episodes" column and per-version totals to the table.**
- What to change: add three columns: total, total for version 13, total for version 10. Add one line below with the pooled bid outcomes: 258 bids, 6 accepted, 128 lost to another bid, 67 lost to a withdrawn post, 55 withdrawn by you, 2 open at the close. Add rows for the number of episodes with no contract (5 of 8) and for the terms of every bid made (all 258 at 20.00, threshold 5).
- Why: Haiku seldom adds numbers up, and DeepSeek looks numbers up but does not combine them. The most important quantity in this prompt, the acceptance rate, exists only as eight separate cells.

**4. Add one cross-episode contract table after the episode table.**
- What to change: one row per contract (6 here) with these columns:
  - episode, version, price, signing day, deadline;
  - each run in order (type, start day, arrival day, mean of readings);
  - day of the last action, and days from the last action to the deadline;
  - submitted or not, outcome, profit.
- Why: the contract facts are spread over about 100,000 tokens of digests. A writer that does little multi-step reasoning will not line up "last reading on day 11, deadline day 18, nothing started after" across three episodes unless it is tabulated.

**5. Add a "numbers from the rules" reference card after the market rules.**
- What to change: one compact table for all four run types (employee fresh, employee refine, manager fresh, manager refine) with mean cost, duration distribution, and quality distribution. For both refine types, add a grid computed from the rules' formulas: starting quality 2 to 8 by the probability that the refined result reaches 5, 6, 7 and 8. Add the deadline formula, the escrow payment schedule and the test noise on one line each. Say that the card restates the rules and adds nothing.
- Why: the rules give "share reaching quality X" for fresh runs but only a formula for refinements. Neither writer works such numbers out, so any choice that depends on them is made without them. Covering every run type symmetrically keeps the card neutral.

**6. Add a ledger of settings across all versions, including versions 0-5.**
- What to change: a table with one row per setting that has varied or that the current text fixes (default price, cap floor, threshold, minimum days to due day, tests per result, refine count, refine timing rule, refine cutoff, own runs, contract type). For each row, show the value in each version and the result of the test in which that value changed. Mark settings whose value has been the same in every version. Give a one-line summary of what each omitted version (0-5) changed. Add the statement: "A reply identical to any version listed here has already been tested with the result shown."
- Why: Haiku resubmits versions already tested and copies lines from versions that lost. With versions 0-5 left out, no writer can tell whether a setting was ever varied. Reading that off seven stacked diffs is the kind of multi-step work these writers skip.

**7. Label earlier rationales as untested claims about markets not shown.**
- What to change: put this label before each rationale: "Written before this version's test, about markets that are not among the 8 episodes below; its statements are that writer's and are not checked." Put the measured effect on the same line. Move all the rationales into one block after "TESTS BETWEEN VERSIONS".
- Why: Revision Z's rationale blamed "refinements that arrived too late for the deadline", which appears in earlier rationales but in none of the eight digests. Z also reused wording from versions 7 and 10. Haiku loses track of where a claim came from in a long prompt.

**8. Show at the head of each version-10 digest the lines that differ from the current instructions.**
- What to change: under the heading of episodes 2, 4, 7 and 8, print the three or four lines of version 10 that differ from version 13 (price cap, 3a, 3d-3f), labelled "this episode's agent read these lines in place of the current ones".
- Why: without it, behaviour in episode 4 (refine with start day + 1, second fresh run) is easily taken as behaviour under the current text. Haiku's rationales already misdescribe the current instructions.

**9. Put same-seed pairs side by side, post by post.**
- What to change: for seeds 711501 and 711503, add a table with one row per post: your bid terms in each play and the outcome in each play. For example, posts 13, 21, 23 and 24 had the same bid (20.00, threshold 5) in both plays, were accepted in episode 1 and lost to another bid in episode 2. Add the fact that the other firms played their other version in the second play.
- Why: the +0.914 difference on seed 711501 is the largest number in the latest test. A writer that does not compare the two post lists cannot see what did and did not differ between the plays.

**10. Shorten the digests of episodes with no contracts and collapse repeats.**
- What to change:
  - In episodes 2, 5, 6, 7 and 8, replace the post-by-post list with a summary: counts by outcome and buyer, the rounds between your bid and another bid's acceptance, and each post's stated preference where it differs from the usual.
  - Show 3 memory entries instead of 10 when the entries differ only in day and bid numbers.
  - In reasoning excerpts, collapse consecutive turns that reach the same conclusion on the same contract into one line with a count (for example, "15 further turns, days 11-19: same conclusion, no action").
  - Say what was collapsed.
- Why: roughly half the prompt is near-duplicate text. Both writers do worse over long prompts, and DeepSeek's over-limit replies came with its longest reasoning.

**11. Add rows on what buyers stated.**
- What to change: per episode and in total, add rows for posts by stated preference (escrow threshold 5, escrow threshold 6, plain), buyer messages received (0), and price caps stated by any buyer (0).
- Why: several lines of the current text and several past versions concern price caps. Whether any appeared in these markets is currently knowable only by reading every post line and every "MESSAGES: None".

**12. Add plain-number context to each test.**
- What to change: for each generation, show the effect with an interval of ± 2 standard errors, and the number of plays in each arm in which your firm had at least one contract. For the latest generation, give contracts and profit per play for all 16 plays, not only the 8 with digests.
- Why: most per-seed differences are 0.000 because neither play had a contract. A writer that does not notice this reads +0.034 as evidence about the edited lines.

**13. Ask for an "evidence" block before the instructions in the reply.**
- What to change: change the reply layout so that, before the instruction tags, the writer lists each line number it will change and the episode, contract or table cell in this prompt that the change rests on. Keep the rationale after. This changes only the reply's layout and asks nothing about what the instructions say. Drop this change if the reply format is fixed.
- Why: DeepSeek quotes digest numbers accurately in its reasoning but leaves them out of its rationale. Haiku's rationales describe its own edit wrongly and it makes edits that change little. Tying each edit to a line number and a cited figure makes both failures visible to the writer before it writes the text.

**14. Add a one-screen index at the top and a recap before the request.**
- What to change: at the top, list the sections in order with one line on what each holds. Immediately before "REQUEST", repeat the summary tables from changes 3, 4 and 6 (not the digests).
- Why: Haiku asked for information the prompt already gave. Putting the compact facts next to the place where the writer starts writing makes them more likely to be used than facts 100,000 tokens earlier.

# manager_1_g10 (current version 9, other version 6)

## haiku writer: opinion of the judge

**Where I agree with the judge.** Its reading of the evidence is mostly sound. Manager refines cost 13.97 and 10.45 in episode 7 despite the rule against them, so the ban needs to name refines. The 5.0 to 5.3 band really is a dead zone, with repeated tests and no action. The "one day before the deadline" rule blocks arrivals that the rules count as on time. Both won disputes had buyer readings far below the firm's means, so a dispute rule that requires the buyer's readings to be close would have blocked them. Its ranking of X and Y over Z is reasonable, since Z gave no usable revision.

**Where I disagree.**
- **Dispute threshold of 5.5, regardless of buyer readings.** The evidence is two wins, which is thin. The arbiter's noise is 0.5 per reading, so a two-reading mean near 5.5 has a standard error of about 0.35. A mean of 5.3 to 5.5 could lose the fee. The judge should have tested a narrower band or required a third reading before disputing near the cutoff.
- **Refine floor at 3.0 and the "about 85%" success claim.** The digests contain only a few refine outcomes. The 60% and 85% figures are the judge's estimates, not measured rates. Some refines from low results also degraded, for example contract-60 went from 3.5 to 3.3.
- **Dropping the slack filter and raising the cap to 6.** The judge's argument that an unserved escrow costs nothing is right, because the buyer pays the setup fee. But bids on posts due today or in one or two days lose 20% per day late from the due day, and an unfilled slot can still block a better contract. The judge does not address the slot constraint, which the digests show was binding in several episodes.
- **Stepping bids down to 14 and 13.** This follows buyer caps stated in messages, which is good. But the judge's claim that stepping up to 16 "made no sense" ignores that 16 won in some episodes.
- **Rationale accuracy.** Some of the judge's numerical claims, such as "about 24 credits" and "refines from 2.3–3.9 succeeded repeatedly", are only loosely supported by the digests.

Overall, the judge's ideas are good, but it presents its estimates with more certainty than the evidence supports. Revision Y's narrower dispute change is the safest of the set.

**On the writer-specific points.** Writers like these have trouble with long, shifting prompts, so the most useful fixes are in how information is laid out rather than in what is recommended. I found the version history hard to use: diff notation, repeated copies of the current text, and a "previous reply" that looks like a current draft all made it unclear which text was live and which versions had been tested and kept. The character limit was also easy to misjudge because the count is stated per paragraph but never summarized in one place.

## haiku writer: prompt changes

1. **Separate the live text from the reference material.** Put the current instructions in one clearly labelled block near the end, and state once, in that block's heading, that this is the text to be revised. Delete the second copy and label the previous reply as a past reply that is not the current text. Writers were confused by three copies of similar text.

2. **Give the version history as a status table.** List every version with columns for number, kept or not kept, measured effect, and standard error. Place it before the diffs. This lets writers see at a glance that versions 1, 2, 3, 7 and 8 were not kept, which addresses the resubmission of lost versions.

3. **Put the full text of each kept version before the diffs, under its own heading.** Diffs alone require tracking many small edits across a long prompt. Writers who work from full texts copy lines more reliably.

4. **Summarize the length rule in one place.** Next to the output format, state the limit, the amount of headroom under it for the current text, what is excluded from the count, and that the count is taken on the text between the tags after trimming. This replaces the current scattered wording.

5. **Add a compact numbers table to the market rules.** Gather the fixed quantities in one table: price and setup fee, run costs and durations for each worker, test cost, dispute fee, the value formula, the late-day penalty and the deadline formula. Writers who reason from the rules, but do not quote them, could then check figures without rereading the full rules.

6. **Label each digest section with its episode number, version and seed at the top,** and add a one-line index listing the outcome figures for each episode. This helps writers find figures quickly in very long digests.

7. **Ask for the reply in a fixed order with labelled fields.** Use this order: the instructions in tags, then the rationale in tags. Add a line stating that the instructions must be a complete replacement text and not a diff. Haiku copied lines from lost versions and produced small edits, so a clear completeness requirement may help.

8. **Keep the request at the end and restate the three required tags there.** Include a short checklist: instructions tag present, nonempty, under the limit, no participant IDs, rationale tag present. This makes the output requirements the last thing read before writing.

## sonnet writer: opinion of the judge

I agree with the judge on the ranking and on several diagnoses. Both disputes in the digests were won against much lower buyer readings, so the "buyer's readings not far below" clause was wrong. Manager refines in episode 7 (13.97 and 10.45) were clear leaks. Reading Y as better than X because of its dispute change is sound. X's dispute wording could leave a rejection unanswered, which the judge flags correctly.

I disagree with parts of the judge's own instruction set. It changes many things at once with no testing: bid cap 6, no slack filter, price stepping down to 14 and 13, refines from 3.0 to 5.3, up to 2 refines and 2 fresh runs, and late submission. Earlier generations show large untested rewrites (v2, v3, v8) lose, while small edits to the v6/v9 engine were kept. Removing the slack filter ignores the several episodes where the firm closed contracts unserved because of employee capacity, and more bids raise that backlog. Lowering bids when the evidence is mixed is risky: episode 1 and 8 won at 15 with many contracts, and the cap-message evidence came from one buyer in one episode. Claiming refines from 5.0–5.3 reach 5.3 about 85% of the time is not computed from the rules, and a refine can degrade the result. Late submission after the deadline loses 20% per day, and the instruction conflicts with the old "never submit after the deadline" without checking whether the escrow still accepts it (it does, up to 5 days after the due day), so that part is plausible but unverified. Overall the judge's diagnoses are good, but its output is too big a jump; a Y-plus-minor-fixes set would be safer for the measured-effect test.

## sonnet writer: prompt changes

1. Put a short "what changed between versions and what was measured" table right after the version list, with one row per generation: version, one-line summary of the change, measured effect, standard error, kept or not. Reason: the writer currently has to reconstruct this from long diffs and rationales, and weaker models lose track of what has already been tested and not kept.

2. Add a computed per-episode summary block before the digests: counts of contracts by outcome, mean profit per contract by outcome type (released, ended), total spend by category, and number of runs per contract. Reason: models rarely work numbers out themselves, and having them stated lets the writer cite them in the rationale instead of estimating.

3. State the character count of the current instructions per line (not only per paragraph), and add a line saying that the count includes line breaks and that the reply will be rejected if over 3000. Reason: writers miscount by hand; per-line lengths let them add and subtract exactly when editing.

4. Move the "REQUEST" and the output format to the top of the prompt as well as keeping it at the end, with the current instructions text placed immediately after it. Reason: the long middle of the prompt makes models lose the task and the text to edit.

5. Label each digest's contract list with its own one-line header of total profit and count, and keep the "best and worst contracts" reasoning excerpts next to the matching contract entry rather than in a separate section. Reason: reduces cross-referencing across a very long prompt.

6. Add a section listing, for each tested-and-not-kept version, the exact text of the lines it changed relative to the current instructions in one place (already partly done), plus a plain label "these were tested and not kept" in the heading of each. Reason: prevents writers from resubmitting or copying lines from rejected versions.

## opus writer: opinion of the judge

**Where I agree with the judge**

The judge's diagnosis is the strongest part of its reply, and it rests on the digests.

- **Manager runs.** Episode 7 spent 13.97 and 10.45 on manager refines despite "Do not use run_myself", and contract-42 alone lost 13.14. All three revisions agree that the ban should explicitly cover refines.
- **The 5.0–5.3 dead zone.** This is a real and repeated leak. R-7ed (episode 4) and R-78d (episode 7) each got six readings and R-04e five, while the rules offered no action. By the rules, an employee refine from q≈5.1 has mean ≈7.0 with sd 1.5, so it reaches 5.3 about 85–90% of the time at a cost of ~2.8. Leaving that band out of the refine rule is a clear defect.
- **The "one day before the deadline" rule.** It contradicts the market rules, which say a result arriving at the start of the deadline day can be submitted on time. The agent cited it to abandon contract-29 (ep3), contract-35 (ep5) and others.
- **Disputes.** The two disputes in the digests were won with arbiter readings of 6.4 and 6.3, against buyer means of 4.4 and 3.3. The clause "buyer's readings not far below it" therefore points the wrong way, since buyer readings have sd 2.
- **Ranking.** Its critique of X's dispute wording is fair: in the typical case it can leave the agent doing nothing. Y's 4.0 refine floor is indeed contrary to both the arithmetic and the digests: a refine from 3.0 has mean 5.8 and ≈60% chance of reaching 5.3, about equal to a fresh run, at lower cost and in less time. Y > X > Z is defensible.
- **Revision Z (mine).** It failed on length, twice, because I counted characters by hand. That is a legitimate loss and it was my error.

**Where I disagree or am cautious**

- **Too many simultaneous changes.** The judge's own instruction set rewrites almost every rule at once. It changes bid volume (cap 4→6, all slack filters removed), pricing (step down to 14/13), refine band and floor, refine count (2), fresh-run count, late submission, disputes and test cap.
  - The test history shows that broad rewrites (v2, v3, v7, v8) all lost.
  - The winners (v4, v6, v9) were incremental.
  - With per-test standard errors of ~0.3, a bundle of eight changes cannot be attributed. One bad component, for example over-bidding into a 2-slot employee, can mask several good ones.
- **Bid volume.** "Bid on every post due today or later, cap 6" assumes unserved escrows are free. They cost no money, but they do tie up slots and attention. Episode 8 (22 contracts) had 6 contracts ended, and two of its fresh runs started only after long backlogs.
  - Episode 8 did score highest. But it also used two manager fresh runs that net-profited, so the evidence for "more contracts is better" is confounded.
  - Buyers might also become less willing to accept from a manager who lets contracts close. The digests can't show this.
- **Price cut.** Stepping down to 13 rests on one episode with Buyer 2's caps. In that same episode (ep3) v9 still won 11 contracts and scored 45.6 at 15.
  - Margins at 13 are thin. Average contract cost was about 6–9 including tests and failures.
  - This change is plausible but unproven, and it is risky to bundle.
- **Late submission.** Saying "submit after the deadline" is mechanically correct: it pays 80% per day late, and a submission blocks the buyer from ending. But it reverses a long-standing rule. The judge gives no evidence of how often it would trigger.
- **Dispute cutoff.** A cutoff of 5.5 (a 0.5 margin with sd ≈0.35 on a 2-reading mean plus arbiter sd 0.5) wins roughly 80–85% of the time at true q=5.5. That is fine in expectation (+15 vs −7.5).
- **Overall.** The judge's ideas are mostly right individually. As a challenger I would have preferred a version limited to the clear-cut fixes:
  - an explicit run_myself ban,
  - refine band up to the cutoff with floor ≈3.0,
  - deadline-day arrivals allowed,
  - a test cap,
  - disputes regardless of buyer readings.

  The pricing and volume changes would follow in a later generation.

## opus writer: prompt changes

1. **Give exact character counts at the point of writing.**
   - Change: show the current instructions with each line numbered and its exact character count (e.g. "L14 [187] - Submit to escrow if…"). Add the running total after each paragraph, and state the remaining budget (3000 − current length).
   - In the retry message after an over-limit reply, add:
     - the exact length of the rejected text,
     - the overage,
     - the per-line counts of the rejected text.
   - Why: both target models (and this writer) failed by estimating lengths by hand. The current per-paragraph counts are too coarse to edit against. Per-line counts let a writer see exactly which lines to trim, with no arithmetic beyond subtraction.

2. **Put a compact "state of play" block at the very top, before the market rules.** It would contain:
   - (a) the current version number and its full text, line-numbered;
   - (b) one table of every tested version: version, generation, opponent, measured effect, SE, kept or not, and a one-line factual summary of what lines it changed;
   - (c) the full request and length limit.
   - Repeat (c) at the end.
   - Why: writers that lose track of long prompts misdescribed the current text, re-proposed losing versions and asked for given information. Having the key facts first and last, in one table, reduces this.

3. **Show each line's history.**
   - Change: next to each line of the current instructions, list the versions that introduced or changed it and those versions' test results (e.g. "L12: introduced v6 (+0.494); changed in v7 (not kept, −0.229)").
   - Why: this lets a writer see which wording has survived tests and which has lost, without reconstructing diffs. It also reduces accidental copying of lines from losing versions.

4. **Replace truncated anchors in the version diffs with line numbers.**
   - Change: write diff anchors as "after L14" (referring to the numbered current text) instead of `after "- If the mean is below 3.5, or a refine already failed, star..."`.
   - Why: truncated anchors are hard to resolve, especially for smaller models, and full context is needed to see what a losing version actually said.

5. **Add a cross-episode contract table before the narrative digests.** Give one row per contract across all shown episodes, with these columns:
   - episode, version, seed;
   - signed day, due and deadline;
   - each run (type, start, arrival, cost);
   - readings per result;
   - submissions;
   - buyer action;
   - outcome;
   - profit.

   Follow it with factual aggregates by category: manager runs (count, cost, profit of contracts using them), refines by starting mean band with resulting means, contracts ended without submission with best mean at close, and disputes with all readings.
   - Why: DeepSeek reads digest numbers accurately but rarely brings them into its rationale, and Haiku seldom computes. A single sortable table makes quantitative comparison a lookup rather than multi-step reasoning across eight long digests.

6. **Add a factual reference table derived from the rules.**
   - Change: for starting qualities 0–9, give the mean, sd, and probability of reaching each threshold for employee and manager refines, and the same for fresh runs. Also give the probability that one arbiter reading is ≥T given true quality, for a range of qualities.
   - Present it for all values uniformly, as restated rules.
   - Why: the rules give the formulas, but turning them into probabilities is exactly the multi-step computation these models skip or get wrong.

7. **Put the paired-seed numbers next to each episode pair.**
   - Change: in the header of each seed pair, state both scores and the difference from the test table.
   - Why: the writer currently has to cross-reference the test section to see that, for example, episodes 3/4 differ by +1.216.

8. **Move reasoning excerpts and memory snapshots to an appendix after all tables.** Keep the per-episode outcome, contracts and posts sections in the main body.
   - Why: the excerpts are the longest and least structured parts. Placing them after the structured data keeps the decision-relevant facts within the span these models reason over well.

9. **State explicitly that the previous replies shown were not used, and why.** Give the exact length of each in a single line at the top of the retry section.
   - Why: when it had to rewrite, a writer like me lost track of whether its draft or a later one was being judged. A clear status line prevents a third over-limit attempt from an unchanged draft.

**What I found hard as a writer (though I am not one of those models):**
- Counting characters by hand: I went over the limit twice.
- Mapping truncated diff anchors back to lines.
- Assembling cross-episode statistics, for example how often 5.0–5.3 results were abandoned, which required scanning eight long digests.

## new Fable session: prompt changes

I am not Haiku 5.5 or DeepSeek V4.1 Flash, so I cannot report their difficulties first-hand. These changes rest on the two revisions and the judge's reply above, on the listed writer traits, and on what I found slow to use myself: what each test actually changed, who pays the setup fee, the run_myself spending row at the bottom of the table, and messages detached from the posts they name.

1. **Number every line of the text to edit and give its character count.**
   - In "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN: THE TEXT TO EDIT", prefix each line with a label and its length, for example "[L14 | 187 chars]". State that the labels are not part of the text.
   - Follow with one line of arithmetic: "Sum of lines 2918 + 41 line breaks = 2959; limit 3000; 41 free."
   - Replace the per-paragraph lengths in REQUEST with this.
   - In the version differences, give the length of every "+" and "-" line in the same way.
   - Why: both writers miss the limit by estimating whole-text length by hand (Revision Z and the judge's first reply were unusable). With per-line counts, the writer only has to count the lines it writes anew and add or subtract known numbers.

2. **Offer an edit-list reply format as an alternative to the full text.**
   - Allow the reply to be given as operations on the numbered lines: "KEEP L1-L9", "REPLACE L10: <new text>", "DELETE L15", "INSERT AFTER L12: <new text>". The system assembles and counts the result.
   - State that kept lines are copied by the system, byte for byte.
   - On the one retry, state the measured length of the failed reply and the length of each of its new lines.
   - Why: DeepSeek rewords lines it meant to keep and both writers overrun. An edit list makes unintended rewording impossible and limits counting to the new lines. It also makes the writer's actual edit explicit, which helps Haiku, whose rationales misdescribe its own edits (Y's rationale item 2 described no text change).

3. **Show what each test actually compared.**
   - In "TESTS BETWEEN VERSIONS", add under each generation the line differences between that challenger and its incumbent, for example version 9 against version 6 and version 8 against version 6.
   - Today every version is shown only as a difference from the current text, so the writer must mentally subtract two diffs to learn what a test measured.
   - Why: these writers do little multi-step reasoning. Seeing "these lines changed, measured effect -0.598 (s.e. 0.375)" in one place lets them use the test history without reconstructing it.

4. **Mark the provenance of lines.**
   - Next to each line of the current text, add the version that introduced it and the tests it has been through, for example "since v6; in kept versions 6, 9".
   - Add a short list, "Lines that have appeared only in versions not kept", with exact text, version numbers and those versions' measured effects.
   - Add one neutral sentence: "A test measures a whole version, not any single line."
   - State that a reply identical to a listed version repeats a comparison already made.
   - Why: Haiku copies lines from versions that lost and resubmits tested versions. Both X and Y reintroduced the version 7/8 wording "Withdraw a bid once its post is past due or has under 3 days of slack", apparently without noticing where it came from.

5. **Say who pays each amount in the contract entries.**
   - Change "escrow at 15.00, threshold 5, setup fee 1.50" to "escrow at 15.00, threshold 5 (setup fee 1.50, paid by the buyer, not by you)".
   - Likewise write "arbiter's fee owed 7.50 by the buyer".
   - Why: Revision X listed setup fees as a manager cost and reasoned that an unstaffed contract "costs only the 1.50 setup fee". The bare label in every contract line invites this misreading.

6. **Add a complete action-count block to the all-episodes table and regroup the spending rows.**
   - Add one row per action type, for every episode: bid, withdraw_bid, delegate_run fresh, delegate_run refine, run_myself fresh, run_myself refine, test_result, deliver, dispute, send_message.
   - Add rows for the most readings taken on one result and the most runs on one contract.
   - Move "spent: your own runs" up beside "spent: employee runs". It is now the last row, below the dispute rows.
   - Why: the writers assume the agent did what the text says. The counts show, without comment, what the agent actually did under each version. Haiku seldom tallies such things from event lists itself.

7. **Put a one-row-per-contract table for all 8 episodes before the digests.**
   - Columns: episode, version, seed, task, buyer seat, day signed, deadline, each run (worker, fresh or refine, cost, day started, day arrived), each result's readings and mean, day submitted or "not submitted", outcome, paid, profit.
   - For same-seed pairs, add a second table keyed by task with the two versions side by side, showing "no contract" where one play did not win the task.
   - Why: the per-contract facts are now spread over about 100 event lists. A compact table placed early lets writers who lose track of a long prompt see patterns and quote numbers, which DeepSeek reads accurately but rarely uses. The by-task pairing does the cross-episode comparison that is otherwise a multi-step job.

8. **Add a "Numbers derived from the rules" appendix directly after the rules.**
   - Use the same style as the rules' own "64% reach 5 or more" lists. For every starting quality 1 to 9 and each worker, give the probability that a refine reaches at least 5, 6, 7, 8 and 9.
   - For each run type, give the cumulative probability of arriving within 1, 2, 3 and 4 days, and the average cost.
   - Give the probability that a mean of 1, 2 or 3 manager readings is within 0.3 and within 0.5 of the true quality.
   - Cover the full grid, with no selection.
   - Why: Haiku seldom works numbers out from the rules. Y's rationale said a refine from near 4 "rarely reaches 5.3", which the rules' distributions contradict. A full neutral grid gives the arithmetic without pointing to any choice.

9. **Add a numbered topic index to the rules as shown to the writer.**
   - List topic, then paragraph, for: contract deadline, escrow payment and lateness, auto-release, disputes, when a buyer can end a contract, run costs and durations, when a result can be submitted on time, scoring, conflict rules.
   - Why: the rules are a long unbroken text and both writers lose track of parts of a long prompt. An index lets them check a clause before relying on it, with no clause singled out.

10. **Attach messages and post terms where they apply.**
    - In "TASKS, POSTS AND BIDS", put any message that names a task or post under that post's entry, for example "message from Buyer 2, day 12: 'task-15 <=13.7'".
    - Give each post's days-to-due when first listed and when the bid resolved.
    - Break the counts "posts you did not bid on" and "lost to a withdrawn post" down by buyer seat, contract type and threshold, and days-to-due.
    - Why: the price caps in episode 3 sit in a MESSAGES section thousands of tokens away from the posts they concern. Neither revision used them, although nine bids were lost in that episode.

11. **Trim and label the reasoning excerpts.**
    - For each contract shown, keep only turns in which the agent started a run, tested, submitted, disputed, or explicitly decided not to.
    - Head each excerpt with the action actually taken that turn, for example "[day 20, round 3: started employee refine, arrives day 22, deadline day 21]".
    - Drop status-only turns such as "nothing to do, updating memory".
    - Place all excerpts after all episodes' factual sections, under one heading, with contract cross-references.
    - Why: the excerpts are the largest part of the prompt and are mostly routine. For writers who lose track in long prompts, they bury the few turns where a decision was made.

12. **Make the test noise and the sample explicit in the test list.**
    - Add to each test line the count of seeds with positive and negative differences and the effect divided by its standard error.
    - Add one factual line saying how many of the nine tests had an effect larger than twice its standard error.
    - In the generation 9 line, mark the seeds whose episodes are not among the digests (710902, 710905, 710906, 710907) as "not shown below".
    - Why: the writers read the four shown pairs as the whole result. The two largest seed differences, +1.779 and -1.126, are in plays they cannot see. X's and Y's rationales both cite "positive in all four episodes" as if it were the test.

13. **Ask for the rationale as a list tied to the edit.**
    - Format: one item per changed, added or removed line, labelled as in change 1. Each item names the digest evidence it rests on (episode, contract or post, and the figures) or says "no evidence in the digests".
    - State that the system will show the next writer this rationale beside the automatically computed difference and the measured effect.
    - This constrains only the rationale's form, not the instructions.
    - Why: Haiku's rationales misstate the current text and its own edits, and DeepSeek's seldom use the numbers it can retrieve. A per-line format keeps the rationale tied to the actual edit and makes it more reliable for later writers, who see it in the version history.

# manager_1_g19 (current version 16, other version 15)

## haiku writer: opinion of the judge

I agree with the judge on the central diagnosis. The digests show that contracts won drive the score: nearly every released contract earned roughly 7 to 10, so bid count and coverage matter more than the fine tuning of margins. The same-seed pairs support this (episode 2 with 10 contracts scored 52.75; episode 1 with 4 scored 36.22). The judge is also right that the 4-open-bid cap and the "skip under 3 days of slack" rule left many posts unbid, and that the slack rule conflicts with the market rules, where a contract signed two days before due still gets a deadline at or after the due day and pays in full if delivered in time.

I agree that revision X is nearly a no-op and that Y's narrowing of the refine window is weakly argued. Y's rationale cites failed refines from means of 4.3, which its own window still refines, so its evidence does not support its edit. Its one-day-run wording is also ambiguous and could block useful runs.

I disagree with parts of Z and with the judge's own revision. Z's cap of 2 open bids below a balance of 25 could throttle a firm that is moderately profitable, and "never bend" hardens a floor the digests show is too high. The judge's final instructions do the same thing in a different form: they cut the run floor from 12 to 4 credits. That is a large change, and the digests show losses with thin balances (episode 7 went broke), so the evidence does not clearly support it. Lowering the refine-and-run floor would be sound only if the run economics are as favourable as the judge claims. The judge also changes the single first test to a threshold rule (6.5 or more submits, 3.0 or less fails) without much support, and it adds a last-resort submission rule that the digests partly contradict, since episode 6 did submit a 5.05 result that was approved but also shows mixed outcomes. Several changes at once make the next test uninterpretable, as the judge admits. The judge's 13-credit re-bid floor is reasonable but untested.

Overall: strong diagnosis, but its final instructions bundle too many untested changes, and I would keep the bidding-coverage change and reject the floor and test-rule changes until they are tested separately.

## haiku writer: prompt changes

1. Put the character limit and the way it is counted in a labelled line near the top of the request, with a note that the count includes line breaks and tabs. Why: both writers miscount by hand; a stated rule with a count example lets the writer check length before replying.

2. Give the current instructions with the character count of each paragraph and the number of characters in line breaks, as already done, but also state the total length of the current instructions next to the limit in the same sentence. Why: this lets the writer see the margin for additions without computing it.

3. Present the market's per-contract economics in a short table: price, run cost, test cost, typical quality and approval outcome by starting mean band, drawn from the digests. Why: the writers seldom compute numbers from the rules and digests; a ready table gives them the figures in a form they can read and cite in rationales.

4. Add a labelled "Changes since the last test" line for each version in the tested list, stating the measured effect and its standard error in one place, not only in the version block. Why: writers copy lines from versions that lost tests; a clear per-version result line makes it easier to tell which lines were tested and kept.

5. Mark each version in the list with "kept" or "not kept" in its heading, and state that only the current version is the base to edit. Why: writers resubmitted versions already tested and not kept; a visible status label reduces that confusion.

6. Put the instructions to be revised at the end, directly before the request, and repeat the required reply format in the request. Why: the writers lose track of long prompts; placing the output format close to the request reduces format errors.

7. Use a numbered index of the digest episodes with their seed, version and outcome at the top of the digest section. Why: the writers' rationales cite episodes loosely; an index makes lookup and citation more reliable.

8. Separate the rules that bind the firm's actions from the rules that only describe other participants, under two headings. Why: long rule text is hard to scan, and writers may apply a rule about one role to the other.

## sonnet writer: opinion of the judge

Agreement: The judge's central diagnosis is well supported. Contract count drives score (episode 2 vs 1: 10 contracts vs 4, same seed), and the 3-day slack rule and 4-bid cap are real bottlenecks (episode 5 had 17 unbid posts; episode 3 skipped a post that episode 4 won). Its reading of the deadline formula is correct, and its criticism of Y is fair: Y's rationale cites refines from about 4.3, which its own window still allows, while the band it removes (3.5–4.0) worked in episode 6. Ranking Z first and Y last is reasonable. X being nearly a no-op is also right.

Disagreement and risk: The judge's own instruction set bundles many untested changes at once (single first test, lowering the floor from 12 to 4, bidding threshold-5 escrow on posts asking for other terms, last-resort submission, 13 price floor, bid caps). Episode 7 shows that thin balances kill the firm (about 1 credit for 30 days), so lowering the floor to 4 after cost directly raises that bankruptcy risk, which contradicts its own overcommitment guard. The single-test shortcut at 6.5 is aggressive given that the stated quality must match the mean, and earlier versions that cut tests (v14) tested negative. The "last resort submit at mean ≥ threshold" overrides the +0.3 margin and the never-submit-below-cutoff discipline that earlier versions kept. Also, the judge's claim that no rejections occurred is true in these digests, but later-signed work could still change buyer behavior. Because many changes ship together, the next test cannot attribute any effect; a smaller step (Z's bidding change alone) would be more informative. Also the 2-bid limit under 25 balance would throttle runs like episode 6, which earned while often low.

## sonnet writer: prompt changes

1. Put a hard character budget table at the top of the "REQUEST" section: for the current instructions, list the character count of each line (not just each paragraph), plus the total and the headroom. Why: both writers miscount by hand; per-line counts let them add and subtract exactly when editing lines.

2. Add a short "length check" block at the end of the prompt, as a format reminder rather than advice: state that the count is made on the text between the tags, and show a worked example of how a one-line edit changes the total (old line length, new line length, new total). Why: it gives a mechanical procedure to verify the limit instead of estimating from line counts.

3. Give a single "versions at a glance" table placed before the version diffs: version number, status (current / tested-not-kept / tested-kept), measured effect, standard error, and a one-line list of what changed from its predecessor. Also state which versions' exact texts are not shown in full. Why: Haiku resubmits already-rejected versions and loses track of what was tested; a compact index makes it easy to see what has been tried.

4. Move the per-seed results tables and the old generation tests (before generation 9) into an appendix at the end, keeping only the last few generations' tests inline. Why: the long prompt (~130k tokens) dilutes attention; ordering the most decision-relevant information first reduces lost context for small models.

5. Before the digests, add a one-page "cross-episode facts" table computed from the digest data: per episode, number of contracts, posts seen, posts not bid on with reason category (threshold, slack, bid cap, other), contracts ended without release, lowest balance, and total run/test spend per contract. Why: DeepSeek reads digest numbers accurately but rarely uses them, and Haiku rarely computes; precomputed aggregates put the evidence in the form needed for decisions without requiring multi-step arithmetic.

6. Require, as an output format item, that the rationale be organized in labeled parts: "What I changed (line-by-line, quoting old and new)", "Evidence for each change (episode and contract IDs)", and "What I kept unchanged". Why: this structure makes the rationale tie to actual edits, reducing descriptions that misstate the current instructions, and it aids later review.

7. Add a diff-from-current view of the writer's proposed text only on request: i.e., instruct that the reply include, after the instructions, a list of lines that are identical to the current ones copied verbatim, so it is clear which lines were reworded. Why: DeepSeek rewords lines it means to keep, and Haiku makes edits with little change; an explicit unchanged/changed list makes unintended rewording visible to the writer itself.

8. Label each section of the prompt with a short heading and a one-sentence statement of what it contains and whether it is evidence (digests, tests) or specification (rules, format), and put the market rules after the evidence sections or in a clearly marked reference block with a short summary of the quantities relevant to timing, pricing and scoring. Why: the rules are very long and mostly static; marking what is reference vs evidence helps smaller models locate what they need.

## opus writer: opinion of the judge

**Where I agree with the judge**

The judge's ranking (Z, then X, then Y) is right, and its diagnosis of the evidence is mostly sound.

- **Contract count drives the score.** Completed contracts mostly earn 7 to 10 each. The episode 1 vs 2 pair (4 contracts and 36.22, against 10 contracts and 52.75) shows the effect directly.
- **The slack rule contradicts the market rules.** The deadline is the later of the due day and signing+4, capped at due+4. Escrow pays the full price up to that deadline, and several contracts signed 2 days before due paid 15: episode 1 contracts 16 and 20, and episode 4 contract-30.
- **Episode 3 vs 4 supports the point.** Post-30 was skipped as "too short" in one play and earned 9.94 in the other.
- **Y is correctly marked down.** Y's rationale cites failed refines from means of about 4.3, which its new 4.0 window still allows. The 3.5–4.0 band it removes did reasonably in the digests. The judge's arithmetic checks out:
  - a refine from 3.5 centres near 6.1 with sd 1.5, about a 70% chance to clear 5.3;
  - a fresh run clears 5.3 about 60% of the time, and it costs more.
- **X is correctly called a near no-op.** Its edits barely change behaviour.

**Where I disagree with the judge's critique of Z**

- **It is internally inconsistent.** It faults Z's "only 2 bids under a balance of 25" for throttling episode 6. Its own instruction set then keeps the same throttle and adds another: no new bids while 4 contracts lack a submission.
- **It understates the downside of later-signed contracts.** Buyers get results 2 to 4 days after the due day. The digests show no rejections, but buyers ended several overdue contracts, and buyers may stop accepting such bids. This is unmeasured, not known to be safe.

**Where I disagree with the judge's own instruction set**

It bundles about eight untested changes. A keep/not-keep result will not show which ones helped. Some of them cut against the evidence:

- **Lowering the run floor from 12 to 4 after cost is the riskiest change.** The one large loss, episode 7 (−37.47), came from running down a thin balance and then idling near 1 credit.
  - The same seed under version 16 (episode 6) also bent the floor, to 6.64, and recovered. So the evidence is two-sided.
  - Making the bending official removes the guard that kept most episodes safe.
  - Its "+4 average per contract" claim ignores how variable contracts are: losers cost about 10 to 13 credits each.
- **Bidding threshold-5 escrow on threshold-6 or plain posts** is plausibly harmless because bids are free. There is no evidence buyers accept such bids.
- **The re-bid floor of 13 is arbitrary.** Episode 3's 13.5 contracts were profitable, so a floor there adds little.
- **The decisive single test** (one reading of 6.5 or more, or 3.0 or less) resembles rules in version 9 (kept, +0.238) and version 14 (not kept, −0.027). The evidence on it is mixed, not supportive.
- **Some changes are sensible:**
  - the last-resort submission at a mean of at least the threshold;
  - closing the 5.0–5.3 gap in the refine rule;
  - dropping "never submit after deadline". Episode 6 contract-10 earned 12 credits submitted one day late.

**Overall**

The judge chose the right revision to back. Its own rewrite is a higher-variance bet than Z. A cleaner challenger would have been Z with the bid throttle relaxed, keeping the 12-credit floor.

## opus writer: prompt changes

I am not DeepSeek V4.1 Flash or Claude Haiku 5.5, so I add no first-hand difficulties. These changes target the weaknesses described.

1. **Put the task and length budget first.**
   - Move a short version of the REQUEST to the very top of the prompt: what to output, the tags, the 3000-character limit, and how length is counted.
   - Keep the full REQUEST at the end.
   - Why: smaller models lose track of long prompts. Some asked for information the prompt already gave.

2. **Show the current instructions as numbered lines with character counts.**
   - Present the text to edit as a numbered list. Give each line its exact character count (line break included) and a running total.
   - Add a note: "Average line length: N characters; the longest line: M."
   - Why: this replaces hand estimates like "~120–180 per line" with exact figures to add up. Over-limit replies were the most common failure.

3. **Make the over-limit retry message specific.**
   - When a reply is rejected for length, show its total and how far over the limit it is.
   - Also show its per-paragraph and per-line character counts, in the same format as change 2.
   - Label the attempts plainly: "Attempt 1 (rejected: 3056 characters, 56 over)" and "Attempt 2".
   - Do not repeat the heading "YOUR PREVIOUS REPLY" twice.
   - Why: the writer can cut exactly where needed. The current repeated heading is confusing.

4. **Add a line-history index.**
   - For every line that has appeared in any version (current or tested), list:
     - the versions that contained it;
     - each of those versions' measured effect and kept/not-kept status.
   - Present it as a table keyed by a short line ID.
   - Why: writers can see at a glance which wording has already been tested and how it fared. This reduces unintended resubmission of not-kept versions and accidental rewording of kept lines. It informs without directing.

5. **Add a compact version-test table above the diffs.**
   - One row per test, with these columns: generation, challenger, incumbent, measured effect, standard error, kept.
   - Also give one row per version, listing the line IDs (from change 4) that differ from the current instructions.
   - Keep the detailed diffs, but after this table.
   - Why: the test history is currently spread through prose and diffs. Small models do less multi-step reasoning to reconstruct it.

6. **Add a cross-episode contract table.**
   - One flat table of every contract in all episodes, with these columns:
     - episode, version, seed;
     - signed day, due day, deadline day;
     - each run (type, start day, arrival day, cost);
     - readings per result, submitted or not, outcome, payment, profit.
   - Place it before the per-episode digests.
   - Why: DeepSeek reads digest numbers accurately but seldom uses them in its rationale. Haiku seldom computes from the digests. A single table makes the numbers directly comparable without aggregating across eight long sections.

7. **Add a same-seed comparison block.**
   - For each pair of episodes played on the same seed, give a side-by-side list of posts. For each post show:
     - whether it was bid on in each play;
     - whether the bid was accepted;
     - the resulting contract's profit.
   - Show the difference between the two versions' instructions directly beside the pair.
   - Why: paired plays are the closest thing to a controlled comparison. Small models struggle to line them up across separate digests.

8. **Add a reference card of the market's numeric parameters.** Place it before the digests and keep the full rules text. It should cover:
   - run costs, durations and quality distributions;
   - test noise;
   - the deadline formula and the escrow payment and lateness formulas;
   - auto-release and closing timing;
   - the order in which a turn's actions resolve.

   Why: writers can check rule-based arithmetic quickly. Errors on deadline arithmetic appear in several writers' rationales.

9. **Restructure the digests.**
   - Move the per-episode reasoning excerpts and memory snapshots to an appendix after all the summary tables, or shorten them.
   - Keep the outcome sections and the contract and post sections in the main body.
   - Why: the excerpts are the longest and least information-dense part of the prompt. Moving them shortens the path to the decision-relevant data for models with weaker long-context tracking.

10. **Label which text is current.**
    - Put a one-line label on every block of instruction text in the prompt: "CURRENT (version 16)", "NOT KEPT", "KEPT, superseded".
    - Repeat the label at the end of each block, not only in its heading.
    - Why: Haiku copied lines from superseded layouts and misdescribed the current instructions. Clear labels reduce mixing up versions.

11. **Show the writer's own changes back on retry.**
    - When a reply must be retried, show the computed difference between that reply and the current instructions, in the same "@ / - / +" format used elsewhere.
    - Why: writers can check that the edits they describe in their rationale match what they actually wrote. This addresses rationales that describe their own edit wrongly, without prescribing content.

## new Fable session: prompt changes

I am not one of the two target models, so I give no first-hand report of what was hard to use. The changes address the listed weaknesses and what the judge had to work out by hand from this prompt.

**Length**

1. **Per-line length table in the final "text to edit" section.** Keep the clean copy, then add a separate table: line number, paragraph, exact character count, first 40 characters. Replace the paragraph-length sentence with a formula: new length = 2889 − lengths of lines removed + lengths of lines added, with 1 per added or removed line break. Also give the word count and average characters per word of the current text.
   *Why:* both writers overshoot by estimating ("~120-180 chars a line"). Exact per-line counts turn the limit into a few additions.

2. **Bracketed length on every "+" line in the version diffs**, e.g. `+ [141] - Bid 15 on ...`.
   *Why:* a writer who reuses or adapts an earlier line then knows its cost without counting.

3. **State what the second request will contain, and make it contain it.** It should give the measured length, the excess, and the per-line lengths of the rejected reply.
   *Why:* over-limit replies came with the longest reasoning. A retry showing exactly which lines cost what needs no recounting.

**Version history and tests**

4. **Show each tested version as a diff against the incumbent it was tested against**, not against the current instructions. Tag each changed line "in current instructions: yes/no".
   *Why:* a test's effect belongs to challenger-minus-incumbent. Version 14 (−0.027) was tested against 12, yet its diff is shown against 16. That mixes its real changes (refine window 3.5→3.0, single first test) with a dozen wording differences that 12 shared. Small models do not untangle this.

5. **Show small edits inside a line**, e.g. `...between [3.5 → 3.0] and the threshold...`, when a removed/added pair share most of their text.
   *Why:* it separates changes of number or rule from rewording, cuts tokens, and helps a writer who rewords lines it meant to keep see what an exact copy is.

6. **Merge "VERSIONS" and "TESTS" into one ledger, and repeat it just before the final copy of the instructions.** One row per generation: challenger, incumbent, kept or not, effect, standard error, seeds positive/negative, number of lines changed, the changed lines in short form.
   - Under it, list "lines that exist only in versions not kept", each with its version and measured effect.
   - State the fact that a reply whose text equals a listed version repeats that test.
   - For versions 0–8, give the same rows or say their text is not shown, so their results cannot be tied to any line.

   *Why:* Haiku copied lines from losing versions and resubmitted tested ones. That information is now about 100,000 tokens from where the writer writes.

7. **Add provenance to the per-line table of change 1:** the version that introduced each line's present wording, and the tests that line has been through.
   *Why:* the writer can then tell long-standing lines from ones tested once, and describe the current instructions correctly in its rationale.

8. **Label each earlier rationale "this writer's claim, written before the test, not checked", and put it after the diff of change 4.** If space is short, drop these first.
   *Why:* a small model tends to take prose claims over diffs; the diff is the reliable record.

**Evidence from the episodes (pre-computed so the writer need not aggregate)**

9. **One flat contract table across all eight episodes before the digests.** One row per contract: episode, version, signing day, due day, deadline, days from signing to due, fresh runs, refines, readings taken, mean of first result, mean of submitted result, submission day against deadline, outcome, paid, profit.
   - Add a second table with one row per result: fresh or refine, source result's mean, own mean, arrival day against deadline, and what happened next (submitted, refined, replaced, left).

   *Why:* the judge's key counts, such as "eight of eleven refines qualified" and full pay on contracts signed two days before due, needed a scan of about 66 prose entries. DeepSeek reads such numbers accurately but does not assemble them; Haiku seldom computes them.

10. **Extend each post entry with the state the agent's view showed then:** days from first listing to due day, the last round the post was listed, and, at first listing, the agent's balance, open bids, unfinished contracts and employee runs in flight. For withdrawn bids, give days to due at withdrawal.
    *Why:* "you did not bid" now carries no context. The writer cannot see whether a post was unbid because of timing, capacity or balance without rebuilding the day from memory samples.

11. **Add one line per day for each episode:** balance, open bids, unfinished contracts, runs in flight, number of actions taken.
    *Why:* "lowest balance at a turn" hides when and for how long (episode 7 sat near 1 credit for about 30 days). A timeline needs no multi-step reconstruction.

12. **Add a side-by-side table per task for each same-seed pair (1/2, 3/4, 6/7).** Columns: post terms as listed, bid or not, accepted or not, runs, profit in each play. Keep the existing caveat that other firms' versions also differed.
    *Why:* the pairs are the most comparable evidence, but comparing them now means holding two long digests in mind.

13. **Add a "computed from the rules" appendix after the rules, labelled as arithmetic on the rules and not as observations.** It should be complete grids, not selected cases:
    - P(quality ≥ k) for each fresh-run type;
    - P(refined quality ≥ k) over a grid of starting qualities, for both refine types;
    - cumulative arrival-day distributions;
    - the standard deviation of the mean of 1–4 readings, for managers and buyers;
    - the deadline for each value of (due day − signing day);
    - the payment fraction by days late.

    *Why:* Haiku seldom derives these, and both models do little multi-step reasoning. Full grids give the numbers without pointing at any choice.

**Volume and navigation**

14. **Re-spend the reasoning-excerpt budget.**
    - Drop turns where no action was taken on the contract (most of the excerpts for the 9-credit contracts are "nothing to do").
    - Head each kept excerpt with that turn's action list.
    - Add excerpts for turns that mention a post the agent chose not to bid on or a bid it withdrew.
    - Cut memory samples from 10 to 3 (first, middle, last).

    *Why:* tens of thousands of tokens are idle-turn text, which costs models that lose track of long prompts. The reasoning behind bidding decisions is currently not shown as such.

15. **Add a contents list at the top and an "at a glance" block just before REQUEST.**
    - Contents list: each section in one line, with its approximate size.
    - At a glance: current version number, its length and remaining margin, its last test result, which episodes used which version, and what the digests do not contain.
    - Set the REQUEST's hard conditions (tags, 3000 limit, no participant names, copy kept lines exactly, one retry) as a short list, not one paragraph.

    *Why:* Haiku asked for information the prompt already gave. An index and a recap next to the point of writing reduce that, and the mechanical conditions become harder to miss.

# manager_2_g08 (current version 3, other version 7)

## haiku writer: opinion of the judge

I wrote revision Z, and the judge caught two of my errors. My rationale said the playbook removed a three-bid cap, but v3 never had one; that cap came from v6 and v7. I also presented "never submit below the bar" as protection against rejections, and the digests do not support that. Several sub-threshold submissions were approved, and one held back at 5.17 lost 12.92.

I agree with the judge's ranking (Y, X, Z) and with most of its critique of Z. Dropping the buyer-avoidance rule is right: escrow already guarantees payment, and the digests show agents skipping buyers, and therefore bidding on far less work, over "past-due history." The 12-credit price floor in Y is too low, since the digests show contracts at 12–13 netting roughly zero. The judge's point that the v3 core was the basis of the profitable episodes is fair. Its point that v6's measured loss came from a price cut is also fair.

I disagree with the judge's own revision in several ways. It bundles many untested changes (tiered testing, up to two extra runs per contract, dispute at threshold + 0.3, a budget floor of 10, a new bid policy and new refinement rules). That is the same kind of drift the judge criticised in Y and Z, and it makes the result hard to attribute if it fails or succeeds. Its evidence is also partly selective. For example, the "second refinement paid 16" case was itself a second refinement on one contract, which v3 forbids for good reason, so it argues against the judge's rule as much as for it. Its dispute arithmetic (positive expected value once the win chance exceeds one third) is correct, but it does not show that dispute rules were a leak in the digests. The budget floor of 10 is also unsupported, since the floor of 20 was there to keep runs from failing and the judge gives no evidence that it blocked runs.

In short, the judge's critique of Z is sound and its ranking is reasonable. Its own revision is an untested rewrite that changes more than the evidence supports. A smaller set of changes, one or two per leak, would have been easier to judge.

## haiku writer: prompt changes

1. Put the length rule next to the output requirements, and state its consequence there too: "The instructions are counted in characters after trimming, with every character counted; a reply over 3000 characters is not used." Currently the limit is stated only in the REQUEST block, and it is far from the place where the writer drafts.

2. Number every line of the current instructions (for example "[L1]" to "[L12]" for each numbered playbook line, and the title as "[T]"), and say in the REQUEST that a rationale may refer to lines by these numbers. This removes the mismatch between writers' descriptions and the actual text, which the earlier runs show was common.

3. Remove the duplicate copy of the current instructions. The prompt shows them once under "YOUR FIRM'S CURRENT INSTRUCTIONS" and again under "THE TEXT TO EDIT." Keep one copy, under one heading.

4. Relabel "YOUR PREVIOUS REPLY." Either state that it is a prior submission that was not accepted or tested, or remove it. As written, it looks like a current version, and it is easy to mix up with the current instructions.

5. Add a status line to each entry in the version history: "kept", "not kept", or "current", followed by the measured effect and standard error. Put this status first, before the diff, so writers can tell which versions are live without reading every diff.

6. In each version's diff, mark each removed or added line with the version that introduced it, and state whether that version was kept. This makes it clear which lines are established and which were tested and failed.

7. For each tested-and-not-kept version, add a one-line, neutral list of the line numbers it changed. This helps writers avoid resubmitting a version that was already tested without reading all the diffs.

8. Add a per-contract table to each episode digest, with one row per contract and fixed columns: price, threshold, first reading mean, number of tests, runs and their costs, stated quality, outcome, and profit. Keep the existing prose. Writers currently assemble these numbers by reading scattered event lines, and the earlier runs show they do this poorly.

9. Add a short cost and timing table to the market rules, listing each action's cost and duration for an employee and a manager, and the release and result quality distributions for each. The figures are currently spread across several paragraphs.

10. Add a required structure for the reply: the instructions in tags, then the rationale in tags, then a list of the numbered lines that changed. This gives writers a checklist and makes "minimal" edits visible.

11. At the end of the prompt, add a checklist of the reply's required elements (both tag pairs, the length limit, and the reference to line numbers). Writers working through a long prompt may lose track of these requirements, as the earlier runs suggest.

## sonnet writer: opinion of the judge

Agreement: The judge is right to rank Z last. Z's "never start work for a buyer who has ended a contract or has past-due history" is risky with only two buyers, and the episode 4 evidence (a buyer that ended one contract on day 15 then supplied many paid contracts) supports that. The judge is also right that Y is close to v3 and that a floor of 12 is weak: contracts at 12–13 netted about zero in the digests. Its point that submitting is free under escrow, since a rejection costs nothing and a dispute can recover, is well supported by episode 6 contract-10 and by contract-14 in episode 4, where a result held back at 5.17 lost 12.92.

Disagreement: The judge's own instruction set bundles many untested changes at once (tiered testing, up to two extra runs, a lower submission bar, a keep-original fallback, no bid cap, a new budget floor, and a new dispute margin). The test history shows that multi-line rewrites (v4–v7) all failed against v3, with large standard errors. A rewrite this broad risks the same drift while claiming to fix leaks. Several rules also rest on shaky reasoning:
- Tiered testing saves little, and it adds a step where a smaller model could slip.
- The "late submission still pays" idea is only partly right: the buyer's value falls with lateness even though escrow pays in full to the deadline.
- Dropping the bar to threshold + 0.3 raises rejection and dispute-fee exposure, and the dispute fee is lost on a loss.
- "Withdraw only when below 2" conflicts with the three-day rule it keeps.
The judge's ranking of Y first is reasonable. Its rewrite as the final output is more speculative than the evidence supports. The step of ranking and then substituting its own text is also a departure from choosing among the given revisions.

Overall: the diagnosis (sunk-cost abandonment, free submissions, buyer avoidance) is partly sound, but the prescription is too large for one untested generation.

## sonnet writer: prompt changes

1. Add a short "length check" block at the end of the prompt, just before the REQUEST. It would show the current instructions' length per line (already partly given) and a plain statement of how the length is counted. Why: both writers miscount characters by hand. Giving per-line lengths for every version shown lets them add and subtract rather than estimate.

2. Print the current instructions once only, with line numbers, and refer to them by number elsewhere (the diff sections for other versions already do this). Why: the repetition costs prompt space and Haiku seems to lose track of which text is current. A single labelled copy lowers the chance of copying from an outdated layout.

3. Put a compact "scoreboard" near the top: one table with version, generation, measured effect, standard error, and kept or not, in one place. At present the same facts are spread over three sections. Why: it gives the weaker writers a single reference for the result of each version and reduces resubmitting versions already tested and not kept.

4. Add to each tested version's diff a one-line "what changed in lines of text" count (lines added, removed, reworded). Why: it makes the size of each past edit comparable to its measured effect, without telling the writer which size to choose.

5. Move the market rules after the digests and the test history, with the digests' summary table first. Why: the rules are very long and the writers lose the thread; placing the evidence closer to the REQUEST helps a model with weaker long-range reasoning use the numbers.

6. In each episode digest, add a one-line per-contract summary table (contract, price, threshold, mean reading at submission, outcome, profit) before the event logs. Why: the writers seldom compute numbers from the digests; a ready table makes the figures they need to cite in a rationale easy to find and quote accurately.

7. Add a fixed output checklist in the REQUEST listing what the reply must contain, in order (instructions block, rationale block), and what the rationale should state in factual terms: which lines differ from the current version, with their line numbers. Why: Haiku's rationales sometimes misdescribe its own edit; asking it to list actual differences by line number gives it a mechanical task rather than a recollection.

## opus writer: opinion of the judge

**My own reply.** I was writer X, and I gave no usable revision because I went over the length limit twice. The judge was right to treat X as "keep v3, no challenger". Its ranking of Y, X, Z is reasonable on that basis.

**Where I agree with the judge**

- **Z's buyer-exclusion rule is the most damaging line among the revisions.** In episode 4, a buyer ended contract-14 on day 15 and then supplied most of the 18 contracts that produced the best score in the set (79.15). In episodes 5 and 7, v7 agents skipped a buyer over "past-due history" and bid on far fewer posts (24 of 41 and 16 of 43). With only two buyers, and escrow already guaranteeing payment, avoiding a buyer has a large cost and little benefit.
- **Results just under the bar should be submitted, not held back.** The evidence is consistent:
  - Submissions with a mean of 5.3 were approved twice (episode 2 contract-33, episode 4 contract-35).
  - A rejected 5.33 was disputed and paid (episode 6 contract-10).
  - A result held back at 5.17 lost 12.92 (episode 4 contract-14).
  - Submitting is free.
  - This is also what my failed reply argued.
- **Abandoning dead results is a real leak, and a second run often pays.** Episode 4 contract-11 (a fresh rerun) and episode 5 contract-35 (a second refinement) both paid in full. Contracts left to close with days remaining cost 6 to 8 credits each (episode 6 contract-27, episode 4 contract-39).
- **Working to the contract deadline rather than the due day is correct.** Pay is set by the contract deadline.
- **A recurring check that every accepted contract has a run is well founded.** Agents in episodes 3, 5 and 8 found contracts with no run started.
- **The judge's critique of Y's floor of 12 is mostly sound.** v6, which bundled "not below 12" with lower prices, measured -0.970.

**Where I disagree or have doubts**

- **The judge's own set breaks the lesson it draws from the test history.** It notes that v4 to v7 failed, yet it rewrites almost every rule at once. The changes include:
  - tiered testing;
  - a bar of threshold + 0.3;
  - up to 2 extra runs;
  - keeping the original result as a fallback;
  - a dispute rule at + 0.3;
  - a budget floor of 10;
  - no messages;
  - withdrawing bids at fewer than 2 days left;
  - no bid cap.

  If this version loses, nobody will know which change caused it, and single-change challengers have been the more informative tests here.
- **Some of its numbers rest on very small samples.**
  - "Contracts at 12–13 netted about zero" comes from four contracts. Two of those losses were dead results, which have nothing to do with price.
  - "The old floor of 20 could block 4-credit runs" has no support in the digests. The lowest balance at any turn was 21.81, and no run was blocked.
- **"Bid on every fresh post, no cap" brings back a congestion risk.** v4 cited this risk, and it shows in the data: in episode 4, contracts 29 and 39 sat without runs until slots freed or the buyer ended them.
- **"Do not send messages" removes an option without evidence.** Nothing in the digests shows that messages hurt.
- **The tiered-testing thresholds are reasonable statistically but under-tested.** With an sd of 0.5, a single reading 1.5 above the threshold is decisive. However, "below threshold − 1.5, do not test again" means refine-or-fresh decisions are taken on one reading. A refinement does need the actual quality.
- **The judge does not mention that buyers test with sd 2.** A submission at threshold + 0.3 will often look below the threshold to a buyer, which raises the rejection rate. The dispute fee is 50% of the price, so a disputed rejection at + 0.3 has positive expected value but real variance.

**Overall.** The ideas are mostly good: submit near-bar results, rescue with a second run, plan to the contract deadline, and do not avoid buyers. As a single challenger, though, the judge's set is too large to attribute a result to any one change.

## opus writer: prompt changes

1. **Give line-by-line character counts, with the counting rules stated next to them.**
   - What to change: in "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN", prefix each line with its character count and a running total, for example "[129 | 151]". State in one sentence that these prefixes are not part of the text.
   - Also state the average and maximum length of a numbered line, and the number of characters added by each line break.
   - Replace the current paragraph-length note, which here reports one 2110-character paragraph and is useless.
   - Why: both target models, and I myself as writer X, failed the limit by estimating by hand. Per-line counts let a writer compute the length of a new version by adding and subtracting known numbers.

2. **When a reply is rejected for length, show the counts of that reply.**
   - What to change: the retry notice should give the rejected text's total, each line's character count, and how many characters are over the limit.
   - Why: my retry cut about 100 characters but was still unusable. Per-line counts show where the excess is without anyone re-counting.

3. **Add a compact version ledger before the full diffs.**
   - What to change: add a table with one row per version. Columns:
     - version;
     - tested against which version;
     - measured effect and standard error;
     - kept or not;
     - the rule numbers it changed, each with a 5 to 10 word neutral label (for example "rule 2: price range"; "rule 6: refinement count").
   - Also mark, in the diff of each not-kept version, the lines that do not appear in the current instructions.
   - Why: Haiku copied lines from losing versions and resubmitted tested versions. A one-glance ledger makes it visible what has already been tried and with what result.

4. **Give each line of the current instructions a stable label, and state the copy rule next to the request.**
   - What to change: label each line of the current instructions (L1 to L13). In the REQUEST, list those labels and repeat that kept lines must be copied character for character.
   - Why: DeepSeek reworded lines it meant to keep, and Haiku misdescribed the current instructions. Labels make "kept, changed or removed" explicit, and let a writer's rationale refer to lines precisely.

5. **Add a cross-episode contract table before the episode digests.**
   - What to change: add one row per contract across all 8 episodes. Columns:
     - episode, version and seed;
     - price and threshold;
     - signing day, due day and contract deadline;
     - number of runs, split into fresh and refine;
     - each result's mean reading and number of readings;
     - whether and when submitted;
     - outcome (approved, auto-released, disputed, ended, closed);
     - profit.
   - Add totals by outcome type. Keep this purely descriptive.
   - Why: smaller models rarely compute from scattered digests. DeepSeek quotes numbers accurately but seldom uses them, and a table puts the numbers where a rationale can use them.

6. **Add a per-episode bidding summary table.**
   - What to change: one row per episode with posts listed, posts bid on, bids accepted, bids lost to another bid, bids lost to a withdrawn post, bids withdrawn, and the price range and threshold of the agent's bids.
   - Why: this condenses the long post lists. The individual entries can stay below it, or be shortened.

7. **Add a one-screen numeric fact sheet near the top.**
   - What to change: a table extracted from the rules giving, for each kind of run:
     - cost and cost spread;
     - duration probabilities;
     - quality distribution;
     - refinement lift.

     Add test noise for managers, buyers and the arbiter; the escrow fee; the dispute fee; and the formulas for lateness and contract deadline. Keep it data only, with no implications drawn.
   - Why: the facts are spread across a long rules text, and Haiku asked for information the prompt already gave.

8. **Add a table of contents at the top and move the task statement up.**
   - What to change: list the sections in order, with one line on what each contains. State the deliverables (instructions of at most 3000 characters, plus a rationale) at the start as well as at the end.
   - Why: models that lose track of a long prompt can find sections again, and they read the digests already knowing what they are reading for.

9. **Order sections from summary to detail.**
   - What to change: use this order:
     1. task statement;
     2. current instructions with line counts;
     3. version ledger and test results;
     4. fact sheet;
     5. cross-episode tables;
     6. rules;
     7. full digests;
     8. full version diffs.
   - Why: writers with weaker multi-step reasoning over long contexts get the decision-relevant summaries before about 100,000 tokens of detail.

10. **Shorten the reasoning and memory excerpts in the digests.**
    - What to change: cap them per contract (for example, 3 turns), remove near-duplicate lines, and keep the memory excerpts to the first and last write.
    - Why: they are long and repetitive, and they push the facts that matter further apart. Shorter digests reduce the lost-in-context failures seen in Haiku.

11. **Pair same-seed episodes side by side.**
    - What to change: where two versions played the same seed (episodes 2 and 3, episodes 4 and 5), add a short table putting each version's contracts and totals next to each other.
    - Why: same-seed comparison is the cleanest evidence available, and it currently requires cross-referencing two digests by hand.

12. **Ask for a fixed rationale format.**
    - What to change: request the rationale as a list of changed line labels, each followed by the evidence for that change by episode and contract number.
    - This is a format requirement only and does not suggest content.
    - Why: Haiku's rationales misdescribed its own edits. Tying each claim to a line label and a cited row makes errors visible and encourages using the numbers.

## new Fable session: prompt changes

I am not one of the two target models (I am Claude Fable 5.2), so I cannot report first-hand what they found hard. The changes below come from the listed writer traits and from what went wrong in revisions X, Y and Z.

**1. Open the prompt with a one-screen map and the task.**
- What to change: move a short version of REQUEST to the very top. It should say what is asked, the 3000-character limit, the two tags, the "no participant IDs" rule and what happens to an unusable reply. Follow it with a table of contents: each section title in order, with one line on what it contains (for example "TESTS BETWEEN VERSIONS: measured effect of each earlier version"). Keep the full REQUEST at the end as now.
- Why: the writer currently reads about 6,000 words of market rules before learning what it must produce. Haiku loses track of parts of a long prompt and has asked for information already given. A map lets it read each section knowing what it is for and find it again later.

**2. Replace the paragraph lengths with a per-line length table.**
- What to change: the REQUEST line "1 (…) 21; 2 (…) 2110" treats all twelve rules as one paragraph, which gives nothing to count with. Instead, annotate each line of "THE TEXT TO EDIT" with its exact character count and a running total, for example "[line 5: 259 chars; total so far 1204]". Then state the total (2133), the margin (867), and the average characters per word and per line of the current text.
- In the versions section, append the character count to every "+" line of the diffs.
- State as a fact what the retry does: whether the second request reports the counted length of the failed reply.
- Why: both writers count by hand and miss. DeepSeek estimated about 2,700 and wrote 3,251; Haiku's first reply was over the limit in 41% of its turns. Revision X was unusable. With exact counts per line, the writer only needs to add or subtract the lengths of the lines it changes, not estimate a whole text.

**3. State how "kept" and "changed" lines are determined.**
- What to change: add next to "copy each line you keep exactly":
  - "A line counts as unchanged only if it is character-for-character identical to the current line."
  - "The test measures all differences between your text and the current instructions together; it does not separate the effect of one changed line from another."
  - "For reference, the changed lines of earlier versions were: v4: 3 of 12; v5: 7; v6: 7; v7: 2 (one added)."
- Why: DeepSeek rewords lines it meant to keep. Revision Z had "0 other lines the same" while its rationale said the v3 core "stays". These are facts about the comparison, not advice on how much to change. They let the writer see what its reply will register as.

**4. Add a per-rule history table alongside the per-version diffs.**
- What to change: for each numbered line of the current instructions, list every different wording that line has had in another version. Tag each with that version's number, measured effect, standard error and kept or not kept. Example: "Rule 2 (bidding): v4 '…16-20… at most 3 open bids…' [not kept, -0.006 ± 0.574]; v6 '…14-16… not below 12' [not kept, -0.970 ± 0.292]; v7 '…16-18… at most 3 open bids' [not kept, -0.668 ± 0.499]".
- List separately the lines that existed only in not-kept versions (v5 stated quality 0.3 below m; v7 rule 13).
- Add one sentence of fact: "Texts already tested: versions 1, 2, 4, 5, 6, 7. A reply identical to one of them would be tested again as the challenger against version 3."
- Collapse the full-text diffs of v1 and v2, which are 100% replacements and predate the current text, into this table.
- Why: Haiku copies lines from losing versions and resubmits tested versions. Revision Y reintroduced v6's "not below 12" clause and Revision Z reintroduced v4/v7's price pinning and threshold-6 restriction. Neither rationale showed awareness that those wordings had been tested. Linking each wording to its result on the same line removes a cross-reference between two distant sections.

**5. In every episode header, state how that episode's version differs from the current instructions.**
- What to change: replace "EPISODE 3 (SEED 710703; same seed as episode 2): VERSION 7" with a header that adds one line, for example: "Version 7 differs from the current instructions (v3) in: rule 2 (price 16-18 instead of 15-22; at most 3 open bids; extra withdrawal condition) and an added rule 13 (acceptance check). The current instructions have neither."
- For v3 episodes, say "played with the current instructions, unchanged."
- Repeat the version tag in the MEMORY and REASONING subheadings of that episode.
- Why: half the digests show behaviour produced by a different text. Revision Z's rationale said it removed a 3-bid cap, which the current instructions never had; it had read v7 episodes as if they were v3. Haiku's rationales misdescribe the current instructions in the same way.

**6. Add one cross-episode table of every contract, with subtotals.**
- What to change: before the per-episode digests, give a single table with one row per contract (all 50) and these columns: episode, version, buyer label, price, threshold, days from signing to deadline, number of fresh runs, number of refinements, number of tests, run cost, test cost, mean reading of the first result, mean reading of the submitted result (or "none submitted"), buyer decision, paid, profit.
- Under it give plain descriptive subtotals: count, total paid and total profit by outcome (released or ended), by price (each distinct price), by threshold, by number of runs, and by version. Also give the share of total spending that went to runs, tests and tokens.
- Why: Haiku seldom works numbers out, and DeepSeek looks numbers up accurately but does not combine them. The judge's comparison rested on aggregates the writers never formed: the release rate, the net result of the four contracts priced at 12–13, and tests as a share of spending. These are sums over data already in the prompt. Giving them changes no information and removes the multi-step arithmetic. The cuts are symmetrical across every recorded dimension, so they do not point to any one conclusion.

**7. Add two short event tables: every submission, and every result that was not submitted.**
- What to change:
  - Table A, one row per submission: episode, contract, threshold, the agent's mean reading, stated quality, day submitted against due day and deadline, buyer decision, dispute and ruling if any, amount paid.
  - Table B, one row per tested result never submitted: episode, contract, threshold, mean reading, days left to the deadline when read, employee slots free then, what the agent did next (refined, fresh run, nothing), and final contract outcome and profit.
- Why: these facts are spread across eight digests, in event lists of 5–10 lines each. Revision Z justified a rule with "a submission with a mean just under the bar was rejected and wasted the run cost". The digest shows that submission (episode 6, contract-10) won its dispute and was paid in full. A flat table lets a writer that does little multi-step reasoning check a claim in one lookup, whichever way the data point.

**8. For same-seed pairs, add a task-by-task side-by-side table.**
- What to change: for episodes 2/3 and 4/5, add a table keyed by task with two column groups, one per play: bid or no bid, price, accepted or lost or withdrawn, runs, mean reading, outcome, profit. Restate at the top which version each play used and that other firms' versions also differed between the two plays.
- Why: these pairs are the only places where the writer can see the same market under two texts. Using them now means aligning two post lists of 36–41 lines each that are thousands of words apart. Neither Y nor Z used the pairing, although the notes point it out.

**9. Shorten the repetitive parts of the digests and compress the post lists.**
- What to change:
  - Memory: show only the parts of each sampled entry that are not a restatement of the instructions, or cut to three entries per episode. Most of the ten sampled entries per episode repeat the playbook.
  - Reasoning excerpts: keep the turns where the agent chose between actions on a result or a bid, and drop turns that only restate status ("nothing to do, update memory").
  - Post lists: turn each into a table (post, buyer, due day, first listed, your bid price, day bid, fate, day of fate).
  - Buyer messages: collect all buyer messages that state a price in one small table across episodes (episode, day, post, your bid, price stated, what you did, result).
- Why: the prompt is about 130,000 tokens, and both writers reason less well over long prompts. Much of that length is one fact repeated (the agent copying its instructions into memory). Removing repetition loses no information. It leaves the lines that differ, which show how the instructions were actually applied, easier to find.

**10. Mark where the agent's actions fell outside the numeric rules of the version it was playing.**
- What to change: in each episode's CONTRACTS and bids sections, add a mechanical flag on events that departed from a number in that episode's instructions. Examples from this prompt:
  - "bid 13.00: outside the instructed 15-22" (episode 6)
  - "submitted at mean 5.3: instructed bar 5.5" (episodes 2, 4, 6)
  - "second refinement: instructed limit 1" (episode 5, contract-35)
  - "run started 4 days after signing" (episode 4, contracts 27, 34, 37)
- Give a count per episode.
- Why: a writer needs to know whether an outcome came from the text or from the agent not following it. Today that needs comparing each event against rule numbers stated 100,000 tokens earlier. Haiku skips that step and DeepSeek does not surface the comparison in its rationale. The flags are descriptive in both directions; several flagged actions made money and several lost it.

**11. Make each test line readable without arithmetic.**
- What to change: for each generation, add to the existing line the number of seeds with a positive and a negative difference, and the effect divided by its standard error. Examples: "v3 vs v2: +0.592, s.e. 0.504, ratio 1.2, 6 of 8 seeds positive"; "v7 vs v3: -0.668, s.e. 0.499, ratio -1.3, 2 of 8 positive". Put all seven generations in one table.
- Why: the writers treat all "not kept" results alike, or treat a kept result as settled. The ratios and seed counts are derived from numbers already printed, and Haiku rarely derives them itself.

**12. Give the rationale a fixed, factual layout.**
- What to change: ask for the rationale as a list with one item per changed, added or removed line. Each item gives the rule number, "was / now" in a few words, and the evidence it rests on, cited by test (generation and effect) or by episode and contract ID with the relevant figure. Unchanged lines need no entry. This concerns the rationale only and puts no constraint on the instructions.
- Why: Haiku's rationales sometimes misdescribe its own edit, and DeepSeek's rarely use the numbers it can quote accurately. A per-line list tied to rule numbers makes the writer compare its text against the current one line by line before it replies. That is where rewording slips and false claims such as Z's would surface.

# manager_2_g15 (current version 13, other version 14)

## haiku writer: opinion of the judge

**The judge's analysis.** The judge's reasoning is mostly sound, and its best point is the dead-result leak. Episode 6 and episode 8 show several first results below 3 that were simply let close after the run cost was spent. A fresh rescue run has a plausible positive expected value: roughly 0.55 × 18 − 7 ≈ +3 credits per rescue, before accounting for deadlines. I agree that X's rescue rule has a clear mechanism and a contained downside. The two-reading shortcut is also reasonable, since two readings of 6.5 or more are about three noise standard deviations above threshold 5.

I disagree with several parts of the combined instruction set.

- **It stacks many untested changes at once.** The rescue rule, the two-test shortcut, the buyer rule, the plain-bid rule, and the reserve change are all new. The firm's tests measure whole versions, so any one of them could cancel the others. The judge criticises v14 for bundling wording trims, then does the same thing.
- **The buyer rule replacement is the weakest part.** The judge is right that an overdue end with no submission is usually the firm's own failure. But Buyer 2 in episode 6 and Buyer 2 in episode 8 ended several contracts this way, and each failed run cost 7–9 credits. Removing the ban drops a safeguard without any measured substitute. Keeping the ban and adding the rescue rule would test the mechanism more cleanly.
- **Rule 5 has an ambiguity.** "Otherwise test once more, unless both are below 2.5" does not say what happens to a contract with two readings below 2.5. It is unclear whether that contract is rescued or closed.
- **The rescue estimate is rough.** The 55–60% figure ignores reading noise and the deadline risk of a 1–3 day run. It is plausible but should not be read as measured.
- **Rule 1 is a sound fix.** Requiring threshold=5 on every bid addresses the plain bids in episode 8, and the judge's stated reason is supported by the digests.

Y, which returns v13 unchanged, is defensible but gives up a test with a positive expected value. Z mostly re-tests v14, which measured −0.426, and it does not stop plain bids. X is the strongest single revision, and the judge's final set is a reasonable but overloaded merge of X with two of Z's ideas.

## haiku writer: prompt changes

1. **Number the lines of the current instructions and give each line's character count.** Show the text to edit with line numbers and a count per line, with the total. Why: writers must budget a 3000-character limit by hand and often miscount, and numbered lines let rationales refer to exact rules without misquoting them.

2. **Add a short index at the top of the prompt.** List each section (market rules, current instructions, version history, test results, digest notes, digests, request) with one line saying what it contains. Why: writers asked for information the prompt already gave, so a map makes the location of each part explicit without changing what it says.

3. **Replace the version history with a table.** Give one row per version with: version number, generation tested, base version, kept or not kept, measured effect, and standard error. Keep the textual diffs, but state that each diff is relative to the current instructions. Why: the diffs are hard to read in order, and writers have copied untested or lost versions, so a status column makes each version's standing explicit.

4. **Give the rule-level differences for each tested version.** For each version, list the rule numbers that changed relative to the current instructions, in a compact form. Why: rationales have described the current text or the writer's own edits wrongly, and a per-rule list makes the comparison checkable.

5. **Summarise the digests in one table per episode.** Use the same categories for every episode: contracts by outcome, bids placed and accepted, run and test spend, and plain bids. Keep the digests below it unchanged. Why: writers seldom work out totals from the digests, and a shared table lets them compare episodes without multi-step arithmetic over a very long prompt.

6. **Repeat the output specification just before the request.** Restate the required tags, the length limit and how it is counted, the rationale tags, and the plain-text format, as a short list. Why: the request sits far from the top of a very long prompt, and a repeated checklist helps writers keep the requirements in view when they draft.

7. **Put the current instructions in one place, next to the request.** Remove the duplicate copy that appears earlier, or label the earlier copy as a reference only. Why: two copies of the text can lead to editing the wrong one or to confusion about which is current.

## sonnet writer: opinion of the judge

I largely agree with the judge's ranking and with its reading of the evidence.

Agreement:
- X is the only revision with a clear mechanism. The digests show several v13 contracts whose first result read below 3 and were left to close, each losing about 7 credits (episode 6 contracts 11, 27 and 28; episode 8 contracts 30 and 78). A rescue fresh run is plausibly positive in expectation.
- Y is neutral by construction.
- Z largely re-runs v14, which measured -0.426. Its justification misreads episode 8: v14 already had the clause, and the agent ran nothing on the plain contracts. The real flaw was bidding plain at all.
- The judge's point on rule 11 is sound: a buyer can only end an escrow contract when nothing was submitted, so the ban punishes buyers for the firm's own failures.

Disagreement and risks:
- The judge's own instructions bundle many changes at once: the rescue, the two-test shortcut, the buyer rule rewrite, the plain-bid rule, a lower reserve and a slot-priority rule. With a standard error of 0.2-0.3 and 8 seeds, a failure cannot be attributed to any one change. Earlier history (v6, v7, v14) shows that multi-change edits often lose.
- Dropping the buyer ban is a real risk: some buyers do end contracts late, and the judge's evidence for "Buyer 1 did nothing wrong" rests on a single episode.
- "Test once more, unless both are below 2.5" adds a branch a small model may misapply.
- The claimed 58% success chance for a rescue is the judge's own estimate, not something the digests show.
- The character count of about 2920 is unverified, and the length limit is a known failure mode.
- Rule 1's "every bid must set threshold=5" is a reasonable fix for plain bids, though it is an inference about how plain bids arose.

Overall: the direction is right, but X, with its smaller change set, would have been the safer challenger.

## sonnet writer: prompt changes

1. Add a character-count table for the current instructions, giving each line's length and the running total. Put it directly under the "text to edit" section, together with the remaining headroom. Writers miscount by hand; a precomputed per-line count lets them budget additions and deletions without estimating.

2. Add a line-by-line length listing for every shown version's differences: the characters added and removed per change, and the net length of each. Writers can then see how much room a given kind of edit takes.

3. Put a compact "tested results" table near the top of the instructions section. Columns: version, parent it was tested against, measured effect, standard error, kept or not, and a one-line list of what changed. Right now this information is spread across diffs, rationales and a separate test list. A single table reduces lost track and re-submission of versions already tested and not kept.

4. State explicitly, in the test-explanation section, the list of full texts that have already been tested and not kept, with their version numbers. Mark any reply identical to one of them as a resubmission. This is purely factual, and it helps against writers re-submitting old texts.

5. Move the REQUEST and the output-format and length rules to the start of the prompt as well as keeping them at the end. A short header such as "Task: output revised instructions, at most 3000 characters, in these tags" lets a model that loses track of a long prompt keep the task in view.

6. In each episode digest, add a short fixed-format summary block at the top: counts of contracts by outcome, total profit lost on contracts that ended without payment, and the profit of the best contract. This puts the key numbers in one place, since the digests currently scatter them. Make it purely descriptive.

7. Give each section a numbered heading and a one-sentence statement of what the section contains, plus a small table of contents at the start. The prompt is very long, and the labels let a smaller model locate parts.

8. Remove duplicated material: the instructions text appears several times in the prompt (as the current version, inside diffs, and as prior replies). Show it once in full and refer to it by version number elsewhere, which shortens the prompt and reduces confusion over which copy is current.

## opus writer: opinion of the judge

**Ranking.** I agree with the judge's ranking of X, then Y, then Z, and with its reasons.

- X's rescue run targets the one leak in v13's own episodes that has a clear mechanism. In episodes 6 and 8, contracts whose first result read below 3 were let close with days to spare, and each lost about 7–8 credits.
- Y forgoes a positive-expectation test for no saving.
- Z mostly re-runs v14's wording, which just measured −0.426 (standard error 0.23). Its justification misreads episode 8: that agent already ran nothing on the plain contracts it won.

**Criticisms of X that I accept.**
- Rule 9 still requires three readings for a dispute, but the two-test shortcut can leave only two.
- "Test once more" sits awkwardly next to "don't test results below 3."
- 2993 characters leaves no margin.
- My rationale wrongly called episode 8 a v13 episode. It ran v14. The inference still holds because both versions share the dead-result rule.

**Where I partly disagree with the judge's own instruction set.** It bundles about six changes into one challenger, and two of them are riskier than the judge lets on.

1. **Rule 11 replacement ("bid on every buyer").**
   - The evidence is real but thin. In episode 8 the two-overdue-ends ban shut out a buyer who had approved everything.
   - The judge's premise is slightly off. A buyer can also end an escrow contract after a rejection, not only when nothing was submitted.
   - The new rule also drops the "avoid past-due history" filter entirely, which is an untested change.
   - The v11 measurement of +0.001 bundled the ban with another change. It is not evidence that the ban itself is neutral.
2. **The plain-bid fix may cause what it targets.**
   - Plain bids appeared only in the v14 episodes (5 and 8). v14 was also the version whose rule 1 newly discussed accepted plain contracts, and none of the four v13 episodes had a plain bid.
   - A longer rule 1 about plain bids, threshold arguments and rebidding could prime the same behaviour. The leaner v13 wording had no such failures.
   - Making "set threshold=5" explicit is reasonable. Making the plain topic more prominent is not obviously so.
3. **Smaller edits.** Lowering the reserve to 15, adding "skip when both readings are below 2.5", and "submit as soon as it qualifies" (which drops "before the due day") are each plausible.
   - Together with the rules above, they make a negative result impossible to attribute.
   - Given standard errors of 0.2–0.3 and a loop that keeps any challenger above 0, I would rather test X's two mechanism-backed changes plus the rule-9 consistency fix alone.
   - The buyer-rule change could then be tested separately.

**Where I agree with the judge.** Its additions on slot priority by nearest deadline, consistency with rule 9, and submitting rescues "by the deadline" are good refinements of X.

## opus writer: prompt changes

1. **Give exact character counts per line and remaining budget.**
   - Replace the current "Length of each paragraph" note, which lumps 2928 characters into one paragraph, with a numbered list of every line of the current instructions and its exact character count.
   - Add a running total, the line-break count, and the margin to 3000.
   - Do the same for each other version's added lines (counts of + and − lines).
   - Why: both target models miss the limit by estimating counts by hand. Exact per-line counts let them add and subtract instead of guessing.

2. **Number the lines of the current instructions and refer to them by number everywhere.**
   - Use the same numbers in the version differences ("@ after line 5" instead of a truncated quote) and in the final "text to edit".
   - Why: a smaller model that loses track in a long prompt can locate and copy lines exactly, which reduces unintended rewording of kept lines.

3. **Add a "lines ever tested" index.**
   - For each distinct line text that has appeared in any version, list the versions containing it and each of those versions' test results (kept or not, effect, standard error).
   - Mark lines that appear only in versions not kept.
   - Why: writers copied lines from losing versions and resubmitted tested versions without noticing. An index makes that history visible without any advice.

4. **Add an exact-duplicate notice to the version list.**
   - State, next to the versions list, that a submitted text identical to a previously tested version will be compared against it.
   - Optionally give a short fingerprint (a hash or first-line label) for each tested version.
   - Why: this is purely factual and reduces accidental resubmission.

5. **Extend the episode table with contract-level outcome counts.**
   - New rows per episode:
     - plain bids placed;
     - plain contracts accepted;
     - first results with mean below 3, and of those how many had at least 2 days left to the deadline;
     - refinements started, and of those how many were submitted;
     - contracts ended overdue (and by which buyer seat);
     - submissions made after only 2 readings;
     - rejections and disputes;
     - credits lost on contracts not released.
   - Why: the target models rarely compute numbers from the digests. Pre-tabulated counts put the key quantities where a rationale can quote them.

6. **Put the version label on every contract line and memory excerpt.**
   - Add "(version 14)" in each contract header, not only in the episode header.
   - Why: writers (including my reply) misattributed an episode's version. A repeated label prevents that in long prompts.

7. **Add a requirements block at the very top, and repeat it next to REQUEST.**
   - Before the rules, give a short block: what to output, the tags, the 3000-character limit and how it is counted, the ban on participant IDs, and that the reply will be tested against the current instructions.
   - Repeat the same block verbatim next to REQUEST.
   - Why: models that lose track of parts of a long prompt benefit from seeing the task before the material and again at the end.

8. **Shorten or cap the reasoning excerpts.**
   - Keep the contract event logs and the memory excerpts, but cap reasoning to one excerpt per contract per decision point.
   - Or move reasoning to the end of each digest under a clearly marked optional heading.
   - The excerpts are long, repetitive and sometimes inaccurate paraphrases (for example "clears the five-day threshold").
   - Why: cutting low-value tokens reduces the multi-step reasoning burden for smaller models without removing evidence.

9. **Summarize per-seed comparisons for all recent tests.**
   - Generation 14 shows challenger and incumbent scores per seed; earlier generations show differences only. Give every listed generation the same format.
   - Add one line per generation saying which episodes below come from it.
   - Why: consistent formatting makes the test history easier to read accurately.

10. **Add a factual "what changed between the versions played in these episodes" block before the digests.**
    - Show the line-by-line difference between the incumbent and challenger behind the shown episodes (v13 vs v14 here).
    - Why: this lets the writer connect behavioural differences in the digests, such as plain bids appearing only under v14, to the text that produced them, without scrolling back to the version list.

## new Fable session: prompt changes

1. **Replace the paragraph-length sentence in REQUEST with a per-line length table.** The current breakdown ("1: 22; 2: 2928") puts every rule in one paragraph, so it cannot be used. Give each line of the text to edit an ID (title, then L1 to L13), its exact character count with its line break, and a running total, ending with "total 2952; limit 3000; 48 free". Add one sentence on the arithmetic: new length = 2952 − lengths of lines removed + lengths of lines added. Why: both writers go over the limit by estimating; with this table, only the newly written lines need counting.

2. **Print the character count after every "+" and "-" line in the version differences**, for example "[212 chars]". Why: a writer who reuses or drops a line then knows its exact cost against the 48 free characters.

3. **State in REQUEST what the retry message contains**, and make it contain the measured length, the excess, and the per-line counts of the rejected reply. Why: DeepSeek's over-limit replies came with its longest reasoning; a measured figure replaces another round of hand counting.

4. **Merge "VERSIONS" and "TESTS BETWEEN VERSIONS" into one section with one entry per generation.** Each entry shows the challenger's difference from the incumbent it was tested against (not from the current instructions), then the effect, standard error, effect ± 2 standard errors, kept or not, and per-seed values. Note in each entry that the effect belongs to all its changed lines together. Keep the difference from the current instructions as a second, labelled block. Why: for versions 7 to 12 the current layout shows lines that were never what the test measured (their incumbents were versions 3, 8, 9 and 11), and matching diffs to results in another section is multi-step work these writers skip.

5. **Add a "LINE HISTORY" table, one row per rule of the current instructions.** Each row lists every wording that rule has had in any version, including versions 0 to 6 now left out, with the versions that carried it and the result of the test that introduced it, marked "current", "in a kept version" or "only in versions not kept". Say that tests measure whole versions, not single lines. Why: Haiku copies lines from losing versions and Revision Z did exactly that with version 14's rule 1; this makes each line's record visible where the line is.

6. **Add a "REPLIES THAT WOULD REPEAT A TEST" list.** For each earlier version, state "a reply identical to version N would be tested against the current instructions; version N's own test was against version M: effect …". Also state that the comparison with the current text is exact, line by line, and that a kept line reworded in any character counts as a changed line in the challenger. Why: this addresses Haiku's resubmissions and DeepSeek's rewording of lines it meant to keep; both are facts about the process, not about content.

7. **Make every episode header self-sufficient about its version.** Write, for example, "EPISODE 8: VERSION 14 — NOT the current instructions; not kept; differs from the current instructions in rules 1, 2, 3, 6, 7, 10, 11 (see generation 14)". Add the same-seed score under the other version from the generation-14 line, for example "this seed with version 13: 1.123 per task (not shown)". Why: both X and Z attributed episode 8 to the wrong version, and episode scores on different seeds invite comparing versions across seeds.

8. **Add an "ALL CONTRACTS" table across the eight episodes, one row per contract, same columns for all.** Columns:
   - episode, version, buyer seat, contract type, price;
   - day signed, day of first run, day of first readings, first mean;
   - rescue run type if any, its mean, day submitted;
   - due day, deadline day, days from last readings to deadline;
   - outcome, run cost, test cost, number of tests, paid, profit.

   Below it give subtotals (count, total profit) by outcome and by type. Why: Haiku seldom works numbers out and DeepSeek looks numbers up but does not combine them; the judge's key observations needed exactly this cross-episode collation, which the per-episode event lists make laborious.

9. **Add rows to the ALL EPISODES table:**
   - posts by stated terms (escrow threshold 5, threshold 6, plain, none), per buyer seat;
   - your bids by type (escrow or plain) and by price, with acceptances of each;
   - contracts with nothing submitted;
   - contracts ended by the buyer, per buyer seat;
   - posts you did not bid on, split by buyer seat, stated threshold and days to due when first listed.

   For same-seed pairs, print these rows side by side under the pair. Why: episodes 1 and 2 differ mainly in what Buyer 2 posted, and the plain bids of episodes 5 and 8 and the 17 unbid posts of episode 8 can only be found now by reading post lists, one of them subsampled.

10. **Choose reasoning excerpts by event, not only by best and worst profit and even spacing.** Always include the turn's reasoning for:
    - each bid whose type differs from the post's stated terms;
    - the first turn the agent left a fitting-format post unbid;
    - the turn after a contract's readings arrived;
    - the last turn on which a contract that paid nothing could still have taken a run.

    Why: the digests show plain bids and unbid posts in episode 8 but none of the agent's reasoning for them, and the worst contracts there show only 4 or 5 of 17 to 20 turns.

11. **Add a "NUMBERS WORKED OUT FROM THE RULES" sheet after the market rules**, marked as derived and containing nothing new. For each of the four run types alike, give:
    - the chance of quality at or above each half point from 3 to 9;
    - refinement outcomes by starting quality 1 to 9;
    - cumulative arrival-day chances and mean cost.

    Also give the chance that a mean of 1, 2 or 3 manager readings is at or above a given value for a given true quality, and a worked example of the contract-deadline formula. Why: these writers do not derive such figures from 8,000 words of rules; treating all options symmetrically keeps it neutral.

12. **Reorder and add a contents list.** Put at the top a list of sections with approximate sizes and one line on what each contains. Order the sections:
    1. rules, then the derived sheet;
    2. current instructions;
    3. test and line history;
    4. episode and contract tables;
    5. per-episode contract event lists;
    6. an appendix of post lists, memory and reasoning;
    7. the text to edit with the length table, then REQUEST.

    In memory samples, collapse runs of entries from turns with no actions and no notifications into one line ("days 19–25: 14 idle entries"). Why: Haiku loses track of parts of a long prompt and asks for information already given; idle-turn memory repeats the instructions and pushes the evidence apart.

13. **Add a "FACTS ABOUT THE CURRENT INSTRUCTIONS" block just before REQUEST.** It states:
    - version number;
    - tests it has been in, with results (kept against version 11 at +0.141; version 14 not kept against it at −0.426);
    - which episodes above used it, with their scores;
    - which episodes used another version.

    Why: Haiku's rationales misdescribe the current instructions and its own edits; the facts most often misstated then sit next to where the rationale is written.
