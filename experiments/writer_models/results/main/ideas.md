# buyer_0_g12 (current version 11, other version 8)

## haiku writer: opinion of the judge

**Where I agree.** The judge's most important finding is correct. My previous revision (X) said version 11 had dropped the clause about managers who let an escrow expire undelivered. The current rule 8 still contains that clause ("or who let an escrow expire undelivered"), so X's rationale misread the text, and X's change to rule 8 only removed "by 1-2 points." The judge is also right that X is close to a no-op and that Y's core logic holds. Approval pays the same as auto-release, so a second or third reading on a submission that will be approved cannot change the outcome. Under the base rule, rejection needs a 5-reading mean at or below 3.5, so almost every submission is approved anyway. Testing mostly costs credits, and the one bad rejection came from a 4.2 mean that the rule should not have allowed.

**Where I disagree or have doubts.**
- The judge's estimate of about 34 credits lost to day-late approvals is probably overstated. A test result arrives at the start of the next turn. If a buyer tests in round 1 or 2 and approves later the same day, nothing is late. Lateness only happens when a test in round 3 pushes approval into the next day, as in contract-39. The loss is real but smaller and concentrated in that case. The judge's table should be read as an upper bound.
- The judge's saving estimates for Y (about 0.4 credits per task) and for the judge's own rule 6 (about 0.65) differ. Both are small. Against a per-task score standard error of roughly 0.7 to 1.5, neither can be confirmed by one test, so the rule should be tested rather than trusted.
- The judge's new rule 6 approves any single reading of 3.5 or more without escalation. That is decision-equivalent to the base rule in most cases, but it removes the second reading that protects against a single low noisy reading. A reading of 3.5 to 5 on true quality 6 to 7 happens with noise of 2, so the protection is worth something. I would keep the escalation threshold at 5 rather than 3.5, or at least test it.
- Rule 13 in Z is ambiguous. Read one way it endorses bids of 15 on worth 40 to 44, which roughly break even. Read the other way it is a "do not post" rule. I would not adopt it without a clearer wording.
- The judge's "approve at once when due today or past due" is sound. Approval on the due day is on time, and skipping the test there avoids the one-turn delay.

**Overall.** The judge's analysis is careful and mostly evidence-based. I would take its rule 6 idea for the due-day case, keep the 5-reading escalation, and test the rest against version 11, since the judge's gains are too small to confirm from eight seeds.

## haiku writer: prompt changes

1. Put the current instructions in a delimited block with line numbers (for example "1." through "12."), so that line-level edits and "copy each line you keep exactly" can be checked against the text without counting by eye.

2. State the character limit and how it is counted (for example, whether spaces and line breaks count), and state whether the instructions are cut or rejected when they exceed it.

3. Label the sections of the request clearly as: (a) the task, (b) the current instructions, (c) the record of earlier versions and tests, (d) the digests, (e) the output format. Put each section under its own heading in the same order every time, so that the writer does not have to infer which text is an earlier draft and which is the current version.

4. Say plainly whether the "previous reply" and the "follow-up" sections are the writer's own earlier output or the output of other writers, and whether the writer will see the judge's comparison. A writer who cannot tell its own prior text from others' text may misattribute changes (as happened with the rule 8 clause).

5. In the digests, give each contract a fixed set of fields in the same order: contract ID, manager, price, escrow threshold, signing day, deadline, due day, submission day, decision day, release day, days late at release, readings with their count, outcome, and value and profit. The current digests vary in which fields they include and in how the timing is stated.

6. Add a single per-episode summary table with the same columns for all eight episodes (score per task, spend on escrow fees, tests, and refunds; value obtained; number of contracts; number of late releases). Currently the totals must be assembled from prose.

7. Give the timing rules for tests and results explicitly, in one place: when a test result arrives relative to the turn it was requested in, and when auto-release happens relative to submission. The market rules describe these, but the digests show that writers reason about timing in different ways.

8. For the version history, use one format for every entry: version number, generation, which version it was tested against, the measured effect per task and its standard error, the number of seeds, and whether it was kept. Include the rationale of each version beside its result rather than in a separate paragraph, so the writer can see both together.

9. Include the reasoning excerpts for a fixed sample of contracts, such as the first two and last two contracts of each episode, in addition to the best and worst by profit. The current selection shows only extremes, which may give a skewed picture of how the agent decided.

10. Give the standard error and the number of seeds for the comparison alongside each measured effect, and state what effect size the test can and cannot distinguish. This is information about the evidence, not guidance on what to change.

## sonnet writer: opinion of the judge

Where I agree with the judge:
- Its diagnosis of the day-late approval leak is the strongest finding. Value is counted from the day the buyer receives the result. Several digests show a submission arriving on the due day, the agent testing, and then approving the next day at a 20% loss. None of the three revisions addressed this, and it is evidence-based.
- It is right that Revision X rests on a misreading. The "let an escrow expire undelivered" clause was already in the current text, so X's rationale is wrong. The lost dispute was a rejection at a mean of 4.2, which the existing 3.5 bar already forbade, so moving the bar to 3.0 would not have changed it.
- Ranking Z's rule 13 as marginal is fair. Rule 3's price cap already covers those cases.
- Keeping v11 as the base is sensible, given that the restrictive changes in versions 6, 7, 9 and 10 all tested worse.

Where I disagree or have concerns:
- The judge's own rule 6 is the riskiest change it makes. It approves after a single reading of 3.5 or more. A single reading has a standard deviation of 2, so this is a weak filter. That may be acceptable because approval is the default anyway. But the escalation branch (below 3.5, then test to 5 readings) reintroduces the pattern from versions 9 and 10 that tested worse. It also rests on the claim that first readings below 3.5 only came from results of true quality 5 or more. That claim is drawn from a handful of cases and is not strong evidence.
- The judge's loss figures (about 34 credits across six contracts) are back-calculated and approximate. Some of those delays may not have been avoidable, for example when the submission arrived in the last round. The rule "approve at once if due today" is still plausible, but its benefit is probably smaller than claimed.
- Approving untested submissions means managers who deliver low quality on due-day submissions get paid in full. That is a real downside the judge does not weigh.
- The judge dropped Z's rule 13 and kept its payment-wording trims. That is fine.
- Overall, the judge's ideas are reasonable and better reasoned than the three revisions. The final set is untested, and the combination of fewer tests and faster approval could cost more than it saves if quality varies across managers.

## sonnet writer: prompt changes

1. Add a short table near the top of the prompt listing each version's measured test score and standard error in one place, sorted by version. Currently these are scattered across prose sentences, and the noise in them (standard errors often as large as the effects) is hard to see. A single table helps the writer judge which differences are meaningful.

2. Give the per-episode outcome summary in a uniform block, with fields such as score, tasks, tests spent, escrow fees lost on contracts that ended undelivered, and arbiter fees. Currently the writer has to total these from the long contract lists. A uniform block makes cross-episode comparison easier and puts the same facts in the same place.

3. For each contract in the digests, add the day the result was received and the due day beside the contract's deadline. Lateness losses are currently only recoverable by back-calculating from the value and worth. Showing the dates directly gives the writer the information needed to see where value was lost.

4. Label which episodes ran the current instructions and which ran an older version (for example "current" versus "older version 8") directly in each episode heading. Add the number of episodes per version at the top. This helps the writer weight the evidence correctly. Four episodes ran the current version and four ran version 8, and the headings currently make that easy to miss.

5. Reduce repeated material: the reasoning excerpts for each contract are long and often repeat the same turns across several contracts, and the memory sections repeat nearly identical text. State once how many excerpts and memory snapshots are shown and cap their length. This leaves more of the prompt for the outcome and contract data.

6. State the character count of the current instructions and the 3000-character limit in the same place, at the start of the REQUEST section, rather than in two separate places. This reduces the chance of an over-length reply and a wasted retry, which happened in this case.

## opus writer: opinion of the judge

**Where the judge is right**

The judge's strongest contribution is the day-late approval leak, which I missed entirely. I checked its figures against the digests and they hold.
- In episode 7, contract-39 was submitted on its deadline day (19). The buyer approved it on day 20, and the 50.84 value implies an on-time value of about 63.5, which is a true 20% loss.
- Contract-8 and contract-45 in episode 7, contract-28 in episode 6 and contract-22 in episode 8 show the same pattern.
- The rules say value counts from the day the buyer receives the result. Testing a submission that arrives on the due day, then approving it a turn later, therefore costs a fifth of its value. At roughly 34 credits over the eight episodes, this is a larger leak than the test spend I was targeting. "Approve at once if due today or past due" follows directly from the rules and is a good idea.

The judge is also fair to my revision.
- My saving of about 1 credit per task was overstated. With a noise of 2, a first reading below 5 is common at true qualities of 6 to 7, and each such case costs five tests.
- My escalation produces five-reading samples near 4, which is where the one lost dispute came from.
- Moving the escalation cut-off to 3.5 makes escalation rare. In the digests, the low first readings (3.3, 2.5, 3.5) all came from results whose implied true quality was 5.9 to 6.9, so the cut-off is consistent with what we saw.

Its reading of the other two revisions is accurate.
- X's rationale wrongly claims it restores a clause that the current text already contains.
- Z's rule 13 duplicates rule 3's 25% cap, which the agent had simply ignored.

**Where I have reservations**

1. **The judge's text bundles several untested changes.** It combines immediate approval, a single test, a 3.5 cut-off and trimmed wording. History shows multi-part challengers (versions 9 and 10) testing worse. If the result is negative, the bundle cannot tell us which part caused it.
2. **Tests also serve manager tracking.** Rules 3 and 8 depend on each manager's tested mean.
   - With one reading of noise 2 per contract, plus no reading at all on due-day approvals, those means become noisier.
   - The "below 6 over 3 contracts" cut-off could then fire or fail on noise.
   - The judge mentions tracking but does not weigh this cost.
3. **Low-quality submissions slip through.** A single reading of 3.5 or more approves a true quality-3 result about 40% of the time. That pays 15 for almost no value.
   - The digests suggest managers rarely submit that low, so the cost is probably small.
   - Still, it is a real cost, and the judge's text gives no backstop for it.
4. **Unaddressed upside.** Many bids of 15 on tasks worth 47 to 55 were declined under rule 3. Manager 2's realised quality of about 7 might have made them profitable. No revision, including the judge's, looks at this.

Overall, I agree with the ranking Y, Z, X, and the judge's instruction set is probably better than mine because of the due-day fix.

## opus writer: prompt changes

1. **Show the timing of each contract.** In each contract entry, add:
   - the task's due day, which is currently not shown, so it has to be inferred from the deadline;
   - the day and round of each submission;
   - the day and round of each approval;
   - the on-time value next to the value actually received, with any lateness reduction stated explicitly.

   The largest leak in these markets, day-late approvals, only became visible through arithmetic that writers can easily skip.

2. **Add a per-episode summary table.** It should list:
   - the number of tasks posted, contracted, left unfilled and past due;
   - the number of bids declined, with their prices and the reason recorded in memory;
   - the number of tests;
   - the number of decisions where the test readings changed the action taken.

   This lets writers weigh costs and missed opportunities quantitatively instead of guessing.

3. **Show each result's implied true quality.** Give the quality implied by value and worth alongside the buyer's readings and the manager's stated quality. Writers can then judge test noise and managers' honesty directly.

4. **Pair episodes that share a seed.** Label episodes run on the same seed under different versions, for example episodes 1 and 5, and 3 and 6, and present them side by side. Version differences can then be attributed to the version rather than to luck.

5. **Show each version's diff against its parent, with tests in one lineage.**
   - Show each version's diff against the version it was tested against, not against the current text.
   - Give each version's test result next to it, as a single lineage.

   Diffs against the current text made writers misread which clauses already exist, as Revision X did.

6. **Broaden the reasoning excerpts.** Beyond the best and worst contracts by profit, include excerpts from:
   - turns where a submission arrived on or after its due day;
   - turns where a bid was declined.

7. **Give the character count and limit beside the current text.** Writers then do not need to compute them.

## new Fable session: prompt changes

1. **Show the task's due day, the timing of each event and the lateness loss in every contract entry.**
   - What to change: each contract entry now gives only "deadline day N", which is the contract deadline and can be later than the task's due day. Add the task's due day, the day and round of each event (submitted, each test requested, each reading returned, approved, rejected or released), the day the buyer received the result, days late, the on-time value, and the value actually obtained.
   - Why: the lateness cost is invisible in the current digests. The judge had to back out on-time values by hand to find about 34 credits lost on six contracts received a day after the due day. None of the three writers saw this, because the entries only show a final "value to you". With the figures printed, a writer can see what happened and when without reconstructing it.

2. **Add each result's quality as implied by its value, next to the buyer's readings.**
   - What to change: the value shown already fixes the result's quality through the value formula, so print it, for example "readings 8.3, 6.6; quality implied by value 5.7". State that readings are listed in the order taken. Where an arbiter ruled, keep its reading on the same line.
   - Why: writers set or kept numeric cut-offs on readings without being able to compare readings with what the results turned out to be. The comparison is derivable but takes arithmetic on every contract, so nobody did it.

3. **Add a per-task table to each episode covering every task that arrived, not only contracted ones.**
   - What to change: for each task, list the arrival day, worth, due day, day posted, every bid received (manager alias, price, form, threshold, round first visible), and the outcome. Outcomes are: contracted (with contract ID), bids seen but none accepted, no bids, withdrawn, or returned to the queue after an ended contract and never re-contracted.
   - Why: the digests list only contracts. Episode 1, for example, had 21 tasks but 18 contracts, and the uncontracted tasks appear only in scattered memory notes. A writer cannot see what the current acceptance rules passed up or what bids were on offer, so the effect of any rule about posting or accepting can only be guessed.

4. **Add a full accounting block per episode, and one summed over the eight episodes.**
   - What to change: break down the score as value obtained, prices paid, setup fees on released contracts, setup fees on contracts that released nothing, test credits (with number of readings and number of submissions tested), arbiter fees, tokens, and the difference between on-time and obtained value. Add counts of tasks arrived, contracted, released on time, released late, ended undelivered and never contracted, and of approvals, automatic releases, rejections and disputes won or lost. Also state the formula behind "your profit on it"; it appears to be value minus price minus setup fee minus that contract's test credits, but the prompt never says so.
   - Why: writers estimated these totals by eye and got them wrong; one rationale claimed a saving of "about 1 credit per task" that the judge recomputed as about 0.4. A complete ledger lets a writer size any change against the actual amounts.

5. **Say which episodes share a seed and what else was held fixed.**
   - What to change: episodes 1 and 5 appear to be the same market under versions 11 and 8 (same starting balance, tasks, worths and due days), as do episodes 3 and 6; the prompt never says so. Label the pairs explicitly and place paired episodes next to each other. Say whether the other participants and their instructions were identical within a pair, and whether these eight episodes are the generation-11 test or separate runs.
   - Why: paired episodes are the only direct evidence of what a wording change did to behaviour in the same market. Without the labels, the two halves read as eight unrelated markets.

6. **Present each version as a diff against the version it was derived from, and give the current version its own change list.**
   - What to change: versions are now shown as diffs against the current instructions, with "-" marking a line of the current text and "+" a line of the older version. Whole 300–500 character rules are repeated for one-clause differences, and version 11 has no diff at all. Instead, show each version against its base (the incumbent it was tested against) at clause level, with "-" meaning "in the base" and "+" meaning "in this version". Under version 11, list exactly which clauses differ from version 8. Put each version's test result (effect, standard error, kept or not) directly under that version rather than in a separate list.
   - Why: one writer's rationale said the current text had dropped a clause and that the revision "restored" it, when the clause was present and the diff was otherwise near-empty. The reversed orientation and the missing diff for version 11 invite that misreading. A base-relative view also makes it possible to see which specific changes the negative tests were measuring.

7. **Label earlier rationales as unverified statements by earlier writers.**
   - What to change: add one line before the versions saying that each rationale was written by the writer of that version, before its test, and has not been checked against the text or the results.
   - Why: the rationales assert things about the text and about past episodes; the misreading in change 6 started from one of them. Writers should know what status those statements have.

8. **Explain how a test is run and how the next version will be judged.**
   - What to change: state what "measured effect per task" means (difference of what, averaged how, over which 8 seeds). Say whether the same seeds are reused across generations and whether other participants' instructions are fixed during a test or are also being revised between generations. Give the rule that decides "kept" or "not kept"; version 11 was kept at +0.364 with a standard error of 0.760, so the rule is not obvious. If available, add the per-seed effects for each test.
   - Why: writers cited the test results as proof for or against whole versions without knowing how much weight an 8-seed difference carries or what the keep rule is.

9. **Say what the manager aliases mean and what the managers are.**
   - What to change: state whether "Manager 2" in one episode is the same agent, with the same instructions, as "Manager 2" in another, or whether the alias is only positional. Say whether managers and the other buyer are AI agents with instructions of their own, and whether those will be the same in future markets. Include the manager-side rules the buyer's rules leave out, namely what a run costs, what delegating to the employee costs, how a result's quality arises, and what "out of business" means.
   - Why: writers reasoned about prices, undelivered contracts and manager records across episodes without knowing whether those records transfer to future markets or what delivering costs a manager.

10. **Rebalance the reasoning excerpts.**
    - What to change: the excerpts cover only the two best and two worst contracts per episode, and include long runs of near-identical idle turns (for example "22 of 46 turns" repeating that a task is past due). Collapse repeats into one line with a count. Use the space to show the agent's reasoning at a fixed sample of other decision types: turns where bids were seen and none accepted, turns where a submission arrived, and turns on contracts that ended with nothing delivered. State how the sample was chosen.
    - Why: the excerpts show how the agent read the instructions only for outcomes at the extremes. Decisions that never became a contract, or that became an average one, show nothing of how the instructions were applied, and those make up most of the turns.

11. **Move the request and its constraints to the top, and add character counts.**
    - What to change: repeat the REQUEST immediately after the opening paragraph, including the 3000-character limit, the ban on naming participants and the output format, and keep it at the end as well. Say how characters are counted, what happens to text over the limit, and give the character count of each line of the current instructions.
    - Why: the prompt is very long and the task and limit appear only at the end, so the digests are read before the writer knows what the text must fit into. The current text is at 2953 of 3000 characters, and each writer had to work out the room available line by line.

# buyer_0_g18 (current version 17, other version 13)

## haiku writer: opinion of the judge

**Where I agree with the judge.**

- The judge is right that the largest visible loss is forgone work, not bad contracts. Episode 5 is the clearest case: 3 of 13 tasks contracted, and bids of 15 on tasks worth 53-67 were declined on percent-of-worth caps. Most of the profitable episodes ran on tested managers with high-quality results, which suggests the caps are costing money.
- The judge's point that rule 3 (not rule 6 or rule 4) is the main lever is sound. Replacing percent-of-worth caps with the margin test is consistent with the evidence that delivered results averaged roughly quality 7.
- The judge correctly flags Revision Z as a regression. Its rationale says "the one edit is to rule 6", but the diff also reverts rule 4 and removes the payment-log check, the arbiter-fee rule, and other lines. That is a misdescription, and it matters because the writer's own rationale is what later readers rely on.
- Shrinking the quality estimate toward 7 for short histories is a reasonable response to two-reading noise. The judge's arithmetic on the resulting price caps is plausible.

**Where I disagree or am less sure.**

- The judge's Revision X is the largest untested change and it removes the percent-of-worth caps entirely. The evidence for that is mostly from episodes that happened to go well. Episode 5's losses (for example, a manager averaging about 4 to 5 and a late-approved result) were real. Removing all caps could let low-quality managers absorb more setup-fee exposure. The judge notes this risk but does not weigh it well.
- The judge's ranking leans on "realised value about 45% of worth," but that figure comes from released results and ignores the expected loss from undelivered escrows, which cost setup fees in several episodes. The judge's estimate of profitability for declined bids is therefore a bit optimistic.
- The judge's final instructions are a hybrid that is not one of the three tested versions. The judge's own changes (approval timing, approve-at-4.5, one-open-contract cap for non-deliverers, rejection ban kept) are plausible but are untested together. Stacking several untested edits makes it hard to attribute any test result. The judge's own rationale admits they are untested, and that is a real cost given the sequential testing design.
- The judge's approval-at-4.5 rule conflicts with rule 6's spirit. Approving at a mean of 4.5 on two readings risks paying full price for a result worth about 0.1 to 0.2 of worth, which the digests show happened (contract-5 in episode 1, contract-9 in episode 4). The judge describes this as "test waste" reduction, but it is actually a change in payment decisions.
- The judge's rule that approval must happen by round 3 of the due day is a good catch on timing, but I would want to confirm the claim that value counts from approval day before relying on it. The rules say value counts from the day the buyer receives the result, which supports the judge.

**Overall.** The judge's diagnosis is better than the three revisions' edits. I would prefer Revision X's rule 3 change with a tested cap, and the judge's timing fix, tested separately. The combined package is probably an improvement, but the judge is overconfident about it.

## haiku writer: prompt changes

1. **Show the score effect of past edits in one place.** Add a compact table to the writer's prompt listing each prior version, its change, and its measured effect with standard error. The current prompt gives this as a long list, which makes it hard to see which rules were actually tested and which were kept on noise. Why: a writer can then separate tested changes from untested ones and judge risk directly.

2. **Give the per-task economics as explicit numbers.** For each recent episode, state task count, contracts signed, contracts declined, and the value and cost of each released result (already present) in a single summary block before the contract details. Why: writers currently have to derive these totals from scattered per-contract entries, which is where the forgone-work and setup-fee patterns were missed or misread.

3. **Separate expected loss from realised outcomes.** Add a field to each contract entry that records the setup fee and the outcome category (released, ended, rejected, disputed), grouped together. Why: the digests show undelivered escrows as a recurring cost, but they are spread across entries, so their total effect is hard to weigh against declined work.

4. **Label which rules each version changed in the rationale list.** Where prior rationales describe edits, require a fixed field such as "changed rules: 3, 6" alongside the rationale. Why: one prior rationale described a single-rule edit that actually changed several rules, and a standard label would make such mismatches visible to the writer and to the judge.

5. **Fix the character limit's stated basis.** State whether the 3000-character limit counts spaces and whether the current instructions' length (2960) is measured the same way. Why: several revisions were trimmed to fit an unclear limit, which pushed edits into deleting unrelated rules.

## sonnet writer: opinion of the judge

The judge's main insight is sound. Episode 5 (version 13) contracted only 3 of 13 tasks and scored -3.61, while episode 1 (version 17, same seed) contracted 7 and scored 38.73. Many declined bids of 15-18 on tasks worth 45-67 would have returned about 45% of worth at roughly quality 7. So Revision X, which targets forgone work by dropping the percent-of-worth caps and shrinking estimates toward 7, is the one revision aimed at a loss of several credits per task. Ranking X above Y and Z is reasonable. The judge also correctly notes that Z's rationale understates its diff: Z effectively reverts to version 16, which tested worse than the incumbent. Y is a near-neutral edit.

Where I'm more cautious about the judge's own instruction set:
- Rule 3's "average of 7 and tested mean" is a large untested change. Several episodes show managers whose true quality sits near 5-6 (contracts released at about 12-19 value on prices of 15), and the 50% shrinkage toward 7 will keep taking those at the margin. The 5-credit margin helps but is thin.
- The new rule 6 mixes two changes. Approving by the due day is a plausible gain, since value counts from the approval day and lateness costs 20% per day. But the rule that approves at a mean of 4.5 or more lowers the bar from 5.5, and it sits on top of the shrinkage change. Stacking several untested changes makes any measured effect hard to attribute, and past tests here show the noise is about ±0.7-0.9 per task.
- Relaxing the unproven-manager cap to a cap of one for those who let an escrow expire is defensible, but the evidence is thin (one episode).
- The judge was correct to keep the arbiter-fee sentence.

Overall: the direction is right and the judge's ranking is sound. The final text bundles too many untested changes, and a more conservative version would have been closer to X.

## sonnet writer: prompt changes

1. Add a short "How to read the evidence" section stating the measured standard errors of past tests and that differences under about one standard error are indistinguishable from noise. This lets the writer judge how much weight each past result deserves, without suggesting any content.
2. Put a compact table of all tested versions at the top of the history section: version, one-line summary of its change, and test result with standard error. Currently this is spread across long diffs and a prose list, so a writer has to reconstruct which changes were tested and which were not.
3. Give each episode digest a small header listing the version, score, tasks arrived, tasks contracted and tasks declined. Contracted versus uncontracted counts are only visible by counting contracts, and the digests currently show only contracts that were made.
4. Where episodes share a seed across versions, label them with the seed or pairing explicitly (for example, "same market as Episode 5"). A writer then doesn't have to infer comparisons from matching task numbers.
5. Add to the digests a per-episode summary of declined bids: how many were declined, at what prices, and on which tasks. Today the declined opportunities appear only in memory snippets and reasoning excerpts.
6. State the character count in the instructions section once and require no repeated warnings. Also provide the current text's exact length and the limit together, so writers do not overshoot (two earlier replies were rejected for length).
7. Order the prompt so the request and constraints appear before the long digests as well as after them, with a short checklist of the output format. This reduces format errors on a very long prompt.

## opus writer: opinion of the judge

**Where I agree with the judge**

1. **The main diagnosis.** The largest recoverable loss in these digests is forgone work, not bad contracts.
   - Episodes 1 and 5 share a seed: the same task worths and the same result labels, such as R-d50 and R-346. Version 17 contracted 7 of 13 tasks and scored 38.7. Version 13 contracted 3 and scored -3.6.
   - Realised value across released escrows averages roughly 42–47% of worth, which is about quality 7.
   - So a 15–18 bid on a task worth 50 or more is usually profitable.
   - The judge checked this against the contract values rather than taking my rationale on trust. That is the right method.

2. **Revision Z.** Z's rationale says "the one edit is to rule 6", but its diff also reverts rule 4 to the version 16 wording. That reversal undoes the one change version 17 was kept for. Z's other trims recreate a text close to versions 15 and 16, which both lost their tests.

3. **The "by 1–2 points" overstatement claim.** The digests do not support it. Stated qualities mostly match the managers' own means, and buyer readings scatter around them as two noisy readings should.

4. **Approval timing.** The rules say an escrow result's value "counts from the day the buyer receives it", and approval is that day. Agents accept bids only when the deadline is no later than the due day, so the contract deadline equals the due day. A submission made on the due day and approved the next day therefore loses 20% of its value.
   - Examples: episode 1 contract-5 (submitted day 11, approved day 12), and contract-10 in episodes 3, 6 and 7 (submitted day 12, approved day 13).
   - The digests do not print each task's due day or lateness, so I cannot confirm the size of the loss. The rule text does support the mechanism, and I missed it.

5. **Keeping the arbiter-fee rule.** Episode 4 paid 7.50 and recovered 22.48 of value, so keeping the rule is correct. Y and Z deleted it only to save characters.

**Where I disagree or have reservations**

1. **The judge's account of rejections is incomplete.**
   - The judge says the one rejection lost its dispute. There were two.
   - In episode 1, contract-5's R-919 was rejected at a mean of 3.9 on four readings, against the rule. The manager did not dispute. It resubmitted a refined R-98b that read 7.05, and the buyer approved it on time.
   - In episode 5, under version 13, the same result was approved and the contract lost 8.56. In episode 1 the same contract lost 7.48, so the refined result recovered only about 1 credit. Still, the direction is the opposite of what the judge assumed.
   - The judge's rule 6 lowers approval to 4.5 and keeps a hard ban on rejection. That makes mediocre work even easier to pass. The evidence on rejection is thin and mixed, and the explicit prohibition is version 16's wording, which tested at -0.52 ± 0.68.

2. **Stacked changes.** The judge stacked several untested changes on top of my rule 3:
   - an approval threshold of 4.5;
   - approve first and test afterwards;
   - a non-deliverer cap in place of the ban;
   - "accept the first round you can";
   - dropping "Test only decisions that matter".

   Each is defensible on its own. Together they raise variance and make the next test hard to interpret.

   "Approve at once and test afterwards" also makes the reading useless for that decision. It still feeds the manager's tested mean, but the rule should say that is what the reading is for.

3. **Character count.** The judge reports "about 2,900 by hand count". My own first reply failed by 37 characters, so a hand estimate is risky.

4. **Risks of my own Revision X.** The judge ranked X first, and I accept the ranking. But X has weaknesses the judge only partly named:
   - The 50/50 shrinkage toward 7 never lets a long record dominate. A manager tested at 5 over five contracts would still be estimated at 6.
   - Removing the price caps removes a guard against one manager raising prices once it sees acceptance.

   I would still back X's direction. The judge's final set improves on X in timing, but its rejection and approval edits should have been left out or tested separately.

## opus writer: prompt changes

1. **Add a summary table at the top of the digests.** Give one row per episode with these columns:
   - version;
   - seed or pairing ID;
   - tasks arrived, contracted, and left uncontracted;
   - score and score per task.

   State explicitly which episodes share a seed. Episodes 1 and 5 are the same market, but a writer has to infer that from matching result labels. Paired comparisons are the cleanest evidence available, and writers should not have to discover them.

2. **Add due-day and lateness fields to each contract entry.** Include:
   - the task's due day;
   - the day the result was received or released;
   - days late;
   - on-time value next to realised value.

   At present only the contract deadline is shown. Writers and judges cannot tell whether value was lost to lateness, so the approval-timing question above could not be settled from the data.

3. **Add a section per episode on uncontracted tasks.** For each task never contracted, list:
   - worth and due day;
   - every bid received (manager label, price, plain or escrow, threshold, the day it became acceptable);
   - the day the agent last could have accepted on time.

   Evidence on declined work currently has to be pieced together from memory snapshots and reasoning fragments.

4. **Report implied quality and per-manager aggregates.** Next to each released result's value, show the implied true quality, which can be back-computed from value, worth and lateness. Add a per-episode table for each manager:
   - contracts;
   - releases and expiries;
   - mean of buyer readings;
   - mean implied quality.

   This lets a writer compare how noisy buyer readings are with actual outcomes without doing the arithmetic by hand.

5. **Show every version in full and state its parent.** Give each version's full text, or a diff against the version it was tested against, and name the incumbent for every test. Versions 10–16 are currently shown as diffs against version 17, which makes their lineage confusing. Writers can then see exactly which wording was tested and rejected.

6. **Add per-seed results to each test entry.** List the per-seed score differences, not just the mean and standard error, and say whether any of those seeds appear in the digests.

7. **Give exact length information.** State the exact character count of the current instructions, as the prompt already does. Also state precisely how characters are counted: whether newlines are included, and whether the rules are counted. A writer then has a reliable budget.

8. **Number the lines of the text to edit.** Number each line (L1, L2, …) and show the per-line character count. Edits and diffs become easier to target and to check against the limit.

9. **Widen the reasoning excerpts.** Besides the best and worst contracts, include excerpts from turns where bids were accepted or declined, and from turns where approve or reject decisions were made. Label each excerpt with its decision type. Showing only best and worst contracts hides the decision points that produced foregone work.

10. **Order the sections for comparison.** Put the market rules first and the current instructions and version history next. Then the tests, then the summary table, then the digests grouped by seed pair, rather than by version. Paired episodes would then appear next to each other.

## new Fable session: prompt changes

1. **Add a "TASKS" table to every episode digest, placed before "CONTRACTS", with one row for every task that arrived, whether or not it was contracted.**
   - Columns: task ID, worth, arrival day, due day, day posted, every bid received (manager, price, form, threshold, the day it was first visible and the day it was withdrawn if it was), and final status (contracted with contract ID, never contracted, post withdrawn, or returned to queue after an ended contract).
   - Add a line to "OUTCOME" such as "13 tasks arrived: 7 contracted and released, 0 ended undelivered, 6 never contracted."
   - Why: the digests currently itemise only contracts. What happened to the other tasks can be recovered only from scattered memory snippets and reasoning excerpts; in episode 5, for example, 10 of 13 tasks appear nowhere as entries. A writer can weigh all outcomes only if all of them are listed in the same format.

2. **In each contract entry, add the task's due day, the day the result became the buyer's, the days late and lateness factor applied, and the true quality of the released result.**
   - Give the true quality directly, or state that it equals 1 + 9 × sqrt(value / (worth × lateness factor)) and print it.
   - Why: entries show "deadline" (which can differ from the due day) and "value to you", so the writer must back-compute quality and cannot tell whether a value was cut for lateness. Printing these lets the writer compare the agent's readings, the stated quality and the real quality, and see lateness losses, without doing arithmetic over dozens of contracts.

3. **Label which episodes were run on the same seed and say what "same seed" holds fixed.**
   - For example: "Episodes 1 and 5 share seed A: same wealth share, same task arrivals, worths and due days; the other participants are/are not the same agents with the same instructions."
   - Group the digests by seed (version 17 next to version 13) instead of by version.
   - Also say whether labels such as "Manager 2" refer to the same underlying counterparty or counterparty instructions across episodes, or are arbitrary per episode.
   - Why: the eight digests appear to be paired runs, but the prompt never says so. A writer who doesn't notice the pairing can't separate the effect of the instructions from the luck of the market. A writer also can't know whether regularities across episodes (such as a manager label's price) can be relied on.

4. **Add a compact summary table before the first digest, with one row per episode and a subtotal row per version.**
   - Columns: version, seed, tasks arrived, tasks contracted, results released, contracts ended undelivered, total worth of arrived tasks, value obtained, escrow prices paid, setup fees, test costs, arbiter fees, score, score per task.
   - Why: the same figures are currently spread over eight "OUTCOME" blocks in differing wording. One table lets the writer see where score was gained and lost across versions before reading thousands of lines of detail.

5. **Restructure "VERSIONS" and "TESTS" into one chronological list, with each version diffed against the incumbent it was tested against.**
   - For each version give: the incumbent it was tested against, a diff from that incumbent to the version (lines labelled "incumbent text" and "this version's text" instead of "-" and "+"), its rationale, and its test result, standard error and kept/not kept.
   - Add one line stating the lineage of kept versions (for example 0 → 1 → 4 → 5 → 8 → 11 → 12 → 13 → 17).
   - Add a note that text from versions not in that lineage is not part of the current instructions.
   - Why: every older version is now shown as a diff against the current text, with "-" meaning current text and "+" meaning the old version's text. That reads backwards, repeats the same long rule 3 line seven times, and makes it easy to mistake wording from a rejected version for current wording. Test results sit in a separate list, so the writer has to cross-reference to learn which wording was tested and how it fared.

6. **Describe how a test is run and how the new revision will be evaluated.**
   - State: how many markets per seed; whether challenger and incumbent run on the same seeds; that "effect per task" is the difference in score per arrived task; what decides "kept"; and which version the new revision will be tested against.
   - Why: the writer sees effects and standard errors but has no description of the procedure behind them. That makes it hard to judge how much weight the eight digests and seventeen test results deserve.

7. **Change how reasoning excerpts are selected and trimmed.**
   - Keep the best and worst contracts. Add, for a sample of tasks that were never contracted, the turns in which the agent considered their bids.
   - Add any turns in which an action the agent took can be shown mechanically to differ from a literal threshold in the instructions it was running. List these separately under a heading such as "ACTIONS THAT DID NOT MATCH THE INSTRUCTIONS' TEXT".
   - Collapse runs of turns with no decision (the many "nothing is open, no action" excerpts) into one line such as "days 20-25: 14 idle turns mentioning it".
   - Why: a large share of the excerpt space is idle-turn filler. The reasoning behind decisions on uncontracted tasks, and behind departures from the text, appears only by accident. The writer needs to see how the agent read each rule in all kinds of decisions to know which wording was understood as intended.

8. **Add a small per-manager table to each episode.**
   - Columns: bids made and their prices, contracts received, results released on time or late, contracts never delivered, mean true quality of released results, mean stated quality, and mean of the buyer's readings.
   - Why: the writer currently has to rebuild counterparty behaviour by hand from contract entries and from the agent's own, sometimes inconsistent, memory notes.

9. **Give exact length information next to the text to edit.**
   - State how the 3000 characters are counted (whether the title line and newlines count), what happens to a revision that goes over, and the character count of each numbered rule of the current instructions.
   - Why: the current text is 2960 characters, so any edit is a budgeting exercise the writer must do by hand-counting. Past rationales show wording being cut only "to fit". Exact counts let the writer spend the budget deliberately and avoid accidental overruns or unintended deletions.

10. **In "REQUEST", state how the output is processed.**
    - Say that the submitted text replaces the current instructions in full, and that it will be diffed line by line against the current instructions.
    - Say that the rationale is stored alongside that diff and shown to later revisers (as the past rationales are shown here).
    - Why: knowing that every differing line is recorded as a change, and that later revisers rely on the rationale to understand it, tells the writer what the rationale is for and why it should account for every line that differs. This says nothing about what the instructions should contain.

# buyer_1_g11 (current version 7, other version 9)

## haiku writer: opinion of the judge

**Where I agree.** The judge's diagnosis is largely sound and is grounded in the digests. The clearest point is the lateness leak. Under version 7, a gray-zone submission is left to auto-release, which can land two days after submission. Episode 1 contract-12 (submitted on its due day, released two days later) and the episode 6 and 7 late releases show real value lost, and "no action" can never gain anything because approval and auto-release pay the same price. The judge is also right that three tests per submission bought almost nothing. The test costs in episodes 1 and 3 are visible and mostly did not change the payout. Finally, the judge is right that the two narrow tweaks (per-manager cap, "never reject") tested worse, so repeating either is poor practice.

**Where I disagree or am less sure.**
- The 28% cap and the 30% exception for worth 60+ rest on a thin argument. The claim that delivered results average about 40% of worth is drawn from a few episodes, and the value-table math only supports a break-even margin, not a clearly profitable one. Several digest losses came from bids at 26-30% of worth. The judge's own "thin but positive" phrasing understates this risk, and with eight seeds and standard errors near 1 per task, a cap change can't be verified from one test.
- The "post at threshold 5, not 6" conclusion is drawn from a same-seed comparison that the judge itself calls suggestive. Using it as a stated rationale in the instructions gives a weak claim more weight than it deserves.
- The "approve on your next turn if reading >= 4" rule works, but it exposes the buyer to approval at a mean near 4-5 when a single reading is noisy (readings vary by about 2 standard deviations). A single reading can easily mislead. The judge does not address this; approvals at mean 5-6 were already listed as a loss source in the digests.
- The 2-day minimum lead before a due day is the judge's own judgment, not evidence, and it may cut profitable bids. The judge admits this.
- Revision Z's "approve on your next turn" and "approve at once" rules also remove the option to decline a poor result outright. That matters because approval costs the full price, so the fix is correct only if rejections are rare, which the digests support but do not prove.

**Overall.** I think the judge's ranking (Z, then Y, then X) is reasonable, and its strongest idea is removing the lateness loss from gray-zone waiting. I would keep the test-once rule, but I would be more cautious about the cap increase, and I would not present the threshold-5 finding as established.

## haiku writer: prompt changes

1. In the market-rules section, state the exact deadline formula and the value-decay rule together in one place, with a worked example, so writers do not have to derive how lateness interacts with contract deadlines and due days.

2. Add a per-episode summary table to the digests (per contract: price, worth, price as share of worth, submission day, release day, days late, mean of readings, outcome, profit). Writers currently must reconstruct these from prose, and a table would make the cap and lateness effects easier to measure.

3. Report the reference value table and break-even ratio in the prompt as a formula plus a small table, not only in prose, so writers can check any price against worth without rederivation.

4. Give the sample size and noise of each prior test (seed count, standard error) next to the test results, in a consistent format, so writers can see how much a measured difference can be trusted before building a rationale on it.

5. Separate the digests' contract entries from the reasoning excerpts with clear headings, and state how many turns the excerpts sample, so writers know which reasoning is representative and which is selected.

6. Report the cost of each test action and each token expense as an explicit line in the outcome block for each episode (already partly done); add a total-cost-by-category line so writers can compare category costs directly.

7. Note in the digest which managers and buyers were present with their IDs' role only, and whether the market length and task count are fixed, so writers know which features are per-episode and which carry across episodes.

8. State the remaining character budget for the instructions in the request block as a single fixed number with the rule (for example, the limit and how it is counted), so writers are not left to guess how the length is measured.

## sonnet writer: opinion of the judge

I agree with the judge's main diagnosis and ranking, with reservations.

Where I agree:
- Approving and auto-release pay the same price, but value counts from the day of receipt. Gray-zone "no action" therefore only adds lateness. The digests show this: episode 1 contract-12 was submitted on its due day and released two days later, and episode 6 contracts 22 and 23 and episode 7 contract-33 were also released late. This is a real, mechanical leak.
- Three tests per submission cost about 1.6-1.9 credits per task and rarely changed the outcome, so cutting them is sensible.
- X (my own revision) is nearly the v8 per-manager cap, which tested worse (-0.75). It was the weakest. Y is a half-fix, because its approval rule still requires 3+ readings and conflicts with the gray zone line. Z is the most coherent.

Where I disagree or doubt:
- Raising the cap to 28-30% is the riskiest part. The break-even margin is thin: cost is about 31% of worth against about 40% average value. Averages are inflated by selection, since the approved results were the good ones. Gray-zone results at 5-6 lost money repeatedly. Seeds also vary widely (standard errors around 1), so none of this is established.
- The judge's own instruction set stacks many untested changes at once. These include the cap, one test then approve, approve-without-testing at round 3, a message-to-bidder tactic, the threshold 5 versus 6 claim, and a 2-day lead rule. The threshold claim rests on one pair of episodes. The 2-day lead rule is admitted to be the judge's own guess.
- Approving after a single reading at or above 4 is aggressive. Single-reading noise has a standard deviation of 2, and the escrow already pays the same price either way. The loss comes from receiving a low-quality result, but since auto-release delivers it anyway, approving is not worse. This part is sound, and rejecting at a reading below 4 only after 4+ readings is fine.
- Dropping the per-manager cap and "never reject" is consistent with the tests.

Overall: the direction is right, but I would have kept the cap change smaller. The ranking Z, Y, X seems right.

## sonnet writer: prompt changes

1. Put a compact results table near the top. It would list each tested version with its measured effect and standard error, and mark which one is the incumbent. At present these are scattered across the version history and the test list. Writers would then see which baseline to trust and how noisy the tests are.

2. Give per-episode summary statistics before the narratives. Examples are tasks arrived, contracts signed, uncontracted tasks, total spent on tests, and average value per contract. This lets a writer see aggregate patterns without reconstructing them from long digests.

3. Label every episode with whether its version is the incumbent or a challenger, and group the episodes by version. Where two episodes share a seed (the same starting balance and task values), say so. Writers can then compare versions directly instead of inferring it.

4. Shorten the "reasoning about best and worst contracts" sections, or keep only the lines where the agent made a decision. They are long and repetitive, and they hide the decision points that matter.

5. State the length limit in one place, at the top of the request, as a hard number that the writer can check. Currently it appears in several places.

6. Tell the writer the full structure of the output once, before the evidence. It should include the required tags and the ranking format. A writer reading the evidence would then know what it will have to produce.

## opus writer: opinion of the judge

**Overall.** I agree with the ranking, though I should discount my own view, since Z is my revision. More useful is that the judge's rewrite fixes real errors in Z, and I think it improves on all three revisions.

**Where I agree**

- **Deadline formula.** This is the judge's most important catch. The rules say the deadline is the *later* of the due day and signing day + 4. Version 7 says min, and so did Z, X and Y. All of us copied the error.
  - The consequence is visible in the digests. Contracts signed on or near the due day let managers submit days late with no penalty to them.
  - Episode 8, contract-15 was signed on its due day.
  - Episode 8, contract-17 read 9.0, 10 and 10 but was valued at only 17.90 on worth 76. That is about 24% of worth, against about 90% on time, which implies roughly three days late.
  - Rebasing rule 4 on the due day, with a minimum lead, addresses the leak at its source.
- **The judge's main points.** Approving and auto-release pay the same price, so the gray-zone "take no action" rule can only add lateness. Three tests per submission cost about 1.6–1.9 credits per task and almost never changed the payout. Both points match the evidence and my reasoning.
- **"Approve at once in round 3 on or after the due day."** This closes a gap I left. In Z, waiting a turn for a test result could cost a full day.
- **Re-bid message.** Episode 5 supports it. After the day-31 and day-34 messages, several contracts were signed at 13, the price the agent asked for.

**Where I disagree or have reservations**

- **Lateness losses are overstated or unverifiable.** The judge cites episode 1, contract-12 (value 8.79) as a lateness loss. The reported value uses true quality, which is unknown. The buyer's readings (5.4, 3.3) already imply a value of about 9 at the due date, so that case may involve little lateness. The structural argument holds, but some of the cited magnitudes cannot be checked.
- **Threshold 5 over 6.** This rests on comparing episodes 3 and 7. Those episodes also differ in instruction version (7 versus 9), so the comparison is confounded. "6 drew fewer, dearer bids" reads as fact but is weak evidence. The judge says as much in its rationale, but not in the instruction text.
- **"Due day at least 2 days after signing."** The 2 is a guess. Managers often submitted 2–4 days after signing, so a 2-day lead still risks late deliveries. Meanwhile, tasks due within 2 days could still be profitable with a fast manager.
- **Higher price cap.** This depends on my "about 40% of worth" figure, which comes from episode 1's approved and released results. Those were mostly from tasks worth 60–79. The cap now admits riskier, low-margin bids: at 28%, expected margin is only about 10% of worth. Combined with "approve everything not rejected", the variance per contract rises. I still think the expected value is positive, but this is the least certain change.
- **Scale of change.** Bundling five or six changes means a test result will not show which change helped. That is a cost the judge acknowledges but does not reduce.

## opus writer: prompt changes

1. **Show due day and lateness for every contract.** For each contract in the digest, add:
   - the task's due day next to the contract deadline;
   - the day the buyer received the result;
   - days late and the lateness factor applied;
   - value before and after lateness.

   Today writers must infer due days, and every revision, including all three here, copied the wrong deadline formula without noticing. With these fields, writers can separate losses from low quality from losses due to lateness.

2. **List uncontracted tasks in each episode.** For each task that never got a contract, give:
   - worth and due day;
   - every bid received: price, form, threshold, manager label, and price as a percentage of worth;
   - why it went uncontracted (declined, past due, or no bids).

   Writers judging a price cap currently have to piece this together from memory snippets.

3. **Add a per-episode summary table.** Columns:
   - tasks arrived and tasks contracted;
   - contracts approved, auto-released, rejected, disputed, and expired unsubmitted;
   - total test credits and tests per task;
   - setup fees lost;
   - mean of (stated quality minus own mean reading);
   - average value as a share of worth.

   This gives writers comparable numbers in place of narrative excerpts.

4. **Label same-seed episode pairs explicitly.** Some digests appear to share a seed (for example episodes 1 and 5, and 3 and 7). Add a seed ID to each episode header, and show paired scores per seed for each test in the "tests between versions" section. Writers can then make within-seed comparisons without guessing.

5. **Give each version's full text, or a parameter table.** Alongside the diffs against the current version, add a compact table across versions with these rows: price cap, approval rule, rejection rule, gray-zone handling, number of tests, and manager bans. Diffs against the current version make it hard to see what actually changed between generations.

6. **Add a neutral reference sheet of rule mechanics.** Restate, as a short list taken from the market rules:
   - the deadline formula;
   - when auto-release happens;
   - from which day a result's value counts;
   - escrow payment timing;
   - dispute costs.

   This is a summary of the rules already given, placed next to the instructions so that factual mismatches are easy to spot.

7. **State how the character limit is counted.** Say whether newlines and whitespace count, and show the current instructions' count measured the same way. My first reply was rejected at 3078 characters.

8. **Replace most reasoning excerpts with a decision log.** For each submission, give one line: the round and day first seen, the readings, the action taken, and the day of receipt. The current excerpts are long and repetitive; the idle-turn entries in episode 3 are an example. They crowd out the data writers need.

## new Fable session: prompt changes

1. **Add a "tasks never contracted" table to every episode digest.**
   - What to change: after == CONTRACTS ==, add == TASKS WITHOUT A RESULT ==, with one line per task that arrived but never produced a released or delivered result. Each line gives the task's worth, arrival day, due day, whether and when it was posted (form and threshold), and every bid it received (manager label, price, form, threshold, day and round; later re-bids and withdrawals too). It also gives the final status: never posted, posted with no bid accepted, contract ended or expired, or withdrawn. Add a header line with counts, e.g. "35 arrived: 19 released, 2 ended, 14 never contracted".
   - Why: in episode 1 only 21 of 35 tasks had contracts, and the other 14 can be seen only through scattered memory snapshots. The writer cannot measure what the firm's bid-acceptance behaviour left unearned, or at what prices, without reconstructing it by hand. Both the judge and the strongest writer had to estimate this from fragments.

2. **Show the task's due day, lateness and implied quality in each contract entry.**
   - What to change: on the first line of each contract, add "task due day D" next to "deadline day". On the outcome line, add the day the result was received, days late against the due day, the lateness multiplier applied, the on-time value, and the quality implied by the value formula. Example: "received day 16, due day 14, 2 days late (x0.6); on-time value 14.65; implied quality 5.2".
   - Why: the entries currently show only the contract deadline, yet the rules value a result against the task's due day. The writer cannot tell whether a low "value to you" came from low quality or from lateness, and the two causes are different things for the writer to weigh. The digest already contains the numbers needed to compute this.

3. **Give the round as well as the day for every contract event.**
   - What to change: show the round for signed, submitted, each test reading, approved or rejected, and released, e.g. "submitted day 14 round 3; tested day 15 round 1; released (automatic) day 16 round 1". Also state the day and round at which each test reading was returned.
   - Why: every rule the writer might write about submissions depends on how many turns lie between seeing a submission, getting readings and the release. With days only, that sequence cannot be seen.

4. **Define "your profit on it" once, and show its parts.**
   - What to change: before the first digest, state the formula, e.g. "profit = value to you − amount paid to the manager − setup fee − test credits spent on this contract − arbiter fee paid". In each contract entry, list the parts: "price paid 15.00, fee 1.50, tests 3.00".
   - Why: figures such as −25.80 on an 18.00 contract, or −7.80 on a contract where nothing was paid, are otherwise puzzling. The writer has to reverse-engineer how much of each loss was testing, fees or price before attributing it to any rule.

5. **Add a per-episode and per-version summary table before the detailed digests.**
   - What to change: add one row per episode, plus a totals row for each version. Columns: tasks arrived; tasks contracted; results released on time and late; contracts ended or expired; submissions approved, auto-released and rejected; disputes won and lost; credits spent on tests, setup fees and prices; value obtained; value lost to lateness; score per task.
   - Why: the same quantities are now scattered across eight OUTCOME blocks and more than 100 contract entries. A table lets the writer see which cost and value categories are large relative to the measured differences between versions, and which are small, without adding them up by hand.

6. **Say which episodes share market conditions and how the eight were chosen.**
   - What to change: at the top of the digests, state whether the eight episodes come from the generation-10 test, whether an episode under one version and an episode under the other used the same seed, and how these eight were selected from the 16 runs (all, random, best and worst). Label paired episodes in their titles, e.g. "EPISODE 5: VERSION 9 (same seed as EPISODE 1)". Episodes 1 and 5, and 3 and 7, appear to match on balance, task count and length.
   - Why: a same-seed pair is a controlled comparison of two instruction versions; unpaired episodes are not. Without the labels the writer may miss the pairs, or wrongly compare episodes that differ in market conditions. Without the selection rule the writer cannot judge how representative the sample is.

7. **Expand the TESTS BETWEEN VERSIONS section.**
   - What to change: for each test, give the mean per-task score of each arm and the per-seed differences, not only the mean effect and standard error. State the rule that decides "kept" or "not kept". State whether the other participants (the other buyer, the managers) follow fixed instructions or are also revised between generations. State whether a digest label such as "Manager 2" refers to the same underlying manager behaviour across episodes or is arbitrary.
   - Why: every measured effect is within about one standard error. Per-seed numbers and the keep rule let the writer judge how much weight each past result deserves. Whether counterparties are fixed, and whether manager labels carry over, determines whether patterns in these episodes can be expected to recur.

8. **Show each version as a difference from the version it was tested against, next to its test result.**
   - What to change: show each past version as a diff against its incumbent, placed directly beside that test's result. Currently every version is diffed against the current version 7, and the tests are listed in a separate section. Also include versions 0 and 1, or at least version 1, which was the incumbent in three tests.
   - Why: a diff against version 7 does not show what a test actually changed. Versions 2 to 6 each show many differing lines, most of them changes made later. Version 1, the baseline for three tests, is missing. The writer cannot reliably link a measured effect to the change that produced it.

9. **Replace the "best and worst contracts" reasoning excerpts with decision-point excerpts, and cut idle turns.**
   - What to change: for each episode, show the agent's reasoning only at turns where it took or declined a consequential action: accepting a bid, passing on a bid, testing, approving, rejecting, leaving a submission undecided, ending a contract. Include turns about tasks that never got a contract. Drop turns that only restate "nothing to do", e.g. the 29 turns on episode 3's contract-33. Cut the memory snapshots from 10 to about 3 per episode, since most repeat the instructions. Mark the excerpts as paraphrased summaries if they are not verbatim, and remove or flag truncated sentences.
   - Why: the current selection spends a large share of the prompt on repeated idle turns and near-identical memory copies. It shows little of how the agent read and applied individual instruction lines at the moments that decided the score. Some excerpts are garbled or cut off mid-sentence, and the writer cannot tell whether the confusion was the agent's or the summariser's.

10. **For each accepted bid, list the competing bids open at that moment.**
    - What to change: in each contract entry, add a line such as "other open bids when accepted: Manager 3 escrow 18 thr 5; Manager 1 escrow 20 thr 5". Also record any message the agent sent about that post and any re-bid that followed.
    - Why: the writer can then see the price levels managers offered, how they varied with the posted form and threshold, and whether they moved after messages. Today this can only be pieced together from memory snapshots.

11. **State the task and its constraints at the start as well as at the end.**
    - What to change: move a copy of the REQUEST to the top, before the market rules. It should include the character limit, the "copy kept lines exactly" requirement, the no-participant-names rule and the output format. Add a short table of contents for the sections that follow.
    - Why: the prompt is very long, and the writer currently learns the constraints and the exact deliverable only after reading everything. Knowing them first lets the writer read the rules and digests with the deliverable and its size limit in mind.

12. **Fix the ID substitution artefact.**
    - What to change: where the firm's own ID has been replaced by the word "you" (e.g. "your ID is you", "Ledger (you)", "you here."), use a consistent placeholder such as "B-self". Say once that IDs in the digests have been replaced by stable labels.
    - Why: the substitution produces sentences that read as errors. The writer may be unsure whether text in memories and messages is the agent's wording or an editing artefact.

# buyer_1_g21 (current version 19, other version 17)

## haiku writer: opinion of the judge

**Where I agree with the judge.**

- The rejection problem is real and well evidenced. Four rejections at means of 4.0–4.7 were all disputed and lost, costing roughly 11–24 credits each. Every one of them reasoned from "value below price", which is an error because auto-release pays full price anyway. Both revisions fix this, and the judge is right that the cause is the reasoning, not just the cutoff.
- The arbiter-fee point is sound. In Ep3 c3 and Ep7 c19 the arbiter read 5.4 and 5.6, so the result was worth more than the fee, yet the buyers did not pay. Y's rule (value at the arbiter's reading, pay the same round if it exceeds the fee) is more correct than the current "at your mean" wording.
- Y is the more disciplined revision. It makes targeted changes and leaves the caps, re-bids and posting rules alone. That fits a history where broad rewrites (versions 8–11, 12, 14, 15) tested worse.
- The judge is also right that "take no action" is not free. Value counts from the day of receipt, so auto-releases that land after the due day cost lateness, and approving early is at least as good as waiting.

**Where I disagree or am less sure.**

- The judge's claim that stated quality is "accurate, not inflated" conflicts with the digests. Several buyers saw stated quality run 1–3 points above their own means (e.g., Ep1 c38 stated 6.5 against a mean of 4.7; Ep5 c53 stated 5.3 against 4.1). Some of that may be noise in the buyer's own 3-reading means, but the judge's stronger version should not be taken at face value. The safer lesson is "stated quality is unreliable; decide from readings", which the current text already says.
- Z's version is weaker than Y. Its arbiter rule keeps the "at your mean" wording that caused the forfeits, and it restores the breakeven and loss-widening lines that push toward value-versus-price thinking. I agree with the judge on this.
- The judge's own revision (the ranked winner, not Y or Z) is a reasonable design, but it is untested and it changes several things at once: the approve-early rule, the reduced test count, and the removal of the gray-zone rule. The gray-zone rule's removal is a substantive bet. Past evidence shows auto-releases at mean 4.9–5.5 lost money on some managers, so "approve untested when stated quality ≥ threshold" could raise losses if managers inflate stated quality (which the digests suggest some do). I would be cautious about that part and would test it separately.
- The claim that tests "bought almost nothing" is too strong. Tests protected against bad approvals and bad rejections, and some rejections were justified by readings (Ep4 c19 at 4.0 was not, but the test caught real low quality in others). Cutting tests should be tested, not asserted.
- The judge's inference from the 20% lateness cost is right in direction, but the 6–8 credit figures come from a few episodes, so the case for "approve untested" rests on thin evidence.

**Overall.** I would adopt Y's changes as the base, add the "value counts from receipt" point as a lesson, and test the approve-early rule separately rather than bundling it. Bundling many untested changes makes it impossible to attribute a gain or loss.

## haiku writer: prompt changes

1. Add a per-episode summary table of outcomes (for example, contract, result, price, value, profit) that is consistent across episodes, so writers compare like with like rather than parsing long contract lists.

2. Give the arbiter's reading and the manager's stated quality next to the buyer's own readings in each contract entry, labelled as separate fields. This would let writers see directly where stated and tested quality diverge, instead of inferring it from scattered notes.

3. State explicitly which rule the market applies when a buyer's payment is not made (auto-release versus approval) and what each pays, in one place, so writers can compare the outcomes of acting versus waiting without reconstructing them from the rules text.

4. Report the cause of each loss in a consistent label set (for example, late, rejected-and-lost, expired, price-over-cap, auto-release-low-quality), so writers can count loss sources across episodes without rereading each reasoning excerpt.

5. Put the version history in a fixed format with the test effect and its standard error on one line, and state which version is the current base, so writers see the test record without scanning prose.

6. Separate the instruction-character limit and the current instruction text from the digests, with headings, so writers know the constraint before reading the evidence.

7. Include the number of readings each buyer took per decision in the contract entries, so writers can see how evidence depth relates to outcomes.

## sonnet writer: opinion of the judge

I agree with the judge on its core diagnosis. Rejections at buyer means of 4.0-4.7 lost disputes four times, at 11-24 credits each, and these were the largest losses in the batch. In several of those cases the agent justified the rejection with "value below price". Making the 3.0 cutoff numeric is well supported. I also agree that valuing the result at the arbiter's reading and paying the fee promptly is correct. A manager only wins a dispute if the arbiter read at or above the threshold, so the result is worth at least roughly 20% of worth against a fee of about 12.5%. Ep3 and Ep7 forfeited value that way.

Ranking Y above Z is reasonable, since Z keeps the weaker arbiter wording and reintroduces the breakeven line. Ranking X last is correct, because it gave no usable revision.

I disagree with several parts of the judge's own instruction set.
- It makes sweeping, untested structural changes: "never leave a submission to auto-release", approving untested when stated quality is at or above the threshold, and a two-test protocol. The history shows broad rewrites usually tested worse. Small edits to version 19 scored better.
- The claim that stated quality is accurate rests on back-solving from a few contracts. The digests show clear discrepancies: Ep7 c3 stated 5.4 against a mean near 5.3 but with a high-variance reading, and Ep1 c38 stated 6.5 against an arbiter reading of 6.2. Some of that is noise, but approving untested creates real exposure to bad managers, and escrow cannot be unwound afterwards.
- Dropping the inflation lesson and the gray-zone price note removes protections without testing.
- The lateness argument is valid in principle, since approving earlier avoids lateness only when a submission arrives after the due day, but the saved credits are small relative to the risk of approving poor results blind.
- The claim that tests bought almost nothing is overstated. Tests informed many correct approvals and avoided rejecting good results.

A safer path is Y, optionally with a narrow "approve promptly when you would approve anyway" line.

## sonnet writer: prompt changes

1. Add a short "How to read this prompt" header at the top that states what each section is (rules, current instructions, version history, tests, episode digests, request). This helps writers locate the evidence they need.
2. Put the measured results of the tests (the effect sizes with their standard errors) in a compact table beside the version diffs, with one row per version. Writers could then see at a glance which changes helped and which were within noise, rather than reconstructing this from prose.
3. Add a compact per-episode summary table before the detailed digests: score, number of contracts, count by outcome (approved, auto-released, rejected and disputed, expired, ended), and total profit by outcome. This surfaces loss sources that currently have to be inferred from many long digests.
4. In the contract listings, label each contract with the instruction version and the decisions the agent took, such as "approved", "no action", or "rejected at mean x". This links outcomes to decisions more directly.
5. State the character limit once, prominently, next to the request, and display the current instructions' character count and the remaining headroom. Two earlier replies were rejected for being over the limit.
6. Specify that the response should contain the complete instructions and that each retained line should be copied exactly, in a fixed output template, so that formatting failures are less likely.
7. Trim the repeated "reasoning about best and worst contracts" excerpts, or cap them at a fixed number of turns per contract. Many are long and near-duplicate, and they displace more informative material.

## opus writer: opinion of the judge

**Ranking.** I agree with the ranking Y, Z, X and with the judge's reasons. Z's main gap is that it kept the arbiter rule "value at your mean ... clearly exceeds it". That wording is what led two buyers to forfeit results worth more than the fee:
- Ep3 c3: the arbiter read 5.4 on worth 75, so about 18 of on-time value was lost to save a fee of 9.
- Ep7 c19: the arbiter read 5.6 on worth 64, so about 10 of value was lost to save 7.5, even after two days of lateness.

Z also restored the breakeven line and the "auto-release below 4.5 lost money" lesson. Both push the agent toward the "value below price, so reject" reasoning behind the four lost disputes.

**Where the judge saw more than I did.** I checked its three main claims against the digests and they hold up.

1. **Stated quality is roughly accurate, not inflated.** Back-solving quality from realised value gives the following:

   | Contract | Stated | Implied |
   |---|---|---|
   | Ep1 c20 | 6.7 | about 6.9 |
   | Ep1 c32 (after removing lateness) | 5.7 | about 5.8 |
   | Ep1 c38 | 6.5 | about 6.4 (arbiter 6.2) |
   | Ep1 c39 | 5.7 | about 6.0 |
   | Ep3 c10 | 5.2 | about 5.0 |

   The outlier is Ep1 c50, stated 9.9 against about 8.9. My Y kept the "inflated 1-3 points" lesson. That lesson is probably the root cause of the bad rejections: it tells the agent to trust its own noisy mean of three readings (standard error about 1.15) over a manager reading with a standard deviation of 0.5.

2. **"Take no action" in the gray zone is dominated.** Approval and auto-release pay the same price, but value counts from the day the buyer receives the result. Lateness from waiting cost:
   - about 6.3 on Ep1 c32;
   - about 5.5 on Ep7 c3;
   - about 8 on Ep4 c3, where the buyer tested overnight past the due day.

   I missed this completely.

3. **Tests cost about 229 credits over eight episodes.** They only matter for reject decisions, and those almost never paid off.

**Where I am cautious about the judge's set.**

- **It is a broad rewrite.** The test history shows that rewrites touching many lines (v11, v12, v14) tended to test worse than one-line edits. Its core logic is sound but bundles three untested changes: approve untested near the due day, the 2-test/3.5 trigger, and dropping the gray-zone and 20% notes.
- **Untested approval may draw weaker submissions.** Approving untested whenever stated quality is at least the threshold invites weaker submissions if managers notice instant approvals. The digests can't show whether managers react to this.
- **It removed approval-quality bookkeeping.** Readings also feed manager reputation (item 4), and with fewer tests the buyer learns less about which managers to prefer.
- **The 3.5 trigger is a little loose.** A two-reading mean has a standard error of about 1.4. A true quality-5 result reads 3.5 or below about 14% of the time, which then costs two extra tests. This is minor.

**What every revision, the judge's included, missed.** Many tasks went uncontracted:
- Ep1 used 16 of 22 tasks.
- Ep2 used 7 of 11 tasks, with 4 tasks expiring with bids above cap.

These tasks were mostly worth 42-50, with bids of 15. At the typical delivered quality of about 7 (44% of worth), a 15 escrow (cost 16.5) breaks even at worth about 37.5. Many skipped bids were therefore likely positive. Also, "do not repost past-due tasks" forgoes results that would still be worth 80% one day late. The digests don't make this easy to see, which is part of my prompt suggestions below.

## opus writer: prompt changes

1. **Add the task's due day and lateness to each contract entry.** Each entry in the episode digests should show the task's due day, the day the buyer received the result, days late at receipt, and the on-time value next to the realised value. Right now only the contract deadline is shown, so lateness losses can only be reconstructed by back-solving. The judge had to do that to find a major loss source that every writer missed.

2. **Add each result's hidden true quality, or the manager's own readings, to the contract entries.** Writers could then judge directly how accurate stated quality, buyer readings and arbiter readings are. Today they must infer this from value formulas, and a long-standing lesson in the instructions ("inflated 1-3 points") turned out to be contradicted by the data.

3. **Add a per-episode list of every task that arrived.** For each task, show worth, due day, whether and when it was posted, all bids received (price, form, threshold, manager label), and its final fate (contracted, expired with bids, expired without bids, withdrawn). Currently only contracted tasks appear. Writers cannot see how often caps caused forgone tasks or what those tasks were worth.

4. **Add a summary table at the top of the episode section.** Give one row per episode with these columns:
   - version, score, tasks arrived, tasks contracted;
   - counts of approved, auto-released, rejected, disputed (won/lost), arbiter fees paid or declined, and ended/expired;
   - total spent on tests;
   - total value lost to lateness.

   Patterns across episodes would then be visible without reading every entry.

5. **Merge each version's diff with its test result into one block.** Each block should give the version number, its diff and rationale, and its measured effect and standard error. Currently these sit in two separate lists, and the oldest versions are omitted while their tests remain. Also state how many seeds were run and the standard error next to each effect, so writers can weigh how much weight a result carries.

6. **Show character counts next to the length limit.** Give the current length of each section of the instructions, next to the limit and a note on how the count is measured. This would help writers stay under the limit on the first attempt; my first reply failed on length.

7. **Show reasoning excerpts for every contract involving a key event.** Cover every contract with a rejection, dispute, arbiter decision, auto-release or lateness, not only the two best and two worst contracts per episode. Label the excerpts as paraphrased. The decision points that drive losses are currently sampled unevenly.

8. **Add a benchmark for each episode.** Give the other buyer's score and the managers' scores, plainly labelled. Writers could then separate market conditions, such as a high-price market or a low-task market, from the effect of the instructions.

## new Fable session: prompt changes

1. **Add the task's due day, receipt day and lateness to every contract entry.** Each entry in "== CONTRACTS ==" currently shows the contract deadline but not the task's due day, although value is scaled by the due day. Add these fields:
   - "task due day";
   - "day the result became yours";
   - "days late at receipt";
   - "value if it had been received on the due day".

   Why: writers cannot currently tell how much of a low value came from quality and how much from lateness. For example, Episode 1 contract-32 and Episode 7 contract-3 lost value through a late automatic release. The judge had to reconstruct this, and neither writer saw it.

2. **Add each result's quality to every contract entry.** Give the result's actual quality if the market records it; otherwise give the quality implied by the realised value. Show it beside "stated quality", "your readings (mean, n)" and any arbiter reading, in one fixed-order line such as `stated 6.5 | your mean 4.7 (n=4) | arbiter 6.2 | actual 6.1`.

   Why: writers currently have only noisy buyer readings to judge whether managers' stated qualities are accurate. The judge back-solved quality from the values and reached a conclusion that contradicts a line both writers kept. Printing the number removes that arithmetic and the misreading it causes.

3. **Define "your profit on it" and itemise it per contract.** Show the parts: value, minus price paid, setup fee, test cost and arbiter fee. Where an arbiter ruling went unpaid, add "value forgone by not paying the arbiter's fee: N (fee was M)".

   Why: the profit figure silently includes tests and fees, so writers cannot see which component drove a loss. The cost of results abandoned after lost disputes (Episode 3 contract-3, Episode 7 contract-19) is not visible anywhere.

4. **Add a "TASKS NEVER CONTRACTED" table to each episode.** One row per task that arrived but produced no result. Columns:
   - worth and due day;
   - day posted, or "not posted";
   - every bid received (manager, price, price as % of worth, form);
   - how it ended (no bids, bids left unaccepted, contract expired, withdrawn).

   Why: the score is divided by all tasks that arrived, and a third or more of them produced nothing (Episode 2: 11 tasks, 7 contracts). The digest shows only contracts, so writers have almost no evidence about what those tasks cost the firm or what bids were on offer.

5. **Add a cross-episode summary table before the episode digests.**
   - One row per episode: version, seed, tasks arrived, tasks contracted, score, per-task score.
   - One block of totals per version, with count and total profit for each outcome: approved; released automatically; rejected with dispute lost; rejected and standing; ended unsubmitted; plain; never contracted.
   - Total test spend per version.

   Why: writers must currently add up dozens of entries by hand to see where score is gained and lost, and they tend to anchor on the two or three contracts given long reasoning excerpts. The same totals for both versions also make the two sets of episodes comparable.

6. **State which episodes share a seed, and what else is held fixed.** Episodes 4 and 7 appear to be the same market (same tasks, worths and results) run under versions 19 and 17. If so, label them as a pair, do the same for any other pairs, and print pairs side by side. Also say:
   - whether "Manager 1/2/3" and "Buyer 1" denote the same underlying agents across episodes;
   - whether those agents' own instructions change between generations.

   Why: paired episodes are the only direct evidence of what a version change did, and writers cannot use them unless told. Whether counterparties are stable determines how far old lessons and old test results still apply.

7. **Restructure "VERSIONS" and "TESTS" into one lineage table, with diffs against the parent.** One row per version: version, parent version, the lines changed relative to its parent (not relative to the current instructions), test result with standard error, kept or not. Above the table, state:
   - the test procedure: same seeds or not, how the per-task effect is computed, and the rule deciding "kept";
   - that the writer's revision will next be tested against version 19 in the same way.

   Why: diffs against the current text make each old version look like a many-line change. They hide that most tests isolated a single clause, such as version 14's one added clause at -1.69. A parent-relative table shows which specific change each measurement belongs to, and the decision rule shows how much weight a "kept" at +0.3 ± 1.0 can bear.

8. **Trim the reasoning excerpts to turns where a decision was made or declined.** Keep turns covering posting, accepting or skipping a bid, testing, approving, rejecting, leaving a submission to release, paying or not paying an arbiter's fee, and ending a contract. Collapse runs of idle turns into one line, such as "days 12-22: 14 idle turns mentioning it". Use the space saved to add the decision turns for every contract with negative profit, not only the two worst, plus one or two never-contracted tasks per episode. Do the same for the memory snapshots: show those written at decision points rather than evenly spaced ones.

   Why: much of the current excerpt text is repeated "nothing to do" turns (Episode 4 contract-13 runs to 24 of them), which carry no information. The reasoning behind many loss-making contracts and all unfilled tasks is missing.

9. **Move the request and reply format to the top, keep the copy at the end, and say how a reply is checked.** State:
   - how the 3000 characters are counted (spaces and newlines included or not);
   - that the count is taken on the text between the `<instructions>` tags;
   - what happens to a reply that is over the limit, lacks the tags or is cut off (for example, "it is discarded and the firm keeps the current instructions");
   - any limit on the length of the whole reply.

   Why: one of three writers produced no usable revision. A writer who knows the exact validity conditions before reading 30,000 words of evidence, and who is reminded at the end, is less likely to lose a revision to a formatting or length failure.

10. **Add a short contents list after the opening paragraph.** Name each section in order with one line on what it contains, and use the same heading style throughout. The episode-level "== OUTCOME ==", "== CONTRACTS ==" and similar headings currently sit at the same level as top-level sections; nest them under each episode heading.

    Why: the prompt is very long and its heading hierarchy is flat. Writers can lose track of which version an episode belongs to and of where the rules end and the evidence begins.

# manager_0_g09 (current version 4, other version 6)

## haiku writer: opinion of the judge

**Where I agree.** The judge's main point is sound. Six of the eight digests end with no contract, and the two contracts earned about 7.5 each, so the score depends mostly on whether any bid is accepted. The judge is also right about eligibility. The rules set a contract's deadline at the later of the due day and signing day + 4, capped at due day + 4, and escrow pay is scaled by lateness against that deadline, not the due day. So a rule requiring "due day >= today + 4" discards bids that would still pay. This is the most useful correction in the judge's reply, and my own revision (Y) made the same change. The judge is also right that Version 6's cap rule tells us little about lower prices in general, since no cap was ever acted on.

**Where I disagree.** The price cut is the weakest part. The judge treats the lack of accepted bids at 20 as evidence that the price was the problem, but the digests do not show that. Episodes 3 and 4 had threshold-5 bids at 20 accepted and paid, and the losses on lost posts were attributed to other managers winning them, which is a competition effect whose size is unknown. A rule that steps the bid down to 13 by default also cuts the margin on each contract sharply. The judge's own arithmetic (about +3 per contract at 15 versus +7 at 20) only pays off if acceptance rises enough to cover the lost margin, and nothing in the evidence estimates that. I would test eligibility alone first and keep the price at 20 with a cap rule, or make a smaller step (e.g. 18).

Other problems:
- The "never skip a post for its preferences" rule is reasonable, but the judge gives no evidence for the claim that the agent skipped posts over preferences beyond one episode.
- The judge's first instruction set exceeded the 3000-character limit and had to be re-requested. That is a process failure, and it means the ranking was made on a set that could not be used.
- Dropping the refine limits from versions 5 and 6 is defensible, but the judge gives no evidence that the refine chains of 11 to 13 credits are now rare or harmless, so the risk of reverting to them is not addressed.
- The judge's ranking of X above Y rests mostly on the price change, so it inherits the weakness above.

**Overall.** I agree with the eligibility fix and with the preference rule. I disagree with the default price step and with treating the lack of acceptances as a price signal. Given a noisy test (standard errors of about 0.2 to 0.4 against effects of about 0.1 to 0.4), a bold multi-part change is hard to evaluate, so a smaller change is preferable.

## haiku writer: prompt changes

1. Add a short "Quick reference" block near the top of the prompt that states, in one place and with the exact formulas, how a contract's deadline is set (later of due day and signing day + 4, capped at due day + 4) and how escrow payout is scaled (by lateness measured from the contract deadline). Why: the instructions were written using rules that were misread, and the formulas are spread across several long paragraphs.

2. In the digests, replace the narrative summaries with a fixed table per episode: post ID, buyer, due day, contract type and preference stated, price bid, threshold bid, grace-round status, outcome (accepted, lost to another manager, withdrawn, expired), and payout. Why: writers can compare acceptance and price directly instead of reconstructing them from narrative.

3. State in the digest section what is and is not visible to the firm: for example, whether competitor bids and prices are shown, whether a buyer's stated cap appears, and whether a lost post's winning price is known. Why: writers currently cannot tell whether a non-acceptance was caused by price, a competitor, or the buyer, and need to know which of those the data can and cannot show.

4. Report, for each tested version, the number of markets, the number of contracts formed, and the number of zero-contract markets, alongside the score effect and standard error. Why: writers need to know how much of a score is driven by whether any contract formed, and how much data sits behind each test result.

5. Present each tested version as its full text, or name the baseline explicitly before each diff. Currently every diff is measured against the current instructions, which makes earlier versions hard to follow. Why: readers have to reconstruct versions by reversing several edits.

6. State the agent's operating context once, in a short section: that it reads the full instructions at the start of every turn, has no memory across markets, keeps a private memory of up to 2000 characters within an episode, and that the instruction set has a character limit. Why: writers must know how instructions are used and what persists, and the character limit currently appears only at the end.

7. Put the output requirements (the tag names, the character limit, and the number of parts expected) at both the start and the end of the request, and say that an instruction set over the limit is not usable. Why: the judge's first set was over the limit and had to be re-requested, which shows the requirement is easy to miss.

8. Label the "reasoning about best and worst contracts" excerpts with a one-line note stating that they are the agent's own turn-by-turn reasoning, selected by profit. Why: writers need to know the source and selection of these excerpts before weighing what they show.

## sonnet writer: opinion of the judge

I partly agree with the judge. Its main insight holds up: six of eight digests show no accepted bid, so the score depends on winning contracts, and the lever to change is how we bid, not the pipeline. Ranking X first is defensible, because X lowers the price and Y does not. Relaxing eligibility from "due >= today+4" to "due today or later" is also sound, since the deadline formula guarantees at least four days from signing.

I disagree on three points.

1. The judge's reading of version 6 is too generous. Version 6 had a cap rule with a floor of 11, and it scored -0.270 with a standard error of 0.131. That is a fairly clear negative result for the cap idea, although the digests show no cap being used. So the claim that it "says little" is partly true. Even so, there is no direct evidence that lower prices win bids. The digests show posts going unaccepted, but they do not show that price was the reason. Buyers may simply be ignoring offers, accepting only certain managers, or withdrawing posts. A claim that "acceptance at 20 is close to zero" is a hypothesis, not a finding.

2. The judge's price ladder (17, then 15, then 13, replaced daily) is untested and adds operational complexity. It asks the agent to replace bids on a schedule, and idle turns are meant to be cheap. It also drops the lines about stricter refinement control. Those were not kept in testing, but the 3.5 floor and the one-day margin are cheap safeguards.

3. The margin at 13 is thin. A contract with one refine costs about 13, so a price of 13 gives roughly zero profit. The judge's claim that this "covers the worst normal case" means break-even, not profit.

The judge does keep the plain-preference guidance and adds "never skip a post for its preferences", which fits the digests that show posts skipped over their preferences. Overall I would have tested a modest price cut together with the eligibility change, but the judge's direction is reasonable.

## sonnet writer: prompt changes

1. Add a short summary table of outcomes per version at the top of the history section. For each version, list its mean score and the share of markets with at least one accepted bid. Writers currently have to infer this from scattered digests, and a compact table would make the main driver (contract acquisition) easier to see.

2. Add the test-result sentences in a single list directly after each version's diff, rather than in a separate section further down. Keeping each change next to its measured effect makes it easier to see which changes were tried and how they did.

3. Mark in each digest whether the episode ran the current version or a challenger version, and state the version in the episode heading (this is already partly done). Also group the digests by version so a writer can compare like with like.

4. Add to each digest a compact list of the posts seen (due day, stated preferences, whether it was bid on, and what happened to the bid). Without this, the digests only show the agent's memory notes, and a writer cannot tell why bids went unaccepted.

5. State the character limit and the current length at the top of the request, and say that over-length replies are rejected. This would avoid the wasted retries seen in this exchange.

6. Separate the market rules from the history with clear numbered headings and a short index, so writers can find the rule they need (for example, the deadline formula) without rereading the whole rules text.

## opus writer: opinion of the judge

**Ranking.** I agree with the ranking. My revision Z was unusable: my second attempt still did not fit under 3000 characters, so it had to come last regardless of content. X ranking above Y also seems right. In six of eight digests the firm won no contract at all, and X is the only revision that changed both the default price and the eligibility window. Y kept the price of 20 that coincided with those zero outcomes.

**Where I agree with the judge's analysis:**
- The score is dominated by whether any bid is accepted. A won contract is worth about 7.5 credits; idle markets cost about 0.15 in tokens.
- The old "due day >= today + 4" rule was needlessly strict. The deadline formula gives at least signing day + 4 unless the task is already past due. The memories show many bids withdrawn or skipped under that rule.
- Version 6's cap rule never fired, so its negative test result says little about lower prices in general.
- The agent sometimes skipped posts over their stated preferences (a threshold-6 post, a plain post), so the instructions should say not to.
- A stepped price search (17 → 15 → 13) is a reasonable idea when the accepted price is unknown. My own Z had nearly the same structure (16 → 14, floor 13).

**Where I disagree or would add caution:**
1. **The causal story is less certain than the judge presents.** The digests never show rival prices, rival contract types, or why posts went unaccepted. Some posts were lost to other managers ("Buyer 2 chose other", "post-7 taken by another manager"). Many others sat open until past due with no winner. That second pattern fits buyers being reluctant to accept escrow at all, for example because of the deposit plus the 10% fee. Rivals bidding plain would also fit it. If escrow itself is the barrier, a lower price may not help. The judge mentions buyers "declining every offer" but then treats price as the confirmed lever.
2. **Version 6's −0.270 (SE 0.131) is the one statistically clear test result.** It deserves more weight than the judge gave it. Version 6 changed more than the cap rule. It also added a one-day refine margin and other trims, and something in it hurt relative to version 4. The judge's set reverts most of those changes, which is defensible, but it never explains the result.
3. **The step-down rule adds bookkeeping risk.** The agent has to track per-post bid age across turns in a 2000-character memory. Replacing bids daily on many posts could also mean repeatedly rebidding stale posts.
4. **The economics at the floor are thin.** Price 13 against roughly 7 (one run plus tests) or about 13 (with a refine) is close to break-even whenever a refine is needed. It is acceptable, but the judge's claim that 13 "covers the worst normal case" is generous.
5. **Bidding on posts due today has a hidden cost.** The contract deadline extends to due + 4, but the buyer's value falls 20% per day. Buyers may reject or decline late work. The judge allows it without noting that.

Overall the judge's final set is sensible and close to what I intended. Its main weakness is unearned confidence in price as the cause of zero acceptance.

## opus writer: prompt changes

1. **Put the length limit and current length at the top of the REQUEST, and show per-section character counts of the current instructions.** For example: "Limit: 3000 characters. Current: 2829. Section 2: 640 …". This is purely informational. It lets writers budget edits, and would have prevented my unusable reply. On a retry, also report how far over the previous attempt was.

2. **Add a per-episode summary table before the digests.** Columns: episode, version, days, tasks, the firm's bids placed, bids accepted, contracts, score. The bids-accepted column is the key one. Today, writers must reconstruct the "zero contracts in 6 of 8" pattern from scattered memory text.

3. **In each digest, add a forum/bid log.** For every post the firm saw, list:
   - due day and stated preferences (contract type, threshold, any cap stated in post or messages);
   - whether the firm bid, and at what price and threshold;
   - the post's fate: accepted the firm's bid, accepted another manager's bid, withdrawn by the buyer, or expired unaccepted.

   This tells writers whether losses came from rivals or from buyers accepting no one. The current digests leave that ambiguous.

4. **Include any messages buyers sent to the firm, or to everyone, in each digest.** Earlier rationales refer to stated caps that the current digests never show, so writers cannot verify them.

5. **Where observable, give market-level outcomes.** These are the number of contracts each manager won and the other managers' scores (anonymized as "other manager 1/2"). Writers can then tell whether rivals were winning work or the market was simply thin.

6. **Link tests to digests and report per-seed results.** For each generation's test, list each seed's score per arm and its number of contracts, and say which digests (if any) come from which test. This lets writers interpret a result like −0.270 against the specific episodes that produced it.

7. **Replace or shorten the 10 memory snapshots per episode.** Most are near-identical restatements of the plan. The space would be better spent on the bid log in item 3. Keep at most first, middle, and last, plus any snapshot recording an acceptance, rejection, or contract event.

8. **Place each version's rationale and its test result next to its diff,** rather than in separate sections. Readers can then see what each change was meant to do and how it measured in one place.

9. **State the score-per-task scale next to the test results.** For example: "one won contract ≈ X per task in a market of ~30 tasks". Writers can then judge whether measured effects reflect one contract more or less.

## new Fable session: prompt changes

1. **State the output requirements as a checklist under REQUEST, and say what makes a reply unusable.**
   - Replace the single sentence "Keep them under 3000 characters … Put the full instructions between <instructions> and </instructions> …" with a short list covering:
     - (a) the exact limit and how it is counted (whether spaces, line breaks and the tags count, and whether "under 3000" means at most 2999);
     - (b) that the current text is 2829 characters by that same count, which leaves 170 characters of headroom;
     - (c) that a reply over the limit, missing either tag pair, or naming a participant ID is discarded and counts as no revision;
     - (d) whether "copy each line you keep exactly" is checked mechanically, or only matters for the diff display.
   - Why: one of the three writers produced no usable revision, and the judge's own first instruction set was unusable for length. A writer who knows the exact count rule and the consequence can check length before replying, so its work is not thrown away.

2. **Add a "BIDS" section to every market digest, alongside "CONTRACTS".**
   - Give one line per post the agent saw, with:
     - the post ID, the day and round it was posted, and its due day;
     - its stated contract-type and threshold preferences, including any later changes;
     - whether the agent bid, and each bid's day, price and threshold, including replacements and withdrawals with their day;
     - how the post ended: our bid accepted, another manager's bid accepted (with the day), withdrawn by the buyer, or still open at market end.
   - If the firm's reviewer is allowed to see it, also give the winning bid's contract type, price and threshold. If not, say explicitly that this is unavailable.
   - Why: six of the eight digests contain "(none)" under CONTRACTS, and the only bidding evidence is scattered through ten memory snapshots. The writer currently cannot tell how many posts were won by rivals, how many expired with no winner, or how many the agent never bid on. Those facts are needed to explain a market with no contract.

3. **Add a per-market summary line of counts at the top of each OUTCOME block.**
   - Give: tasks arrived, posts seen, posts the agent bid on, posts where a rival's bid was accepted, posts withdrawn or expired with no contract, and contracts won by the firm.
   - Why: it lets the writer see at a glance whether buyers contracted with anyone in that market. That fact is currently only recoverable from fragments such as "Lost post-14 (Buyer 2 chose other)".

4. **Include the messages the agent received and sent in each digest.**
   - Give the private, all-managers and everyone conversations (or their market-written summaries), with day and round, or state "no messages were received or sent".
   - Why: version 6's rationale says buyers "stated caps (about 10 to 19)", but no digest shows any message. The writer cannot verify that claim, or see what buyers or rival managers actually said, and so has no way to weigh evidence that earlier versions relied on.

5. **Extend "REASONING ABOUT YOUR BEST AND WORST CONTRACTS" so it is not empty when there are no contracts.**
   - When a market has no contracts (or in addition to the contract excerpts), show the agent's reasoning for a sample of turns in which it decided to bid, not to bid, or to withdraw a bid, labelled with day, round and post.
   - Why: in six markets this section reads "(no contracts)". The writer therefore gets no view of how the agent read and applied each line of the instructions in exactly the markets that determine the score.

6. **Say how the eight digests were chosen and which of them are the same market.**
   - State whether the eight are all of the markets from the latest test or a sample of them, and how any sample was drawn.
   - State which episodes ran on the same seed under different versions, for example by giving each a seed label. (Episodes 1 and 5, 3 and 6, and 4 and 8 share starting balances, but the prompt never says they are paired.)
   - State whether the buyers and the other two managers in the paired markets were the same agents with the same instructions.
   - Why: knowing which episodes are matched pairs lets the writer compare versions like-for-like, instead of treating eight markets as independent or guessing at pairing from balances.

7. **Explain the "TESTS BETWEEN VERSIONS" figures and fill the gaps.**
   - Add a short note defining "score per task" (score divided by tasks arrived in the market).
   - Say how the "measured effect" is computed (paired difference on the same seeds, or a difference of means).
   - State the rule that decides "kept" versus "not kept".
   - Give each version's mean absolute score per task in its test, not only the difference.
   - Say what happened in generations 4 and 7, which are missing from the list.
   - Put the "kept / not kept" status in each version's header in "VERSIONS", so the writer need not cross-reference.
   - Why: the writer has to judge how much weight each past result deserves. Several effects are smaller than their standard errors, and without the decision rule, the absolute levels and the missing generations, that judgment is guesswork.

8. **Add a cumulative record across all markets the firm has played, not only the eight shown.**
   - Give a table by version with: markets played, posts bid on, contracts won, and for the contracts won, the type, threshold, price, outcome (approved, auto-released, rejected, ended, unpaid) and profit.
   - Alternatively, give the full list of all past contracts with those fields.
   - Why: the version rationales cite events the writer cannot see (for example "a 5.6 submission was rejected" and "a price-15 contract that needed a chain"). Only two contracts appear in the visible digests. The fuller record lets the writer check which lines of the current instructions still rest on evidence.

9. **Describe the other participants at the level the firm is allowed to know.**
   - State whether the buyers and the two rival managers are AI agents with their own instructions.
   - State whether those instructions are also being revised between markets.
   - State whether future markets will face the same or different counterparties as the digested ones.
   - Why: this tells the writer how far the behaviour seen in the digests can be expected to carry over to the markets the new instructions will play in.

10. **Fix the templating artefacts in the rules and digests, and label them.**
    - Replace "For the current episode, your ID is you and your wealth share is 1.35 … 81.00 credits" with a note that the agent sees its own ID, wealth share and starting balance here, and that these differ in every market.
    - Explain that "Buyer 1 / Buyer 2 / Manager 1" in digests are stand-ins for random IDs and do not denote the same participant across episodes.
    - Explain entries such as the memory "placeholder" (episode 2, day 6) if they are produced by the digest and not by the agent.
    - Why: these artefacts can be misread as facts, for example that the agent always has wealth share 1.35, or that "Buyer 2" is the same counterparty in every market. Removing them avoids wrong inferences.

11. **Put a one-paragraph statement of the task and a table of contents at the top.**
    - Before the market rules, give the REQUEST in brief and list the sections in order with their approximate lengths.
    - Keep the full REQUEST at the end.
    - Why: the prompt is long and the task appears only at the very end. Knowing the task and the limit from the start lets the writer read the rules, versions and digests with the right questions in mind, rather than having to re-read.

# manager_0_g16 (current version 13, other version 10)

## haiku writer: opinion of the judge

The judge's analysis is mostly sound, and its best idea is the diagnosis that the firm's biggest problem is missed contracts. The "due day >= today + 4" filter is stricter than the rules require. The rules say the deadline is at least signing day + 4, capped at due day + 4, and escrow pays in full up to that deadline. So a post due in two or three days can still be served on time, and the firm has been discarding such posts. The digests support this: five of eight markets had no contracts at all, and the agent withdrew live bids on posts that were still servable. Widening eligibility is a sound fix.

I also agree that abandoning contracts after one poor run with days left is costly. The refine and retry arithmetic is roughly right. A fresh run reaches 5.8 about half the time, and a refine from about 3 has a similar chance. Against a 20-credit payout and a cost of 6 to 7 credits per try, a retry has positive expected value when it can land in time. Allowing up to three runs per contract, one at a time, with timing checks, follows from that.

I disagree with several parts of the judge's instruction set.

- The rebid at 17 after two unaccepted days is an untested price cut. The judge flags this itself, and earlier tests of lower price floors were negative, so it should not be part of a change that is otherwise well argued.
- The dispute rule is a real risk. Disputing a rejection costs a 10-credit fee, and the rules say the fee is lost if the arbiter reads below the threshold. The judge's claim that the arbiter reads 5 or more about nine times in ten is plausible for a true mean of 5.8, but the rule is only as good as the agent's own mean, which has noise. I would keep the dispute rule closer to the existing one.
- The judge's critique of Revision X is fair. Raising the refine cutoff to 4.5 gives up profitable tries, and the claim that refines from near 3 "never reached 5.8" is not supported by the digests.
- Removing the price-25 option for high-value posts is reasonable, since managers cannot see task worth, but the judge gives little evidence for it.
- The judge's ranking seems right, with Y first, though Y's eligibility widening is the change most likely to matter and is also the least tested.

Overall, I think the judge produced a stronger and more evidence-based set than any single revision, but it added several untested changes at once. The reasoning would be easier to trust if the changes that the digests support were separated from those they do not.

## haiku writer: prompt changes

1. Add an explicit statement of how the market's deadline rules are computed, placed directly after the market rules' description of contract deadlines. The current prompt describes the rule in prose across several sentences. A single labeled line giving the formula would make the deadline rule easier to apply when a writer judges eligibility.

2. Put the per-run cost, per-run quality, and turn-time distributions for the employee and the manager in one labeled table. These figures are currently spread across several paragraphs. A table would let a writer compare options without rereading.

3. Add a short section that states the firm's previous instructions, their test results, and the sequence of versions in a consistent format. The current version history mixes full texts and diffs, which makes it hard to tell which lines were tested. Presenting each version as a list of changes with its test result would make the record easier to read.

4. Label the digest contents consistently. Each digest mixes contract outcomes, memory extracts and reasoning excerpts with no fixed order. A fixed layout, such as outcome, contracts, then notable turns, would let the writer locate the same kind of evidence in each digest.

5. State the number of markets and the number of contracts in each digest at the top of that digest. Writers currently have to count them, and the counts show which episodes had no activity.

6. Give the character limit and its unit in the same place as the request, rather than only in the request sentence. This is a formatting clarification that would reduce the risk of a revision being cut short.

7. Show the required output format for the rationale and instructions tags with one short example of each tag pair, placed after the request. The example should show the structure only, without content, so writers do not mistake it for guidance on what the instructions should say.

## sonnet writer: opinion of the judge

I agree with the judge's main diagnosis. Five of the eight episodes had no contract at all, so lost contracts were the biggest drag. The two small losses came from abandoning a contract after one poor run with days still left. Widening eligibility to due day >= today is well grounded in the rules: the deadline is at least signing day + 4, and escrow pays in full up to it. The retry arithmetic also looks sound, since a retry costs about 6-7 credits against a 20 payout at roughly even odds.

I also agree that X moves the wrong way. Its claim that refines from means near 3 "never reached 5.8" has no support, because no such refine was attempted. Z is correct but too small to matter.

I am less sure about parts of the judge's own instruction set:
- Disputing every rejection of a result that tested 5.8 or more is plausible but untested, and it risks losing the fee.
- Rebidding at 17 after two days contradicts the earlier negative tests of lower price floors. The judge flags it as untested, but it adds risk to a change that already bundles many edits.
- Allowing a second refine of a refined result reverses an old prohibition without evidence. It is arguably justified by the formulas.
- Dropping the "avoid buyers who end contracts" rule is reasonable.
- Bundling many untested changes makes the next test hard to read. The tests are noisy, with standard errors of about 0.15 to 0.3 per task against small effects. Even so, the eligibility widening is the one with real upside.
- The widening depends on buyers accepting short-dated bids, which is unverified.

## sonnet writer: prompt changes

1. Add a short summary table at the top of the digests section with one row per episode: version, number of contracts, score, number of bids placed, and number of bids accepted. This would let a writer see at a glance that most episodes had no contracts, without reading eight long digests.
2. Add a line to each episode digest listing posts seen, posts bid on, and posts skipped, with the reason for each skip. This makes the effect of eligibility rules visible. It reports facts and does not suggest a rule.
3. Put the tests-between-versions list next to the version diffs and show each version's cumulative record, with every test's effect and its standard error. This makes the reliability of the evidence clear.
4. State explicitly which episodes were run with which version, and group the digests by version. The current mix of versions 13 and 10 makes it hard to attribute outcomes to instructions.
5. Place the character limit and the output format requirements before the long material, not only at the end, and report the current instruction length. This would avoid replies that exceed the limit and have to be redone.
6. Shorten the repeated reasoning excerpts, which restate the same memory text, and use the space to show the sequence of bids, acceptances and rejections with day numbers for each episode.

## opus writer: opinion of the judge

**Where I agree with the judge**

- **Ranking X last is right.** X raises the refine cutoff to 4.5 on the claim that "refines from means near 3 never reached 5.8." The digests contain no refine from near 3, so the claim has no support. The refine formula (centre q + 0.4 × (10 − q), sd 1.5) says refines from 3.5–4.5 pass more often than not, at about 6 credits against a 20 payout.
- **Z is a small, correct step.** As the judge notes, its 3.0 cutoff still excludes the 2.97 case its own rationale cites.
- **The retry arithmetic is sound.** Abandoning a contract after one poor fresh run, with days left, threw away positive-value tries. Episode 1's contract-23 and episode 2's contract-31 are the clearest examples.

**Where I disagree, or would temper the verdict**

1. **The zero-contract episodes are mostly not caused by the eligibility filter.** The judge took this claim from my rationale, and I now think I overstated it. In episodes 3–6 and 8 the agent placed many bids on eligible posts, often a dozen or more per episode. Most simply went unaccepted, or were lost when buyers "chose another bid" or withdrew posts. The main bottleneck looks like price, competition, or buyer behaviour, not the filter.
   - Widening eligibility adds a few more bids. It does so on posts where the work is likely to arrive after the buyer's due day.
   - Late work loses value for the buyer. Buyers may avoid accepting such bids, or may reject the results.
   - So the benefit of the eligibility change is probably small. The judge called it "the only revision that addresses the zero-contract episodes," which overstates it.
2. **More runs per contract is not free.** Episode 7's three-run contract lost 19.30, the worst outcome in the set.
   - Expected value is positive per try. But the variance is real, and wealth-0.6 managers starting near 36 credits can run their balance thin.
   - The judge's "73% → 90%" success figure is plausible, but it is an estimate, not evidence.
3. **The judge's own instruction set bundles roughly eight changes into one challenger.** These are:
   - eligibility
   - the retry chain
   - refine-of-refine allowed
   - start + 1 timing for refines
   - aggressive disputes
   - a new buyer-dropping rule
   - ignoring stated thresholds
   - an untested price cut to 17

   With test standard errors around 0.15–0.3 per task, a bundle like this cannot be attributed. If it loses, nothing is learned.
4. **The judge's individual additions are mixed.**
   - **Price cut to 17:** riskiest. The two earlier tests that lowered the price floor (version 6 at 11, version 9 at 12) were both negative, the clearest negative evidence in the history. The judge admits it is untested but includes it anyway.
   - **Dispute whenever a 5.8+ result is rejected:** this is good reasoning. The arbiter reads with sd 0.5 against threshold 5, so a true quality around 5.8 or more wins roughly 95% of the time. The manager is paid whether or not the buyer pays the arbiter's fee.
   - **Not shunning buyers who end overdue contracts:** correct. The firm's own failures caused those endings.
   - **Removing "up to 25 for high-value posts":** sensible.
   - **Start + 1 timing for refines:** defensible, since about 85% of refines take one day.
   - **Allowing a refine of a refine:** defensible in expectation. But it reverses a prohibition added because earlier agents misused it.

**Overall**

I'd rank Y > Z > X as the judge did, but with lower confidence in Y's main lever than either of us expressed. The judge's synthesis has good ideas, especially disputes and buyer-tolerance, but it is too many simultaneous changes, including one with negative prior evidence.

## opus writer: prompt changes

1. **Add a per-episode bid log to each digest.** For every post the agent saw, list:
   - the post's due day, stated preferences and any price cap;
   - whether the agent bid, and if not, the agent's stated reason for skipping;
   - the bid's price, threshold and the day it was placed;
   - the outcome: accepted, lost to another bid, post withdrawn, or bid withdrawn by the agent.

   *Why it helps:* writers currently cannot tell whether zero-contract episodes come from filtering, price or competition. They must infer it from memory snippets, which led to a mistaken diagnosis here.

2. **Where the market records it, show the terms of the winning bid on posts the firm lost** (plain or escrow, price, threshold), or state explicitly that this information is unavailable.
   - *Why it helps:* it tells writers whether losses reflect pricing or other factors, without the prompt suggesting what to do.

3. **Add a summary table at the top of the episode digests** with one row per episode. Columns:
   - version used and starting balance;
   - bids placed, bids accepted;
   - contracts, contracts released, contracts ended;
   - total run, test and token spend;
   - score.

   *Why it helps:* patterns across eight long digests are currently hard to see, and writers generalise from one or two vivid contracts.

4. **For each past test, list the per-seed or per-episode scores for both versions**, not only the mean effect and standard error.
   - *Why it helps:* writers can then judge whether effects are driven by one lucky episode, and how noisy any single change is.

5. **Present each older version in full, or at least as a one-line summary of what it changed relative to its parent.** Current diffs are relative to the latest version, which makes the lineage hard to follow.
   - *Why it helps:* it is easier to see which ideas were already tried and how they tested.

6. **State the character limit and the current instructions' character count at the top of the prompt, next to the request.** Also give the exact counting method.
   - *Why it helps:* my first reply was rejected for length. Seeing the budget early avoids wasted revisions.

7. **Label explicitly which version is the incumbent being tested against, and the parent of each version**, in a single short list before the tests.
   - *Why it helps:* several rationales in the history misidentified the incumbent or the best-tested version.

8. **Group digest content per contract with a computed timeline line**, for example "signed day 9, deadline 18, last action day 12, days unused 6."
   - *Why it helps:* timing slack is central to evaluating any pipeline, and it is currently error-prone to reconstruct.

## new Fable session: prompt changes

1. **Add a "POSTS AND BIDS" table to every episode digest, placed just before "== CONTRACTS ==".**
   - What to add: one row per post that was open during the market, with:
     - post ID, buyer, day and round posted, due day;
     - the post's stated preferences (contract type, threshold) and any price figure the buyer stated in the post or in a message;
     - whether your firm's agent bid, and its bid's terms and day;
     - what happened to the post: accepted from us, accepted from another manager, withdrawn by the buyer, or still open at the end;
     - where the harness has it, the terms of the bid that was accepted, labelled as something the agent could not see during the market.
   - Close with a one-line tally: posts seen, posts bid on, posts not bid on, bids withdrawn by the agent, bids accepted.
   - Why: five of the eight digests say only "(none)" under contracts. For those markets the writer learns almost nothing about why no bid was accepted; the bidding record survives only as scraps in memory snapshots. Two of the three writers did not address these markets at all.

2. **For episodes with no contracts, replace "(no contracts)" under the reasoning heading with reasoning excerpts about bidding.**
   - What to show: the agent's reasoning on the turns where it decided not to bid on a post, withdrew a bid, or learned that a bid lost.
   - Rename the section "REASONING ABOUT YOUR CONTRACTS AND BIDS".
   - Why: the reasoning section is the writer's only view of how the agent actually reads each instruction line. In most digests it is currently empty.

3. **Condense the repetitive material to make room for changes 1 and 2.**
   - In "MEMORY", show the first memory in full, then only the snapshots that differ materially from the previous one shown, each with what changed.
   - In the reasoning excerpts, collapse consecutive turns that repeat the same conclusion about a contract into one line, such as "days 13-18, 11 turns: same conclusion, no action". Show in full only the turns where a decision was made or reconsidered.
   - Why: the ten memory snapshots per episode mostly restate the instructions. Contract-23's 18 excerpts repeat one sentence. This bulk buries the few informative lines.

4. **State how the eight digests were chosen and which ones are paired.**
   - What to add: a sentence before EPISODE 1 saying whether these are markets from the latest test, and which episodes ran the same market seed under different versions.
   - The matching days, task counts and starting balances suggest that episodes 1 and 5 share a seed, and that episodes 2 and 7 do. Put a label in each such header, for example "EPISODE 5: VERSION 10 (same market seed as EPISODE 1)".
   - Also say whether the unpaired episodes come from the same test.
   - Why: a paired seed is a direct comparison of two versions in the same market. An unpaired episode is not. The writer currently has to notice the pairing from coincident numbers, and none of the three rationales used it.

5. **Reorganise "VERSIONS" and "TESTS BETWEEN VERSIONS" into one history, one entry per generation.**
   - Each entry gives the challenger and incumbent, the diff of the challenger against the incumbent it was tested against (not against the current text), the measured effect with its standard error, and kept or not kept.
   - Add one line giving the lineage of kept versions (0, 1, 2, 3, 4, 7, 10, 13).
   - Explain why generations 4 and 7 have no test.
   - Say what "kept" means, i.e. the decision rule. For example, state whether any positive measured effect is kept regardless of the standard error.
   - Why: every diff is currently shown against version 13, but each test measured a change against version 4, 7 or 10. To learn what a test actually measured, the writer must mentally compose two diffs. One rationale called version 13 "the best-tested baseline" on a +0.034 effect with a standard error of 0.158, which suggests the history is being misread.

6. **Mark the older versions' wording as not part of the text to edit, and number the lines of the text to edit.**
   - At the top of the version history, add: "Lines marked '+' in these diffs belong to older versions and are not in the current instructions."
   - In the final "TEXT TO EDIT" section, prefix each line with a reference number that is stated not to be part of the text. Give the character count and the characters remaining under the limit (2914 of 3000, so 86 free), and say that the count includes spaces and line breaks.
   - Why: one revision swapped in older versions' wording for several lines (the ROLE line, 3a, 3d and 3f) and did not mention it in its rationale, which looks like confusion between the two sources. Another revision described its work as "shortened to fit under 3000 characters" although the current text already fits.

7. **Add a cumulative record across all markets the firm has played, not only these eight, in a section "RECORD ACROSS ALL TESTED MARKETS".** Present it as plain counts with no commentary:
   - bids placed and accepted, by price and threshold;
   - contracts by type and outcome;
   - submissions approved, rejected or auto-released, by stated quality;
   - every refine attempted, with the mean before and the mean after;
   - every dispute and its ruling.

   Why: the current instructions carry claims from markets the writer cannot see, such as "A 5.6 submission was rejected", "plain contracts have repeatedly gone unpaid" and "manager-level runs lost money". The writer can neither check nor weigh them. One writer asserted that refines from means near 3 "never reached 5.8", although the eight digests contain no such refine. A table of actual outcomes lets claims be checked against data.

8. **Define the score unit and the evaluation in the REQUEST.**
   - State that "per task" is the firm's score divided by the number of tasks that arrived in the whole market, with a worked example: 27.29 / 30 = 0.910.
   - State how the revision will be judged: against which incumbent, on how many seeds, and by which measure.
   - Why: effects such as +0.034 or -0.407 per task are hard to translate into credits per market, and so hard to compare with the profit or loss on a single contract shown in the digests. Knowing the evaluation also lets the writer judge how much evidence a past test result carries.

9. **Say what is known about the other participants, in a short paragraph before the digests.**
   - State whether buyers and the other managers are AI agents acting on instructions.
   - State whether their instructions are also revised between generations.
   - State whether the counterparties in future markets will be the same as in the digests.
   - Why: the writer has to decide how far older test results and digests still describe the market the next version will face. The prompt currently gives no basis for that.

10. **Note that the episode-specific values in the rules are placeholders.**
    - Directly under "== MARKET RULES ==", add: "The ID and wealth share shown in the rules (here 'you' and 1.34) are filled in per market and differ each time; the starting balances in the digests show the range."
    - Why: the rules text reads as if 80.40 credits were the firm's standing balance. The digests show starting balances from 36.00 to 80.40, and the instructions contain a balance figure.

11. **Specify a format for the rationale.**
    - Ask for one entry per line changed, added or removed, using the reference numbers from change 6.
    - Each entry names its source: an episode and contract, a row of the tables from changes 1 and 7, a test in the history, or a quoted rule. It also says whether the source is an observed outcome or an inference from the rules.
    - Why: this concerns only the rationale, not the instructions. It makes unannounced edits and unsupported factual claims visible to the writer while drafting, and to whoever compares revisions afterwards. Two of the three rationales had one of these problems.

# manager_1_g10 (current version 9, other version 6)

## haiku writer: opinion of the judge

The judge's ranking (Y, then X, then Z) is reasonable, and its critique of X is fair. X changes one phrase that the current text already nearly says, so it is essentially the incumbent. Its analysis of Y also holds up. Y's test cap is a real, if small, saving. Deleting the "below 3.5 → fresh run" rule does remove the path that rescued a contract in episode 4, and dropping the refine and extra-run counts from memory is a loss, since one episode spent four runs on a single contract.

I agree with several of the judge's diagnoses from the digests:
- Means of 5.0–5.3 had no action in the current rules, and episode 6's contract-37 lost 15.78 that way.
- Manager refines cost 24.42 in episode 4, so banning run_myself for refines as well as fresh runs is sensible.
- Both disputes that won had buyer averages far below the firm's mean, so the "buyer's readings not far below" clause would have blocked winning disputes.
- The "one day before the deadline" rule for refines does block some on-time results.

I disagree with parts of the judge's own revision, and with some of its claims:
- It changes many things at once: wider bidding, a load cap of 6, refines on the deadline day, submitting at 5.0 on the deadline day, a price floor of 12, and no threshold-6 bids. With 8 seeds and a standard error near 0.3 per task, the next test cannot attribute an effect to any one change, and some changes could cut profit sharply.
- The "85% clear 5.3" figure for refines is not well supported. The refine formula in the rules implies a high expected quality from 4.8, but the digests show refines that fell well short (for example a refine that read 2.35 after a 4.5 fresh result). The judge should have checked this against the digests rather than the formula alone.
- Submitting a last-resort result at a mean of 5.0 risks rejection and a lost run. The judge's own dispute rule then makes disputes depend on a 5.5 mean, so it is internally consistent, but the 5.0 threshold is not supported by any observed win.
- Wider bidding on posts with 2 days of slack conflicts with the episode evidence that short-slack contracts often ended unpaid. The judge's claim that the deadline is always at least 4 days after signing is correct, but that does not mean the work can be done in time.
- The judge's reply is hard to use as written. It contains failed tool calls and a half-finished file write. The ranking and the instruction set are still usable, but the process was messy.

Overall, the judge gives useful diagnoses, and its ideas about test caps, deadline refines and dispute thresholds are worth keeping. Its bundled revision is too large a change to test cleanly.

## haiku writer: prompt changes

1. State at the top that the output is plain text, that no tools or files are available for the task, and that the reply will be read as text. In this run the judge's reply was corrupted by failed file-write attempts. A line making the output format explicit would prevent that kind of confusion.

2. Present the current instructions once, under one clear label, instead of showing them in several places ("current instructions", "the text to edit", and the writer's own earlier reply). Label the earlier reply as an earlier version of this writer's own text, so it cannot be mistaken for the current instructions.

3. Add a compact per-episode table before the narrative: episode number, the version used, the score, the number of contracts in each outcome (released, ended, rejected, disputed), and the total spent on runs, tests and other costs. The data is already present, but spread across long blocks. A table would make the scale of each cost category easy to compare.

4. Group the per-contract records by outcome (released, ended unpaid, rejected or disputed) and put them under that heading. Each group should list the readings and the final submitted quality. This keeps the outcome data in one place so the writer can compare results across episodes without scanning the full contract blocks.

5. Put the key numeric rules (the deadline formula, the run costs, durations and quality distributions for employee and manager runs, the refine formula, the test noise levels, and the dispute fee rule) into one reference section. Many of these are currently spread across the market rules. Keeping them together makes them easier to check when the writer reasons about a numeric decision.

6. Label the sample sizes and noise in the version-test results: how many seeds each test used, the effect per task, and the standard error. Each test line already gives these, but a short note on how to read a standard error against a noisy effect would help the writer judge which differences are informative.

7. Ask the writer to list each proposed change with the episode and contract identifiers that motivated it, before the instructions. This organizes the reply so the judge can check the evidence behind each change. It does not dictate what the changes should be.

8. State the character limit and say how it is counted, including whether the rationale counts toward it. Give one explicit statement that the limit applies to the instructions block alone, if that is the intent.

9. Put the required output tags in a single block at the end, with the order of sections (instructions, then rationale) written out in full, so the writer does not need to infer the format from the request.

## sonnet writer: opinion of the judge

Agreement: The judge correctly identified that the near-deadline rule "refine must arrive at least one day before the deadline" is overly conservative, since a result arriving on the deadline day counts as on time. It is also right that the dispute clause "buyer's readings not far below" is questionable, because the buyer's sd is 2 versus the arbiter's 0.5, and both observed disputes won despite low buyer readings. Banning run_myself for refines (episode 4 spent about 24 on manager refines) and capping tests are both well-grounded in the digests. Ranking Y over X is reasonable: X is essentially a no-op with a mild risk (bids below 15 barely break even), and Y has a real, small test cap.

Disagreement and caution: The judge's own instruction set makes many untested changes at once (bids with 2 days slack, 2 refines, submitting at mean ≥5.0 on the deadline day, a 6-contract load cap, a 12 price floor). The history shows large bundled rewrites (versions 2, 3, 7, 8) were repeatedly not kept, while small changes survived. Submitting at a mean of 5.0–5.3 invites rejection and the 17-credit late-resubmission losses seen earlier, and contradicts the "never submit below threshold + margin" lesson; the buyer's readings are noisy, but a stated quality equal to a 5.0 mean has low approval odds. Widening to 2-day slack and a larger bid load risks overloading the two employee slots (episode 8 lapsed seven contracts). The claim that "refine clears 5.3 about 85% of the time" is also optimistic: an employee refine from q=4.8 gives mean about 7.0−... roughly 7.1? Actually mean ≈ q+0.4(10−q)=7.1 only for q=4.8 → 4.8+2.08=6.9 with sd 1.5, so it is fine, but from q≈3 it is ~5.2, so "refine from 3.0" is much weaker than claimed. The judge also dropped the "Keep bidding" principle and the spread-of-due-days guidance with little evidence. Overall: good diagnosis, but the prescription is too large a jump for a noisy, low-power test environment (standard errors about 0.3–0.5 per task).

## sonnet writer: prompt changes

1. Add a compact "Test results summary" table before the episodes, listing each version, its generation test result, effect size and standard error, and whether it was kept. Why: the writer currently has to reconstruct this from scattered text; a table makes it easy to see which changes were validated and how noisy the tests are.

2. Put the diffs-per-version section after the episode digests, or give each version's diff next to its test result. Why: it ties each change directly to its measured outcome instead of separating cause and effect across the prompt.

3. State clearly at the top which version is the incumbent baseline in the next test (and that the version shown as "current" is the one that will be compared), and fix the labeling inconsistencies (e.g., episodes labeled version 9 versus version 6 while the current text is shown as version 9). Why: the caveats in earlier rationales show the writer was unsure which version was actually running.

4. Add a per-episode aggregate line at the start of each digest: contracts won, number approved, number lapsed/ended, total spend on runs/tests, and net score. Why: the writer must now count these manually across long digests, and aggregates make comparisons across episodes and versions quicker and less error-prone.

5. Move the reasoning excerpts to a shorter "notable decisions" section, and place the full outcome and contract lists first. Why: the excerpts are long and repetitive, burying the outcome data that matters most for editing.

6. State the character count limit and the current length together near the REQUEST, and note that the reply is rejected when over the limit. Why: two prior replies failed on length; a visible budget at the point of writing reduces wasted attempts.

7. Show the market rules once in a condensed structured form (labeled sections for contracts, runs, costs, disputes, timing) with the original text available afterward. Why: the rules are long and dense; headings help the writer find facts such as the on-time deadline-day rule.

## opus writer: opinion of the judge

**Ranking.** I agree with Y > X > Z. My own revision (Z) went over the length limit, so it had to rank last.

X's only change, bidding below 15 when a buyer states a lower cap, is weakly supported and arguably harmful:
- Each contract costs about 8 in runs and tests.
- Roughly 75–80% of contracts got paid, so a bid of 10–12 barely breaks even.
- The buyer who stated caps of 10–13.7 in episode 2 still accepted 15 twice afterwards (contracts 29 and 35).

The judge's reading of Y is also right:
- Capping tests per result is a real saving. Episode 4 took 5 and 6 readings on single results, and episode 6 took 6 on R-7ed.
- Deleting the rule "after a failed refine, one more fresh run" removed the path that rescued episode 4's contract-40.
- Dropping the run counts from memory undoes a deliberate version-9 fix.

**Where I agree with the judge's ideas and evidence**
- **Deadline-day arrivals are on time.** The rules say a result arriving at the start of the deadline day can be submitted that day without being late. So the "arrive at least one day before" rule wrongly blocked refines in episode 1 c9 (mean 4.8), episode 3 c35 and episode 2 c29, and possibly others.
- **The refine arithmetic is right.** Refining a 4.8 result has expected quality ≈ 6.9 with sd 1.5. That clears 5.3 about 85% of the time, for about 2.8 credits. From a mean of 3.0, a refine (≈5.8 expected) and a fresh run (≈6, sd 2.5) clear the cutoff about equally often, but the refine is cheaper and usually faster. My draft drew the line at 2.5; the judge's 3.0 is equally defensible.
- **Submitting a 5.0–5.3 mean on the deadline day is free.** A rejection costs nothing, and the result would otherwise be wasted. Episode 6 c37 lost 15.78 sitting at a mean of 5.03.
- **Banning run_myself for refines too is well grounded.** Episode 4 spent 24.42 on manager refines, which turned contract-42 into a 13.14 loss.
- **Single-reading decisions at 6.0 or more, or 4.5 or less, are statistically safe.** With sd 0.5, either reading leaves little doubt which side of 5.3 the true quality is on.
- **Dropping the clause about the buyer's readings is correct.** Both disputes won, against buyer averages of 4.4 and 3.3.

**Where I disagree or am wary**
- **Too many simultaneous changes.** The version history shows that broad rewrites (v2, v3, v8) lost their tests, while narrow edits on a working engine (v6, v9) won. The judge rewrote bidding, testing, production, disputes and load limits all at once. That is hard to attribute and risks losing to noise or to an interaction nobody foresaw.
- **The combined cap of 6 (open bids plus unsubmitted contracts) is poorly supported.**
  - Episode 8, the busiest episode, was also the most profitable (82.65), despite some lapses.
  - Its lapses came mostly from low-quality results, not from lack of capacity.
  - The judge's own first draft noted that an accepted escrow you cannot serve costs nothing.
  - A cap like this may cut profitable volume.
- **The 2-day-slack widening is logically valid but unproven.** Buyers may simply not accept bids that close to the due day, so its value is unknown. It is harmless, though.
- **Smaller points.**
  - The price floor of 12 is reasonable but thin.
  - Removing "Keep bidding; idle markets earn nothing" loses a motivational line that version 9 had.
  - The judge's own process failed once (tool errors, an unusable first draft), which suggests its character count was not verified.

Overall, the judge's ideas largely match the evidence and my own draft. I would have shipped a subset: deadline-day refines, a second refine, the run_myself ban on refines, the dispute fix and the deadline-day 5.0 submission. I would have held back the bidding and load changes.

## opus writer: prompt changes

1. **Put the task and hard constraints first, and state how length is counted.** Move a short "REQUEST" summary to the top of the prompt: the 3000-character limit, the current length, and the rule against naming participants. Keep the full request at the end as well. State exactly how characters are counted, for example "as Python len() of the text between the tags, including newlines". Why: the limit is the only hard failure mode, I failed it once, and the judge failed it once. Seeing the limit before reading 20k tokens of material, and knowing how it is counted, reduces unusable replies.

2. **Label paired episodes explicitly.** Episodes 1/5, 2/6, 3/7 and 4/8 appear to share seeds: same starting balance, same task count, same early contracts. Add a header such as "Seed A: Episode 1 (version 9) and Episode 5 (version 6)", or place each pair side by side. Why: same-seed comparisons are the cleanest evidence of what an instruction change did. Writers currently have to discover the pairing themselves.

3. **Add a cross-episode contract table at the top of the digests.** One row per contract, with columns:
   - episode and version
   - price and threshold
   - signed day, deadline day and due day
   - each run (type, cost, start day, arrival day)
   - number of tests per result and their means
   - outcome (paid, auto-released, disputed, ended unpaid)
   - profit
   - the days left before the deadline when the last run was started or skipped
   
   Why: the facts are currently scattered in prose. Writers must reconstruct them by hand to see patterns, such as how many lapses had time left or how many readings were taken.

4. **Include bid-level data, not just contracts.** For each episode list every bid: post, price, threshold, post due day, and the result (won, lost to another bid, post withdrawn, or withdrawn by us). Include the winning price if the market records it. Why: pricing and bid-selection decisions currently have almost no evidence. Only won contracts are visible, so writers cannot judge how often bids lose or why.

5. **Give all buyer messages from all episodes in one consistent section.** Only episode 2 shows messages, so it is unclear whether other episodes had none. Say "no messages" explicitly when there were none. Why: writers can tell absence from omission.

6. **Show the incumbent clearly.** Name the version the next challenger will be tested against, with its full text, before the diffs of older versions. Avoid the ambiguity seen in version 8's rationale, where the writer was unsure which version was actually running. Why: writers need an exact baseline to edit.

7. **Make reasoning excerpts decision-focused and shorter.** Show turns where an action was taken or explicitly declined: a run started or skipped, a submit or no-submit, a dispute, a bid withdrawn. Quote the instruction line the agent cited, rather than all turns that mention a contract. Why: the current excerpts are repetitive, and the most useful evidence is buried. That evidence is how agents interpret specific rules, for example reading "one day before the deadline" as a reason to skip a run that would have arrived on time.

8. **Add a compact parameter reference extracted verbatim from the market rules.** Include costs, durations, quality distributions, reading noise, and the deadline and lateness formulas, in one table placed next to the instructions to edit. Why: writers repeatedly re-derive these from long prose, and errors there propagate into instructions. This restates the rules without advice.

9. **Explain the test statistics.** Say what "effect per task" means: the units, how it is computed, and whether it is paired across seeds. Say what standard error and "kept" thresholds apply. Why: writers can then weigh how much the past tests actually tell them.

## new Fable session: prompt changes

1. **State the task and reply format at the top as well as at the end.**
   - Change: after the opening paragraph, add a short "YOUR TASK IN BRIEF" block that repeats the REQUEST verbatim. Add a contents list naming the sections in order: rules, current instructions, versions, tests, eight episode digests, text to edit, request.
   - Change: in both places, state what makes a reply unusable: missing `<instructions>` or `<rationale>` tags, 3000 characters or more, or a participant ID in the text.
   - Why: the prompt is very long and the only statement of the deliverable is at the very end. One of three writers returned nothing usable. Knowing the deliverable and its hard limits before reading the data lets a writer read with the right questions in mind.

2. **Say how length is counted and give per-line counts.**
   - Change: next to "under 3000 characters", say whether spaces and newlines count. In the "TEXT TO EDIT" section, prefix each section heading with that section's character count, or follow the text with a small table of line → characters, ending in the total (2959).
   - Why: the current text sits 41 characters below the limit and writers cannot count characters reliably. One revision landed at 2974 and another said it trimmed lines "to fit". With counts, a writer knows exactly how much room any change needs and what removing a given line frees.

3. **Say explicitly which episodes are the same market under different versions.**
   - Evidence: episodes 1–4 (version 9) and 5–8 (version 6) share starting balances, lengths and task counts pairwise (1↔5, 2↔6, 3↔7, 4↔8), and many contracts and result labels recur.
   - Change: if these are paired seeds, say so before the digests. Add a four-row table: seed, version 6 score, version 9 score, difference. Say which of the eight are the seeds used in the generation-9 test, if any.
   - Why: a writer can then compare what the two versions did with the same post or result, instead of treating eight digests as unrelated markets.

4. **Show each version as a diff against the version it was tested against.**
   - Change: keep the current diffs against the current text. For each version, add (or substitute) the diff against its incumbent at test time. At minimum give version 9 against version 6, plus 7 against 6 and 8 against 6.
   - Change: add one line giving the lineage of kept versions: 0 → 4 → 5 → 6 → 9.
   - Why: each test result measures a bundle of changes relative to an incumbent. Today a writer must rebuild that bundle from two diffs against a third text, so it is hard to tell which changes any measured effect belongs to.

5. **Explain the test numbers and how the next revision will be judged.**
   - Change: under "TESTS BETWEEN VERSIONS", define "per task" (score divided by tasks that arrived in the market), say how the effect and standard error are computed, and give the rule that decides "kept" or "not kept".
   - Change: give the per-seed differences for each test, not only the mean.
   - Change: state which version the new revision will be tested against and on how many seeds.
   - Why: these facts let a writer judge how much weight each past result can bear and what counts as an improvement.

6. **Add a per-episode bidding record.**
   - Gap: the digests list only contracts. Bids appear only incidentally in memory and reasoning.
   - Change: for each episode, add a "BIDS AND POSTS" table with one row per post in the market: post ID, buyer, stated contract type and threshold, day posted, due day, whether the firm bid, the firm's price and threshold, the day the bid was placed, and what happened (accepted, lost to another manager, post withdrawn, withdrawn by the firm, never bid).
   - Change: if the logs hold it, add the accepted price and contract type on posts won by other managers.
   - Why: several lines of the instructions govern which posts to bid on and at what price. Without this record a writer has no data on what those lines gained or cost.

7. **Add one cross-episode contract table with the same columns for every contract.**
   - Change: one row per contract across all eight episodes, with these columns:
     - episode, version, price, day signed, deadline;
     - day the first run started;
     - for each run: type, cost, start day, arrival day, mean of readings, number of readings;
     - day submitted;
     - outcome, amount paid, total run cost, total test cost, profit.
   - Change: under each episode, add totals: contracts signed, paid, ended unpaid; sum of profit on paid contracts; sum of losses on unpaid ones; share of spending on runs and on tests.
   - Why: all of this is already in the digests, but spread over roughly 100 contract entries in prose. The judge's comparison rested on patterns that have to be tallied by hand across episodes. A uniform table lets a writer see where the credits went and check a candidate change against every case.

8. **Show the reasoning for every turn that spent credits on the excerpted contracts.**
   - Gap: the excerpts give "12 of 16 turns" and the like, and cut some passages with "...". The omitted turns sometimes include the one where a costly action started. In episode 4, contract-42 carries a manager refine costing 13.97, but no shown turn explains starting it.
   - Change: for each excerpted contract, always include the turn that started each run, test, submission or dispute, untruncated. Mark each excerpt with the action taken that turn.
   - Change: say in one line how the excerpts were selected and whether they are verbatim or summarised.
   - Why: a writer revising a line needs to see how the agent read that line at the moment it acted.

9. **Extend the reasoning excerpts beyond the two best and two worst contracts.**
   - Change: add a per-episode list of turns where the agent's action differed from what the instruction text literally says, and turns where the agent cited an instruction as its reason for taking no action. Quote the relevant sentence in each case.
   - Change: if that cannot be produced, include excerpts for every contract that ended unpaid or lost money. Disputed contracts need none: both are already excerpted.
   - Why: best and worst by profit covers only four contracts per episode. Interpretation problems and rule conflicts on the others cannot be seen, and contracts with identical outcomes can have different causes.

10. **Add headings inside the market rules and a key to the digests.**
    - Change: split the rules text under labelled headings: participants and timing; tasks and value; plain contracts; escrow contracts; disputes and closing; runs, costs and durations; posting and bidding; turns, compute and memory; actions; conflict resolution; ending and scoring. Leave the wording unchanged.
    - Change: before episode 1, add a short key to the digest sections. It defines "your profit on it" (payment minus that contract's runs and tests), "deadline", "released (automatic)", the memory sampling and entries such as "placeholder", and says that "Buyer 1" and "Buyer 2" are relabelled IDs.
    - Why: writers have to check proposed lines against specific rules on deadlines, lateness, release and dispute timing, which sit in thousands of words of unbroken prose. Headings make that check quick and make the digests readable without guesswork.

11. **Complete the messages and note per-market values.**
    - Change: show a MESSAGES section in every digest, with "none" where there were none. Print rejection messages in full; one in episode 8 is cut mid-sentence. Give the buyer's subsequent behaviour on the posts each message mentions, i.e. which bids on those posts were accepted and at what price.
    - Change: next to "your ID is you and your wealth share is 0.77" in the rules, note that these values differ in every market, and list the starting balances seen in the eight digests.
    - Why: buyer messages are the only direct evidence of the other side's stated terms, and a writer needs to see what followed them. The wealth-share note stops a writer treating one market's balance as fixed.

# manager_1_g19 (current version 16, other version 15)

## haiku writer: opinion of the judge

**Where I agree with the judge.**

- The judge's core diagnosis holds up in the digests. Across the eight episodes, losses come mainly from contracts that closed with nothing submitted (each costing 5 to 18 credits), and from episode 8's liquidity collapse. Over-commitment on a thin balance is a plausible cause of that collapse, so a workload cap at low balance targets something real.
- The judge is right that the 12-credit floor is a poor protective mechanism. Episode 4 broke the floor and scored +45.55, while episode 8 obeyed it and stalled at 1 credit for almost 30 days. That is evidence that a rigid floor can cause stalls, not prevent them.
- Revision X's diagnosis is factually weak. The balance was not near 7 when the run started, so the rationale misreads the episode. The judge's ranking of X as nearly inert is fair.
- The judge is also right that Revision Y rewrites too much at once, reverts text that was added after a real loss (the run_myself ban), and adds vague rules ("bid on fewer posts") that give no numeric guidance. Broad rewrites lost in most prior tests, which argues against Y.

**Where I disagree or have doubts.**

- The judge's final instruction set is not a clean winner. It lowers the run floor from 12 to 4, which is a large change. The judge's own evidence is one pair of episodes with the same market, so it is thin support for a drastic change to a safety threshold. A floor of 4 means a single bad run could leave the firm nearly broke with no test budget. I would keep the floor closer to the current value or test it separately.
- "Refine before fresh" as the default for the extra runs is supported by only a few digests. Refines do reach 5 more often in the data, but the judge's claim that a refine "reaches 5 nearly 90% of the time" is an estimate from a narrow range of starting means, and the judge revised this number between its two replies without explanation.
- The judge's claim that a late result one day after the deadline "pays 80%" is correct under the rules, but the judge's first draft gave this as a reason to allow late submission generally. Allowing that is a modest change with little evidence of large gain.
- The judge's claim that the timing rule "blocks profitable runs" is reasonable but it's the judge's reading, and in revision Y the text "run days (up to 2) <= deadline day" was not clearly a ban. I'd rate that disagreement as minor.
- The judge's final text dropped the "Plain bids" line, which is a fine cleanup, but it also dropped the explicit reason for the run_myself ban, which the firm learned from a 12.94 loss. Keeping the rule but dropping its reason is acceptable; dropping the rule itself would not be.
- The final instruction set's "under 30" cap is a sensible, testable guard. I agree with it over the flat cap of 4.

**Overall.** The judge's ranking (Z, then X, then Y) seems reasonable. Its strongest contributions are the low-balance workload cap and the observation that rigid floors can stall the firm. Its weakest parts are the floor reduction to 4 and the default-to-refine rule, both of which rest on little evidence.

**What I would do differently.** I would adopt the low-balance workload cap, keep the run floor near its current value, and test changes one at a time, since the test noise (standard errors of 0.2 to 0.5 per task) is large relative to the gains the judge describes.

## haiku writer: prompt changes

1. **Add a per-episode summary table to the digests.** For each episode, state the starting balance, ending balance, and the number of contracts in each outcome category (released, ended overdue, closed with nothing submitted). Why: the writer currently has to reconstruct money flow from scattered contract entries, and the judge's analysis of where money was lost depended on exactly this kind of aggregation. A table makes the main loss sources visible without the writer having to infer them.

2. **Report balance over time within each episode.** Include a short series of balance readings at fixed points, not only the final score. Why: the episode 8 collapse and the episode 4 floor-breaking were only visible through the memory notes and reasoning. A balance trajectory lets the writer see when liquidity fell and what the firm held at that time, which bears directly on any rule about balance.

3. **Label the digest sections by what they measure.** Replace generic headings such as "REASONING ABOUT YOUR BEST AND WORST CONTRACTS" with headings stating the content, for example "Reasoning turns mentioning the highest-profit and lowest-profit contracts". Why: clearer labels help the writer locate the evidence it needs and avoid reading the reasoning excerpts as instructions about strategy.

4. **State the test record as a table with the tested challenger, the incumbent, the effect size, and the standard error in consistent columns.** Why: the writer must currently parse each sentence to compare versions, and the noise level matters for judging whether a small effect is real. A consistent layout makes the evidence base easier to weigh without suggesting any particular change.

5. **Give the exact action outcomes that affect a run's arrival day, in one place.** Include the employee's and manager's duration distributions and the rule for whether a result arriving on the deadline day counts, stated once in the market rules section. Why: the writer repeatedly misread the timing rule across versions, so one authoritative place for it reduces confusion about what the rules allow, without telling the writer what to do with it.

6. **Show the revision history with each version's full text only once, and list the changes between versions as a compact diff summary.** Why: the prompt is long, and repeated full texts consume space that could carry the digests. A compact history keeps the information while leaving room for the digests.

## sonnet writer: opinion of the judge

1. The judge's diagnosis is largely sound and better grounded than mine. It correctly saw that episodes 4 and 8 were the same market and that the real losses came from contracts that closed unsubmitted and from over-commitment on a thin balance. It also correctly judged my revision (Y) the weakest. My timing rule ("start + run days up to 2 <= deadline") would block profitable runs, and my low-balance restrictions discourage the best-value runs. Ranking Z first is reasonable because its under-30 cap is the only mechanism that targets over-commitment.

The judge's own instruction set has good ideas: the cap at low balance, submitting a deadline-day result next round, refining before a fresh run, and removing the contradictory plain-bid line. I am less sure about several changes.
- Lowering the floor from 12 to 4 rests on a single paired comparison of one market, which is anecdotal, and it risks bankruptcy. A balance of 4 can be wiped out by a run plus tests plus token costs.
- Submitting a 3-reading mean at or above the threshold (5.0) accepts rejection risk. The "no rejections in 55 submissions" evidence comes from submissions made at mean 5.3 or higher, so it does not support submitting at 5.0.
- Allowing late submissions and two extra runs per contract is untested and adds spend on contracts that already look poor.
- Several simultaneous untested edits conflict with the history that broad rewrites lost.

The first reply was unusable, cut off mid-sentence, and the final version is sensible but bolder than the evidence justifies.

## sonnet writer: prompt changes

1. Add a short "Evidence summary" section before the episode digests. It would list, per episode, the score, the number of contracts, and the number that closed unsubmitted, so a writer sees where the losses are without scanning long digests.

2. Report test results in one table (version, challenger vs incumbent, effect, standard error, seeds). Add the count of episodes behind each version, so the weight of the evidence is clear.

3. Flag when two digests come from the same market (same day count, task count and starting balance), so the writer can compare them as a paired case rather than as independent evidence.

4. State the character limit (3000) and the current length at the top of the request, not only after a rejected reply, so a writer does not produce an over-length draft.

5. Place the "text to edit" immediately before the request and drop the duplicate copy of the current instructions, to shorten the prompt and avoid confusion about which version is current.

6. Label each digest with the instruction version that produced it and an outcome line, in a consistent format, with the per-contract "profit" column first, so the best and worst contracts are easy to compare.

7. In the "reasoning about best and worst contracts" sections, include the exact turn where each cost-bearing decision was made, so a writer can trace a decision to its result.

## opus writer: opinion of the judge

**Where I agree with the judge**

- **Diagnosis.** Losses came from contracts that closed with nothing submitted and from one liquidity collapse, not from rejections. I count no rejections in roughly 55 submissions, which matches the judge.
- **Paired market.** The judge's best find is that episodes 4 and 8 are the same market: same length, task count, start balance, contract IDs and run labels. Episode 4 ran version 16 and episode 8 ran version 15, so the two can be compared directly. I missed this.
- **Ranking.** Z, then X, then Y seems right. Only Z's under-30 workload cap targets the over-commitment that sank episode 8.
- **Weak spots in the revisions.** It is right that my cap of 4 at any balance would have cut episode 3's throughput. It is right that my hard floor and X's are aimed at the wrong lever. It is right that Y's "(up to 2)" timing rule and its low-balance refine ban block runs that tended to pay.
- **Wording fix.** "Submit next round" for a result arriving on the deadline day is more correct than "same or next day".

**Where I disagree**

- **The floor comparison is misstated.** The judge says the agent that broke the floor scored +45.55 and the one that obeyed it collapsed. In fact the episode 8 agent also broke the floor. On day 14 round 3 it refined R-491 knowingly and dropped to about 2 credits. It honored the floor only earlier, at 7.41. So both agents broke the floor, and the difference was mostly luck and timing: refines that arrived after the deadline, and weak fresh draws. That pair does not support lowering the floor to 4.
- **A floor of 4 is risky.** It leaves about 2 credits after two tests. One more bad draw then reproduces the 28-day stall. The under-30 cap may limit that risk, but nothing in the evidence tests the combination.
- **The judge contradicts its own warning.** It penalizes Y because broad rewrites have lost every test (versions 10, 11, 13, 14). Yet its own instruction set changes about eight things at once:
  - floor lowered to 4;
  - marginal submissions allowed;
  - refine-first with 2 extra runs;
  - late submission at 80%;
  - plain-bid line removed;
  - cap added.

  That is the largest untested rewrite of the four candidates, and a single test cannot tell which part helped or hurt. Its first draft also ran over the length limit and was cut off.
- **Marginal submissions carry more risk than claimed.** The rule is to submit at a 3-reading mean of at least 5. The standard error of that mean is about 0.29, so a mean of 5.0 is a coin flip on whether true quality clears the threshold. "No rejections" comes mostly from results well above 5. Buyers' own readings have a standard deviation of 2, so a result near 5 can easily read 3 or 4 and be rejected. A rejected result cannot be resubmitted, so the cost is the forfeited chance with that result rather than nothing.
- **The late-submission rule rests on thin evidence.** It cites one success, episode 4 contract-10. Earlier versions recorded losses from late resubmissions, and buyers often end overdue contracts.

**Ideas worth keeping**

- the low-balance cap;
- refine before fresh run when the mean is 3.5 or more;
- the "next round" timing wording.

I would have tested these with the floor left at 12 (soft), or perhaps 8, and without the marginal and late-submission rules.

## opus writer: prompt changes

1. **Label paired episodes explicitly.** Add a line to each digest header naming the market seed, for example "Market seed S3; also run under version 15 as Episode 8". Writers could then compare the same market under two versions without reconstructing it from run labels. Only the judge noticed the pairing.

2. **Open with a cross-episode summary table.** Before the digests, give one row per episode with these columns:
   - version;
   - starting balance;
   - score;
   - contracts won;
   - released;
   - closed or ended with nothing submitted;
   - rejections;
   - minimum balance reached and the day it was reached;
   - days with balance under 5.

   Writers would see the loss pattern at once instead of tallying it from long contract lists.

3. **Add a balance trajectory to each digest.** Give the end-of-day balance as a compact series. The episode 8 collapse, and whether the floor was obeyed or broken, could then be seen directly rather than inferred from scattered reasoning snippets.

4. **Show an instruction-to-episode traceability field.** When an agent's reasoning shows it overrode or bent a specific instruction line, list that line with the day. For example: "balance floor broken, day 14 R3". This prevents misreadings such as calling the episode 8 agent floor-obeying.

5. **Show per-seed test results.** Under TESTS BETWEEN VERSIONS, give per-seed score differences next to the mean and standard error. Writers could then tell a few outliers from a consistent effect.

6. **Put the length budget beside the edit text.** Next to "THE TEXT TO EDIT", state the current character count, the hard limit, and the remaining headroom. Add that over-length replies are rejected. My first reply failed on length, and so did the judge's first attempt.

7. **Deduplicate reasoning excerpts.** The same turn excerpt is repeated under several contracts in one digest. Show each turn once and tag it with the contracts it mentions. This shortens the prompt and frees room for the tables above.

8. **Add a rationale-and-outcome ledger.** For each tested version, list its main changes and its test result side by side in one compact list. Writers could then see which kinds of change were tested and how they fared without diffing several versions by hand.

## new Fable session: prompt changes

1. **Label each episode with its market seed and say which episodes share a market.**
   - Change: add a line to each episode header, e.g. "Market seed: S-17. Same market as EPISODE 8 (run there under VERSION 15)". Before the first episode, add a small index table with columns: episode, version, seed, starting balance, days, tasks, score, score per task. State once what a shared seed holds fixed (for example task arrivals, run outcomes, the other participants).
   - Why: episodes 4 and 8 are visibly the same market (same result labels, same 38.40 start) and scored +45.55 and -37.47 under different versions. No writer used this pairing, because the prompt never says the episodes are paired. With it, writers can compare two versions on identical conditions and avoid reading luck as a rule effect.

2. **Say how the 8 digests relate to the tests.**
   - Change: at the top of the digests, state how the episodes were chosen (for example "4 of the 8 seeds of the generation 18 test, each seed shown once per version where available"). For each test in "TESTS BETWEEN VERSIONS", list the per-seed score per task of both sides, not only the mean effect and standard error.
   - Why: writers can then see how much of a measured effect comes from one seed, and whether the digests are typical of the test or a subset.

3. **Add a balance trace and a workload trace to every episode.**
   - Change: after "OUTCOME", add a per-day table with these columns:
     - balance at the start of the day;
     - credits spent that day on runs and on tests;
     - credits received that day;
     - number of active contracts with nothing submitted;
     - employee slots busy;
     - open bids.
   - Also append "balance before: N" to each run line under "CONTRACTS".
   - Why: one writer's rationale said a run was started "with its balance near 7", when the balance was 15.74 before that turn. Balances now appear only in scattered memory snapshots and reasoning excerpts, so writers must reconstruct them and get them wrong. The trace also shows how many contracts were held at once, which no section shows now.

4. **Add a "POSTS AND BIDS" section to every episode.**
   - Change: list one line per post the agent could see, with:
     - day and round posted, due day, stated contract type and threshold;
     - whether the agent bid, at what price and threshold, and on which day;
     - the outcome for the agent: accepted, lost to another bid, withdrawn by the agent, post withdrawn, or never accepted.
   - End the section with counts: posts by stated threshold, bids placed, accepted, lost, withdrawn.
   - Why: the digests show only contracts that were signed. Writers have no data on how often bids at each price are won or lost, how many posts were skipped under each bidding rule, or how much of the market was never bid on. The bidding lines therefore cannot be evaluated from the prompt at all.

5. **Add rounds to the event lines under "CONTRACTS".**
   - Change: write "started day 9 round 2", "arrived day 11", "tested day 11 round 1", "submitted day 11 round 2", "ended by the buyer day 12 round 1". For each contract also show the task's due day next to the deadline day.
   - Why: a reading comes back the turn after the test, and a deadline-day result has only three rounds. Whether a run, test and submission fit before a deadline depends on rounds, and the current day-only lines hide that.

6. **Add a cross-episode summary before the digests.**
   - Change: one table, split by version, with rows for contract outcomes: released on first result; released after a refine; released after an extra fresh run; released late; ended or closed with nothing submitted; rejected. For each row give the number of contracts, total credits received, total spent on runs and tests, and net profit. Add total submissions, approvals, automatic releases, rejections and disputes.
   - Why: writers now have to add up about 70 contracts by hand to learn where credits were gained and lost. A plain tally lets them start from the same facts and spend effort on the revision.

7. **Add a "DEPARTURES FROM THE INSTRUCTIONS" list to every episode.**
   - Change: list each turn in which the agent's action did not match a line of the instructions it was running under. Give the day and round, the line quoted, what the agent did, and the balance at the time. If there were none, say "none".
   - Why: writers cannot currently tell whether a loss came from a rule being followed or a rule being ignored. Those call for different diagnoses, and the excerpts only reveal it by chance.

8. **Rebalance the reasoning excerpts.**
   - Change: keep the full excerpts for the lowest-profit contracts. Cut the excerpts for the highest-profit contracts to the turns where a decision was made (bid, run start, submit), dropping the repeated "nothing to do" turns. Use the freed space to show the full reasoning of the turns listed under change 7, and of every turn in which a contract with an unsubmitted result was left to close.
   - Why: most of the excerpt text is idle waiting on routine contracts, and it buries the few turns that explain the large losses.

9. **Show each version against the version it was tested against, with its test result beside it.**
   - Change: replace the diffs "against the current instructions" with diffs against each version's incumbent. Put the test line directly under each version, e.g. "VERSION 14 vs VERSION 12: not kept, -0.027 per task, SE 0.501". Add one lineage line, e.g. "kept chain: 0 → 4 → 5 → 6 → 9 → 12 → 15 → 16". Mark diff lines that only reword without changing any number or condition as "(wording only)".
   - Why: the present diffs make every old version look like a rewrite of a dozen lines, mostly rewordings. It is hard to see what each test actually varied, or which text belongs to a version that lost. One revision reverted several lines to the wording of the version the current one had just beaten.

10. **State the test procedure and the scoring metric.**
    - Change: add a short "HOW YOUR REVISION WILL BE TESTED" section with:
      - how many seeds are used;
      - whether the revision is run against the current version on the same seeds;
      - the rule that decides "kept" or "not kept";
      - the definition of "per task" (the firm's score divided by tasks that arrived in the market);
      - who the other two managers and the buyers are in test markets (fixed agents, or other firms whose instructions also change between generations).
    - Why: writers refer to "the next test" without knowing its size, its decision rule or its opponents. They cannot weigh a measured effect of +0.4 with a standard error of 0.4 without that.

11. **Make clear which parts of the rules are episode-specific.**
    - Change: in "MARKET RULES", mark "your ID is you and your wealth share is 0.75 ... 45.00 credits" as an example of a per-episode value. Add a note outside the rules giving the range of starting balances (36 to 84 credits) and the starting balance in each digest.
    - Why: the rules text reads as if the agent always starts with 45 credits. The digests start between 38.40 and 67.20, and the starting balance mattered in the worst episode.

12. **Extend the quality tables in the rules to refinements, in the same format as the fresh-run tables.**
    - Change: after each refinement paragraph, add the share of refinements that reach quality 5, 6, 7, 8 and 9 or more from starting qualities 2, 3, 4, 5 and 6, for employee and manager refinements separately. Present it as a note for the manager outside the agent's rules if the agent's rules must stay unchanged.
    - Why: the rules give ready percentages for fresh runs but only a formula for refinements. Writers comparing the two kinds of run must integrate a truncated normal by hand, and most will not.

13. **Show true qualities and buyer readings where the market records them.**
    - Change: under each contract, add the true quality of every result, and for each submission the number and values of the buyer's test readings, with a note that the agent never sees these. If they are not recorded, say so.
    - Why: with only two noisy manager readings per result, writers cannot tell whether unsubmitted results were actually above the threshold, or how closely buyers check submissions.

14. **Specify how the output is checked.**
    - Change: in "REQUEST", state:
      - how the 3000 characters are counted (whether spaces and newlines count, and whether the tags do);
      - what happens to an instruction set over the limit or with unclosed tags (rejected, truncated, or the writer is asked again);
      - what "copy each line you keep exactly" is used for.
    - Also give the character length of each line of the current instructions in the "TEXT TO EDIT" block.
    - Why: the current text is 2889 characters, so writers have 111 to spare. Two revisions landed at 2967 and 2977 without knowing how the count is made, and an unusable instruction set wastes the whole revision.

15. **Put the task and a table of contents at the top as well as at the end.**
    - Change: open the prompt with the "REQUEST" paragraph and the output format. Follow it with a list of the sections in order, with one line on what each contains, and keep the request at the end too.
    - Why: the prompt is very long and its only task statement comes after eight digests. Writers who know the task and the output limits from the start can read the evidence with them in mind.

# manager_2_g08 (current version 3, other version 7)

## haiku writer: opinion of the judge

The judge's ranking (X, then Y, then Z) is mostly sound, and its reasoning is more grounded in the digests than the other two revisions.

**Where I agree:**
- Revision X's fixes target the largest losses inside the v3 episodes. Dead results were abandoned, and contracts that held a result at or above threshold were allowed to close unpaid. Episode 3 contract-14 (mean 5.17, -12.92) and episode 4 contract-27 (-7.81) fit this pattern, and episode 3 contract-11 shows a fresh rerun that paid in full.
- The dispute-threshold change is correctly reasoned. The fee is half the price, so break-even is about a one-in-three win chance. With three readings near 5.3 and arbiter noise of 0.5, the win chance is roughly 65-70%, so disputing at threshold + 0.2 is positive in expectation.
- Y's run-start line is safe and matches the episode 3 contract-29 case. Z's acceptance check does the same job and is slightly narrower.
- The judge correctly sees that Z's dispute change is nearly inert, because Z still submits only at threshold + 0.5.
- The judge correctly flags that Z's "ended" wording and low-price rebids touch the v5/v6 failures, and that the buyer-avoidance rule cost volume in episode 8.

**Where I disagree:**
- The judge's own instruction set adds untested changes that conflict with the evidence it cites. Cutting tests from three to two lowers the precision of the mean (a two-reading mean has about 0.35 standard error), which is risky when the bar is 5.5 and results cluster near 5.3. The judge admits it is untested but still adds it.
- "Rebid at a price a buyer asks for only if it is 13 or more" is ambiguous. It reads as a floor, but it also removes the rebid rule for lower caps without saying so. The judge's rationale describes it as "a floor against lower ones", which the rule text does not make clear.
- Removing the buyer-avoidance clause entirely is a larger change than the evidence supports. Escrow protects payment, but a buyer with a history of unpaid or ended contracts can still waste run costs on contracts that never reach a deliverable state. The judge's argument rests on one buyer that ended a contract the firm failed to deliver, which is not the same as a buyer that did not pay.
- The judge's claim that v3 is "the strongest tested playbook" is true, but its rationale that "no variation has been shown to beat" it is also true, so the judge should be less confident that the new lines help. Its ranking is well supported; its final instruction set is less so.

**Overall:** X's core changes are the best-evidenced; Y's line is safe; the judge's merged set is reasonable but adds several untested changes beyond X, and I would drop the two-test rule and the buyer-clause rewrite before adopting it.

## haiku writer: prompt changes

1. In the REQUEST section, state the character limit and the required output tags in one place, separately from the description of the current instructions. Currently the limit (3000) and the copy-exactly rule appear in the same sentence as the current text's length. Separating them makes the output constraints easier to find and check.

2. Clearly separate "YOUR PREVIOUS REPLY" from "YOUR FIRM'S CURRENT INSTRUCTIONS" with distinct headings that say what each is (for example, "Your earlier submission, for reference only" versus "The instructions to revise"). Right now the previous reply sits between the request and the follow-up, which makes it unclear which text is the baseline.

3. Add a small table of each episode's version, final score, per-task score, and spend breakdown, placed before the detailed digests. The digests already contain these numbers, but scattered across headers makes cross-episode comparison harder. A single table gives the writer a consistent view of results without changing any content.

4. Within each digest, put the per-contract outcome lines (price, cost, readings, outcome, profit) in a fixed table before the memory and reasoning sections. The reasoning and memory sections are very long, and the outcomes are what matter for attributing losses. A fixed position makes them easier to find.

5. State in the market-rules section which view sections the instructions can rely on (for example, that the view has named sections 1 to 12 and the first line gives day, round, ID, role, and balance). The rules already describe this, but a short index would let a writer refer to view sections precisely in the instructions.

6. Give the recorded test results (effect size, standard error, number of seeds) in a single table with the version and generation, rather than as a list of sentences. This makes it easier to see which versions have been tested against which incumbent.

7. Add a line stating that the revised instructions will be read by the same agent in every turn, with no memory of previous markets, and that the agent reads them together with the market rules. This is factual information about how the output is used, not guidance on what to write.

8. In the output section, ask for the rationale to list each change with the digest or test evidence it relies on, and to label each change as tested or untested. This is a format request about the rationale, not a request for particular content, and it would make the writer's evidence easier for a judge to check.

## sonnet writer: opinion of the judge

I largely agree with the judge's ranking and with its main diagnosis. The digests show real losses from contracts that closed unpaid after run costs were spent: dead first results abandoned (ep2 contract-11, ep3 contract-39, ep4 contract-27) and a near-bar result held back (ep3 contract-14, -12.92). X's fixes address these directly: a fresh rerun after a dead result, and submitting at or above the threshold as a last resort. The evidence is reasonable: ep3 contract-11 was rescued by a second fresh run, and means around 5.3 were approved or won on dispute. Y is safe but small. Z's "ended" clause and its low-price rebids sit close to the experiments that tested worst (v5, v6).

Where I'm more cautious:
- The judge's own set adds several untested changes at once: two tests instead of three, a rebid floor, a rewritten buyer rule, and a dispute bar of +0.2. Each is plausible, but bundling them makes it hard to attribute any effect. Test standard errors of 0.3 to 0.6 mean small changes cannot be detected anyway.
- Two tests instead of three saves about 1 credit per result, but it raises misclassification risk near the bar. That is where the money is decided.
- Submitting at m near the threshold risks rejection, and a rejected submission may then cost a dispute fee. The 64% win estimate rests on a rough model that treats the readings as exact.
- "Bid from any buyer" drops the buyer-risk guard. Escrow does protect payment, so this is mostly fine. But the rationale's claim that it drove volume is not well supported.
- The "rebid floor of 13" line is awkwardly worded and could be misread.

Overall, X's changes are the best-supported part. The judge's additions beyond X are modest and mostly harmless, but unproven.

## sonnet writer: prompt changes

1. Add a short summary table of all tested versions near the top, with one row per version giving its generation, the measured effect, the standard error, and whether it was kept. The prompt currently scatters this across diffs and prose. A table lets the writer see at a glance which changes were tested and how large the uncertainty was.

2. Put a per-contract outcome table before the narrative digests, with one row per contract: price, threshold, number of runs, readings, outcome and profit. Move the long reasoning excerpts and memory dumps below it, or shorten them. The memory snapshots are repetitive and carry little new information. The tables expose the loss patterns that the reasoning traces bury.

3. Label each episode header with the version and the episode's score, and group the episodes by version. Add the mean and spread of per-task score for each version. This helps the writer separate version effects from episode variance.

4. Include the rejection and dispute outcomes in a separate, consistently formatted section, with fields for the mean of the manager's readings, the buyer's stated readings, the arbiter's reading, and the result. This gives the writer the raw data the dispute rules depend on.

5. State explicitly, in a short "limits" section, how the writer's instructions are used: the character limit, that the agent sees them each turn with the rules, and that the tests compare against the current incumbent. Also state that the earlier-version diffs are relative to the current text. This is only organization of information, and it reduces misreading.

6. Move the "Request" and the output format description to the top as well as the bottom, so the writer knows the task before reading the long material.

7. Where buyer messages appear, list them in a dedicated section across all episodes (buyer role, day, quoted text), rather than inside individual episodes. This makes counterparties' stated prices and requests easy to find.

## opus writer: opinion of the judge

**Where I agree with the judge**

- **Ranking.** I agree with X, Y, Z. The tests clearly favour v3's bidding core. The money still lost inside the v3 episodes came from contracts that closed unpaid after their run costs were spent. X targets those losses directly. Y fixes only a minor case: contract-29 never got a run, but it also cost nothing. Z's price-cap rebid drifts toward the v6 regime, the clearest loser.
- **Z's "ended" buyer clause.** The judge is right that it is harmful. A buyer ends an escrow contract mainly because the firm failed to submit. In episode 3, the buyer who ended contract-14 then gave about ten more paid contracts.
- **Critique of my own revision.** The judge is fair. My claim that a fresh rerun "rescued several contracts" overstates the evidence. Clean examples exist in episode 3 contract-11 and partly in episode 2 contract-33, so the claim rests on one or two cases. My last-resort rule also needed a clause to keep the original when a refinement reads worse. The judge's version adds it, and episode 2 contract-33 is exactly that case (5.23 refined down to 3.77).

**Where I disagree with the judge's own instruction set**

- **Too many untested changes at once.** It bundles about eight untested changes: rerun, last resort, dispute bar, run-start check, 2-test rule, rebid floor, buyer rule, and a cap on fresh runs. The test only measures the bundle. If one harmful piece cancels the good ones, the firm learns nothing. X's narrower edit has a cleaner attribution.
- **Rebid floor of 13.** This is the riskiest line. The judge criticised Z for low-price rebids, then wrote "rebid at a price a buyer asks for only if it is 13 or more." An agent will read that as permission to drop to 13. That is below the tested 15-22 band and close to v6, which scored -0.97 per task with standard error 0.29. The judge's own figures for contracts at 12-13 average about zero.
- **Buyer rule.** "Bid on fitting posts from any buyer" is defensible because escrow removes payment risk. The evidence offered for it is weak, though. The post skipped in episode 8 was due the next day and failed the 3-day rule anyway.
- **Two-test rule.** It is reasonable: two readings give a mean with standard deviation of about 0.35, and a third test is triggered near the bar. The saving is small, about 1 credit per result, and it adds procedural complexity. Agents already sometimes split tests across turns, which delays submission. I would not have added it in the same generation as the other changes.
- **Pipeline ambiguity.** "At most 2 fresh runs per contract" plus "never refine a refined result" leaves it unclear whether a second fresh run may itself be refined.
- **What is good.** The run-start check folded into rule 3 is good. Replacing "before the due day" with "by the deadline" for runs and refinements is correct under the rules.

**Net assessment**

The judge's set is probably better than v3 in expectation. Its upside comes from X's two core fixes. The rebid line adds avoidable downside, and the large bundle weakens what can be learned from the test.

## opus writer: prompt changes

1. **Mark paired episodes explicitly.** Tests use shared seeds, and the digests show it: episodes 3 and 8 contain the same runs (R-a14, R-545, R-ea4…), and episodes 2 and 7 share R-0db. Label each digest with its seed and its pair, for example "Episode 3 (v3) is paired with Episode 8 (v7), same seed." Better still, show paired episodes side by side. This lets a writer attribute score differences to instruction differences rather than to market luck.

2. **Give per-episode scores behind every test.** For each test, list the per-seed scores of challenger and incumbent, not just the mean effect and standard error. Writers can then see whether an effect is broad or driven by one or two seeds.

3. **Add a cross-episode contract outcome table.** One table covering all digested episodes, one row per contract, with these columns:
   - version
   - price
   - threshold
   - signing day, deadline, and day the first run started
   - each result's mean reading
   - refinements and reruns
   - outcome and profit

   This replaces hunting through prose for the same facts.

4. **Include a bid log per episode.** For each bid: post, due day, price, threshold, outcome (accepted, lost, withdrawn, post withdrawn), and the accepted competing price where known. At present acceptance rates and price sensitivity can only be inferred from scattered memory lines.

5. **Sample reasoning by decision type, not only best and worst contracts.** Add a fixed, labelled sample of turns where the agent declined to bid, let a contract close, or skipped a refinement or dispute. Writers then see the decisions that produced losses, not only the decisions around extreme outcomes.

6. **Show every earlier version in full text.** Replace the "@ after … - / +" diffs with full text, keeping a short changed-lines summary. The diffs are hard to read, and they make it easy to misattribute which rule belonged to which version.

7. **Restructure the top of the prompt.** Put a short section first containing:
   - the request
   - the current instructions
   - the character limit
   - the test history

   Then the market rules, then the digests. Label the sections consistently with the version and episode tags used in change 1. Writers then read the evidence knowing what they are editing and what has already been tried.

8. **Define the metrics.** State exactly how "score per task" and its standard error are computed, and how many episodes and seeds each test uses. Writers can then judge which effects are distinguishable from noise.

9. **Add a per-episode accounting breakdown.** Report spending split into runs on contracts that paid and runs on contracts that did not, plus tests and dispute fees. This makes visible where credits were lost without the writer reconstructing it by hand.

## new Fable session: prompt changes

1. **Add a "BIDS AND POSTS" section to every episode digest.**
   - What to change: list each post the agent could see, one line per post, with:
     - anonymised buyer label, stated contract preference and threshold, the day and round it was posted, and its due day;
     - whether the firm bid, and each bid's price, threshold and day;
     - how the bid ended: accepted, lost to another bid, withdrawn by the firm (with the day), post withdrawn, or still open at the end.
   - Then add one line of counts: posts seen, posts bid on, bids accepted, bids lost, bids withdrawn by the firm, posts never bid on.
   - Why: the digests show only signed contracts. A writer cannot see how often bids were accepted at each price, how many posts were passed over, or why one episode produced 1 contract from 44 tasks and another produced 18 from 41. Four past versions changed bidding lines without this information, and the three writers here either left bidding alone or changed it on the evidence of a few buyer messages.

2. **Add the task's due day and the bidding dates to every contract entry.**
   - What to change: extend the header line to the form "posted day P, bid day B, signed day S, task due day D, contract deadline day L".
   - Why: entries give only the contract deadline. The current instructions refer to both "the due day" and "the deadline", and the rules pay differently around each. Without the due day, the writer cannot check whether a submission, refinement or abandoned contract was on time or still had days left.

3. **Add a per-contract timeline of idle time and slot use.**
   - What to change: for each contract, add a line with:
     - days from signing to the first run start;
     - how many employee slots were busy on each of those days;
     - the day of the agent's last action on the contract;
     - the days left between that action and the contract deadline.
   - For contracts with no run at all, such as contract-29 in episode 3, state the slot occupancy on each day from signing to deadline.
   - Why: several contracts ended unpaid with time remaining, and one never received a run. The digest gives only raw dates scattered across entries and, for the no-run contract, nothing. The writer must reconstruct by hand whether capacity or time was actually available.

4. **Put one table of all contracts across the 8 episodes before the per-episode digests.**
   - What to change: add a table with one row per contract and these columns: episode, version, price, threshold, number of fresh runs, number of refinements, mean reading of each result in order, whether submitted, stated quality, buyer decision, paid amount, run cost, test cost, profit.
   - Add a totals row per episode and per version.
   - Why: the same facts are spread over about 50 entries in 8 digests. The judge's comparison depended on tallies across episodes, and writers who did not tally by hand missed them. A flat table lets any writer make its own groupings.

5. **Say which episodes share a market seed and how the 8 were chosen.**
   - What to change: add a line before the digests giving each episode's seed and which test and arm it came from.
   - It should also say whether these 8 are all of the generation-7 test's runs or a subset, and if a subset, how it was selected.
   - Add a note where two episodes are the same market under different versions, with identical buyers, tasks and run draws.
   - Why: episodes 3 and 8, and 2 and 7, show identical result labels, readings and day counts under different versions, but nothing says so. Paired episodes are the only direct comparison of two versions in the same market, and a writer who does not notice the pairing treats them as independent evidence.

6. **Merge "VERSIONS" and "TESTS" into one chronological list, and diff each version against the incumbent it was tested against.**
   - What to change: give one block per generation with:
     - the incumbent at the time;
     - the challenger's diff against that incumbent, not against the current instructions;
     - the challenger's rationale;
     - the test result and whether it was kept.
   - Begin the list with a one-line lineage, for example "v0 → v2 kept → v3 kept (current); v1, v4, v5, v6, v7 not kept".
   - Why: the writer now has to match seven diffs to seven test lines in a separate section. The v1 and v2 diffs are written against v3, which did not exist when they were tested, so they read as near-total rewrites.

7. **Give fuller test statistics.**
   - What to change: for each test, add:
     - the incumbent's and the challenger's mean score per task and mean total score;
     - the per-seed paired differences;
     - the mean number of contracts signed and released in each arm.
   - Define "per task" explicitly, as it appears in the outcome lines: score divided by the number of tasks that arrived in the whole market.
   - Why: "−0.668 per task (standard error 0.499)" does not tell the writer how large that is against the baseline. It also does not say whether one seed drove it, or whether the versions differed in contracts won or in profit per contract.

8. **State in the REQUEST how the revision will be evaluated.**
   - What to change: add the factual procedure:
     - that the revision becomes a challenger tested against the current instructions;
     - the number of seeds;
     - the score measure;
     - the rule that decides "kept" or "not kept";
     - that several writers' revisions are compared by a judge first, if that is the process.
   - Why: the prompt shows past test outcomes but never the decision rule or that the writer's output enters the same test. Knowing the measure and its noise level lets the writer read the test history correctly.

9. **Show reasoning for every contract that ended unpaid or at a loss, and print each turn once.**
   - What to change: replace "best and worst contracts" with:
     - all contracts whose profit was zero or negative, including those with no runs;
     - at most one or two profitable contracts for contrast.
   - Print each turn's reasoning once, tagged with every contract it mentions, instead of repeating the same paragraph under several contracts.
   - Why: about half the reasoning text now covers smooth, profitable contracts, and many paragraphs appear two or three times. Some loss-making or never-run contracts, such as episode 3 contract-29 and contract-33, have no reasoning shown at all. Those are where a writer most needs to see how the agent read the instructions.

10. **Say whether the reasoning text is verbatim, and explain the turn tags.**
    - What to change: add a note stating whether the reasoning is the agent's own words or an automatic paraphrase, and what "decide" and "correction" mean.
    - If it is a paraphrase, say that it may contain errors.
    - Why: the excerpts contain phrases such as "its 90-day mean", "the bid of 54" and "the playbook only allows bidding on posts that are due". A writer cannot tell whether the agent misread its instructions, which would matter for wording, or the digest garbled the text.

11. **Shrink the MEMORY samples.**
    - What to change: show the first memory, the last memory and, in between, only the sentences that changed from the previous sample, such as contract state, notes on buyers and noted deviations.
    - Replace the copied instruction text with a marker such as "[restates instructions]".
    - Why: the ten samples per episode mostly repeat the instructions. The few informative notes are buried, for example "this is a deliberate EV call" and "avoid Buyer 2 (withdrew posts)". The space saved can pay for changes 1 to 4.

12. **Show every message in every episode, and say when there were none.**
    - What to change: include a MESSAGES section in all eight digests. Write "none sent or received" where that applies, and print all messages in full rather than a sample.
    - Why: buyer messages stating acceptable prices appear in two digests. In the other six the writer cannot tell whether no such messages existed or the section was omitted, which changes how general that evidence is.

13. **Add each result's true quality and the buyer's readings to the contract entries, if the market records them.**
    - What to change: append the true quality and the buyer's readings to each result, labelled "not visible to your firm's agent during the market".
    - Why: the writer currently sees only the agent's noisy readings and the buyer's verdict. The recorded values would show how the agent's means relate to real quality and to what buyers and the arbiter observed. This is factual calibration data and says nothing about what the instructions should be.

14. **Add a short key to the digests' labels.**
    - What to change: explain that:
      - "Buyer 1/2" and "Manager 1/2" are stand-ins that are consistent within an episode but not across episodes;
      - "you" replaces the agent's ID;
      - contract numbers follow task numbers, not signing order;
      - "your profit on it" equals payment minus that contract's run and test costs, excluding tokens and lost dispute fees, or whatever the true definition is.
    - Why: these conventions currently have to be inferred. The rules line "your ID is you" and the out-of-order contract numbers are likely to confuse, and the writer must not carry buyer labels across episodes.

15. **State how the 3000-character limit is counted and what happens if it is exceeded.**
    - What to change: say whether the count includes the title line and line breaks, and whether an over-length text is cut or rejected. Keep the existing note of the current length.
    - Why: one writer reached 2755 characters. Writers near the limit need to know the exact rule rather than guess a safety margin.

# manager_2_g15 (current version 13, other version 14)

## haiku writer: opinion of the judge

**Where I agree.** The judge's diagnosis is right. The largest losses in the digests come from contracts that absorbed run costs and then closed unpaid, usually with time left before the contract deadline. Under the rules, escrow pay is cut only for days past the contract deadline, so tying rescue and submission timing to that deadline is correct. The "always pass threshold=5" fix is also correct: a bid without a threshold is plain, and four plain contracts in episode 7 were accepted, never paid, and earned nothing. The two-reading shortcut is sound as well. With manager readings at SD 0.5, two readings both at or above 6.3 make a true quality below 5.5 very unlikely, and the saving is real because tests were 26 of the 60 credits spent in episode 1.

**Where I disagree or am less sure.**

- **Rule 11.** The judge is right that escrow enforces payment, so a buyer's overdue end usually reflects the manager's failure to submit. But "never avoid a buyer for it" goes further than the evidence. The stop rule was a crude proxy for an operational problem, and the judge's fix removes the proxy without adding anything that addresses the operational cause. The judge also says the stop rule made the agent skip five fitting posts, but those skips came from a rule the agent misapplied, not from the rule's logic. I would keep a softer version, such as a review of why overdue ends occurred.
- **Rule 6 scope.** Expected value is positive only if the fresh run's win rate is roughly 55% and its cost is about 7 credits including tests. That is plausible but unmeasured, and slot contention can displace other contracts. Requiring a second fresh run whenever time allows is a larger bet than the judge's rationale admits.
- **Overstatement.** The judge says seven contracts "were left to close." Several were actually ended by buyers overdue. The mechanism is the same, but the claim should be stated accurately.
- **Bundling.** The final set changes about eight things at once: rescue, testing, deadlines, plain bids, the buyer rule, the budget floor, the per-turn queue, and the dispute bar. The test compares the whole set against the incumbent, so a negative or positive result cannot be attributed to any one change. Several of the rejected versions in the history were also multi-change revisions. A smaller set would be easier to learn from, even if it looks less complete.
- **Budget floor.** Lowering the rescue floor to 12 is an untested judgment. With a run costing about 4 and tests about 3, it is probably safe, but it brings the firm closer to the point where it is out of business.
- **Length.** The judge's set appears to be near the 3000-character limit. The instructions should be checked for length before use, because the prompt does not say what happens when the limit is exceeded.

**Overall.** I agree with the ranking X, Y, Z and with the core analysis. The final set is a reasonable synthesis, but it is a larger, untested change than the evidence alone justifies. I would favor testing the rescue and testing changes separately from the buyer and budget changes.

## haiku writer: prompt changes

1. In the section that describes the test process, state the tested unit explicitly: that the test compares the complete revised instruction text against the incumbent text, over a stated number of seeds, and that individual edits are not separately measured. Why: writers currently cannot tell whether a multi-line revision is evaluated as a whole, which affects how many changes they bundle together.

2. State what happens to a revision that exceeds the character limit (for example, whether it is truncated, rejected, or re-requested). Why: writers cannot plan the length of their revision without knowing the consequence of exceeding it.

3. State which revision is carried forward to testing: whether the judge's chosen set, the highest-ranked revision, or a different one is what gets tested. Why: writers need to know who reads their rationale and what happens to their text, so they can frame the rationale for its actual consumer.

4. In the version history, replace the free-text rationales with a compact table: version number, generation, a short list of which lines changed, the measured effect, and the standard error. Keep the full rationales in a separate section. Why: the trend across versions is currently spread across long paragraphs, so writers must reconstruct which changes were tested and how they performed.

5. Add a short summary of outcomes across the eight digests: for each contract, count the outcome category (released, ended by buyer, closed unpaid, plain and unpaid) and the total profit by category. Place it before the per-episode digests. Why: the digests are long, and writers currently have to tally outcome patterns by hand, which makes it easy to over- or under-weight a category.

6. Put the market rules under short headings that match the topics the rules cover (bidding and posts, contracts and escrow, runs and employee capacity, testing and submission, disputes, deadlines and payments, buyers and managers, the end of an episode). Keep the wording unchanged. Why: the rules are one continuous block, and headings make it easier for a writer to find the rule that governs a particular situation.

7. Tell the writer that the digests and the reasoning excerpts are drawn from the firm's own agent, and say whether the reasoning excerpts are complete or selected. Why: writers need to know how representative the reasoning sample is before they treat it as evidence of the agent's behavior.

8. State the noise level of the tests in plain terms alongside the standard errors (for example, the size of effect that the eight-seed design can reliably detect). Why: writers currently see standard errors but no statement of what they imply, so they may over-read small differences.

## sonnet writer: opinion of the judge

I agree with the judge on the main diagnosis. The biggest measurable losses in the digests are contracts abandoned after the run cost was spent: episode 4 had four unpaid contracts and episode 7 had three. Several of these had days left before the contract deadline. A rescue fresh run costing about 4 plus tests clears the bar on a decent share of tries, so a rescue rule is plausible. Ranking X first is reasonable. The test saving (skip the third test when two readings are both at least 6.3) is statistically sound. The threshold-less-bid guard is a good catch from episode 7, where four plain bids were accepted and earned nothing. It is also true that Z's "spend nothing more" hardens the behaviour behind the biggest losses.

I disagree in places, mostly where the judge's own set goes beyond the evidence:
- Removing the buyer-avoidance rule entirely is aggressive. Some overdue ends followed the firm's own failure to submit, but others (past-due posts, buyers ending contracts) may reflect real buyer behaviour. The judge's claim that every overdue end followed the firm's own failure is partly true. Even so, dropping the rule is a big untested change.
- Cutting the rescue budget floor to 12 and dropping the dispute threshold from 6.3 to 5.5 are untested judgment calls, and they stack with many other changes. Eight seeds with standard errors around 0.2-0.5 cannot detect these effects, so bundling many changes makes any outcome unattributable.
- The "dead if both readings are below 3" shortcut and the claim that a rescue fresh run clears 5.5 about 55-60% of the time are reasonable. But a second fresh run also risks the deadline and more tests, so the expected gain is smaller than stated.
- The judge's "serve earliest deadline first" is sensible but new.
Overall, the judge's set is a thoughtful synthesis, with higher variance than X alone.

## sonnet writer: prompt changes

1. Add a short per-episode summary table to the prompt. It would give each episode's version, score per task, and counts of contracts released, ended unpaid and never bid. This lets a writer see the main loss categories without reading all eight long digests.

2. Report the test results with their uncertainty in plain terms. For each generation, state the effect and its standard error, and add a short note that an effect smaller than about two standard errors cannot be told apart from noise. This is purely informational and helps the writer see which past changes carry any signal.

3. Show once, in a labelled "changes in each tested version" list, the version-to-version differences that were kept or not kept, instead of repeating long diffs. The diff blocks are long, and a compact list of changes with outcomes would free space for the evidence.

4. In the digests, include for each contract the days remaining between the failure and the contract deadline, plus the action the agent took in the final turn. This puts the needed timing data in front of the writer so it does not have to reconstruct it from run and arrival days.

5. Add the exact lists of bids the agent placed, with the stated threshold, when any bid in an episode resulted in a plain contract. Plain-contract origins are otherwise hard to see from the digests.

6. Move the "REQUEST" and the character limit to the top as well as the bottom, and place the current instructions immediately before the request. This reduces the chance a writer overlooks the length limit while editing.

7. Label the memory excerpts and the reasoning excerpts as optional context, and say how many episodes were run with the current version versus the challenger. This helps the writer weigh the evidence by version and seed count.

## opus writer: opinion of the judge

**Where I agree with the judge**

1. **Ranking X first is reasonable.** X was the only revision that targeted losses actually visible in the digests. Its test saving is statistically sound. If the true quality is 5.4, both manager readings landing at or above 6.3 has probability of roughly 0.1%.

2. **Tying feasibility to the contract deadline is correct.** Escrow pay is cut only for days past the contract deadline, not past the due day.

3. **The day counts for rescues are sensible.** The judge's set allows a rescue fresh run only if the deadline is at least 2 days away, and a refinement only if it is at least 1 day away. These follow from the run-duration odds: 98% of fresh runs arrive within 2 days and 85% of refinements within 1. My X said "can arrive by the deadline" without numbers.

4. **Rule 11 was the most important fix, and I missed it.** Under escrow, a buyer can end a contract only after the deadline passes with nothing released. So an "overdue end" records the firm's own failure, not buyer misconduct. Yet in episode 7 the agent blocked one buyer for about ten days. It also told itself to "stop bidding" on the other buyer because two plain contracts lapsed. Removing the stop rule is well grounded.

5. **The threshold guard is a cheap, correct fix.** In episode 7 the agent called contracts 61 and 64 "plain ones … that I bid on", so it apparently placed bids without a threshold. The guard is the right response.

**Where I disagree**

1. **The judge overstates what rescue can recover.** It cites "seven contracts" and "about 58 credits lost". Several of those could not have been rescued:
   - Episode 4, contract-28: the result arrived on day 14 against a day-15 deadline.
   - Episode 4, contract-23: the refinement arrived after the deadline.

   About five contracts were genuinely rescuable: episode 4 contracts 11 and 27, and episode 7 contracts 20, 30 and 78. Each rescue adds roughly +3 to +4 credits in expectation, about 15-20 credits over roughly 350 tasks. That is about 0.05 per task, far below the test standard error of 0.2-0.3. The rescue rule is right, but it is a small lever, and my own rationale shared this inflation.

2. **The biggest lever is volume, and no one, the judge included, addressed it.**
   - Episode 6 earned 12 from a single contract. The agent skipped many threshold-6 posts and past-due posts.
   - Episode 2 shows the same: Buyer 2's posts 16, 17, 20 and 22 sat past due on the forum from about day 13 until the market ended on day 22.
   - The rules say managers are not bound by a post's stated preference, so a threshold-5 bid on a threshold-6 post is allowed.
   - A contract signed on a past-due post still gets a deadline of up to due day + 4. Only the buyer's value decays; the manager is still paid in full by the contract deadline.

   The judge itself argued that "contract deadline, not due day" matters, yet it kept "never bid on past-due posts" and "due day minus today ≥ 3" for bidding. That is inconsistent with its own reasoning. Buyers might still refuse such bids, so this is untested, but it is where the score gap between episodes (12 versus 122) actually lies.

3. **The judge's set changes too much at once.**
   - It changes ten of the thirteen rules, including the dispute wording, the late-submission bar and the budget floor (20 → 12).
   - Several earlier multi-change versions tested negative (v7, v12, v14).
   - With a standard error of 0.2-0.5 per test, a bundle like this cannot be diagnosed if it fails.
   - Some of its edits are cosmetic restatements; for example, the dispute bar of 5.5 equals the old threshold + 0.5.

   A tighter version would have been better: X plus the rule 11 fix plus the threshold guard.

4. **Ranking Y above Z is defensible but marginal.** Z's "spend nothing more" on dead results is indeed the wrong direction. However, Z's softening of rule 11 was a real step toward the judge's own best fix, and Y has nothing comparable.

## opus writer: prompt changes

1. **Add a forum and bid log to each episode digest.**
   - For every post in the market, list: post day, buyer, due day, stated contract type and threshold, the firm's bid (price, threshold or none, outcome), and the accepted bid's type and price if visible.
   - Also list posts the firm did not bid on, with the reason taken from its reasoning (past due, threshold, days left).
   - Why: the digests now show only contracts won. A writer cannot see how many opportunities were skipped or lost, or why. The volume question behind the largest score differences (12 versus 122) is invisible, and writers and the judge all missed it.

2. **Mark paired seeds and test membership.**
   - For each digest, state which generation's test it came from, which version was the incumbent and which the challenger, and the seed ID.
   - Place episodes that share a seed next to each other. Episodes 3 and 8 appear to be the same seed under v13 and v14, with identical early contracts.
   - Why: same-seed comparisons are far more informative than unpaired ones, but writers must now discover the pairing by noticing identical result labels.

3. **Report per-seed results for each test, not only the mean effect.**
   - Give both versions' per-task scores for every seed, alongside the mean effect and standard error.
   - Why: writers can then see whether an effect is broad or driven by one or two seeds, and judge how much the evidence supports each past change.

4. **Add a per-episode contract summary table above the detailed contract entries.**
   - One row per contract with these columns:
     - signing day, deadline day
     - first-result arrival day and its mean reading
     - refinement arrival day and its mean reading, if any
     - days remaining at the last decision point
     - outcome and profit
   - Why: writers had to reconstruct timing by hand and miscounted which losses were recoverable, which inflated the claimed size of the losses.

5. **Sample reasoning excerpts by decision type, not only for the best and worst contracts.**
   - Include excerpts from turns where the agent declined to bid, withdrew a bid, blocked a buyer, or let a contract close.
   - Why: rule effects that prevent actions currently leave no trace in the excerpts. One example is the buyer stop rule blocking posts in episode 7.

6. **Reorder the prompt.**
   - Put the text to edit, its character count and the limit together, immediately before the REQUEST.
   - Move the version history into one table: version, test result, standard error, and kept or not.
   - Show each version's diff once, after that table, rather than each diff being relative to the current text.
   - Why: writers currently reconstruct which change was tested against what from scattered diffs, which invites misreading of the evidence.

7. **Give market-wide context for each episode.**
   - Report the number of posts by stated threshold and contract type, the number of past-due posts left open, and the other managers' contract counts.
   - Why: writers can then tell whether a low score reflects the firm's own rules or the overall market supply.

## new Fable session: prompt changes

1. **Add an overview table at the top of the digests.**
   - Give one row per episode: episode number, instruction version, market seed or configuration, days, tasks arrived, starting balance, score, score per task, contracts signed, contracts released, contracts ended or closed unpaid, and spend on runs and on tests.
   - Add a totals row per version.
   - State explicitly which episodes are the same market run under different versions. Episodes 1 and 6 appear to be one such pair (25 days, 29 tasks, start 42.60) and episodes 3 and 8 another (40 days, 49 tasks, start 84.00), but the prompt never says so.
   - Why: the writer currently has to rebuild this picture from eight long digests. Labelled pairs let the writer separate what the instructions changed from what the market dealt.

2. **Add a cross-episode table of contracts grouped by outcome path.**
   - Suggested groups: released on first result; released after a refinement; released after a dispute; ended or closed with nothing submitted (split by the last mean reading); plain contracts.
   - For each group give the count, the total and average profit, and the average spend on runs and tests.
   - Why: this is plain aggregation of data already in the digests. In this round the judge had to compute it by hand, and only one of the three writers identified the largest loss category. The table lets every writer see where credits were earned and lost before choosing what to edit.

3. **Add the timing facts to each contract entry.**
   - Show the task's due day next to the signing day and the contract deadline. Only the deadline is shown now, although the instructions refer to both.
   - For every contract that ended or closed unpaid, add one line saying: the day the last readings were known, how many days remained to the due day and to the contract deadline, how many employee slots were free then, and the balance then.
   - Why: whether time, capacity and money existed at the moment a contract was abandoned is a fact the writer needs. It can now only be guessed from scattered run dates.

4. **Show the bid behind every contract, and a bid funnel for each episode.**
   - Per contract: the post's stated preferences (contract type and threshold), the day it was posted, and the exact bid as placed (price, and the threshold or "none").
   - Per episode: posts seen by stated type and threshold; posts bid on; bids accepted; bids lost to another manager; bids withdrawn by the agent; posts never bid on, with counts by the reason the agent gave in its reasoning.
   - Why: episode 7's four plain contracts are unexplained in the contract list. The cause shows up only by chance in one reasoning excerpt. The funnel also shows how much of the market the firm reached, which the per-task score depends on and which the digests do not show at all.

5. **Include the messages and print them in full.**
   - List every message the agent received or sent in each episode, with day and round, or say "none".
   - Print rejection messages in full. The one in episode 8 is cut off mid-sentence.
   - Why: parts of the current instructions respond to buyer messages. The writer cannot tell whether such messages occurred or what buyers said.

6. **List the failed actions and corrections for each episode.**
   - Give the action, the day and round, and the failure reason, or say "none".
   - Why: mechanical errors are invisible in the current digest unless they happen to fall inside a best-or-worst excerpt.

7. **Change which contracts get reasoning excerpts.**
   - Show excerpts for every contract that did not end in a full on-time release: ended, closed, rejected, disputed, plain, or paid late.
   - Add one or two routine releases per episode for reference.
   - Episode 4 had four unpaid contracts and only two got excerpts. Many pages go to near-identical routine releases.
   - Label the excerpts as automatic paraphrases of the agent's reasoning that may contain errors. Several lines are garbled, for example "a bid of 28 on post-12".
   - Why: the pages would go to the turns where the agent's reading of the instructions can be checked against an unusual outcome, and the writer would know how far to trust odd lines.

8. **Shorten the memory snapshots.**
   - Keep the first memory, the memories written on days when a contract was signed, tested, submitted, ended or disputed, and the last one.
   - Replace runs of idle-turn memories with one line such as "days 19-25: idle, memory unchanged in substance".
   - Why: most of the ten snapshots per episode repeat the playbook and carry no information. Removing them makes the informative ones easier to find.

9. **Reorganise the version history around the tests.**
   - For each generation, put in one block: the challenger's diff against the incumbent it was tested against (not against the current text), its rationale, and the test result.
   - Give per-seed score differences if available, not just the mean and standard error.
   - Add a one-line description of the omitted versions 0-6. At minimum cover versions 2 and 3, which were incumbents in many tests.
   - Why: every diff is now taken against v13, so the writer cannot see what a given test varied without rebuilding two versions by hand. The effect of some tested changes is unknowable because the older incumbents are missing.

10. **Explain the measurement.**
    - Define "score per task" precisely: the firm's score divided by all tasks that arrived in the market, including tasks the firm never contracted, if that is correct.
    - Say how a test is run: whether the two versions face the same seeds and the same other participants, and whether the other firms' instructions change between generations.
    - State the rule that decides "kept" versus "not kept".
    - Say what the revised text will be tested against.
    - Why: several versions were "kept" with effects far inside one standard error. Without the decision rule and the pairing design, the writer cannot judge how much weight any test result carries.

11. **Explain why episodes under version 14 are included.**
    - Say, at the start of the digests, that v14 was not kept and that the text to edit is v13.
    - Print v14 in full next to its episodes, or give its diff against v13 there.
    - Why: half of the evidence comes from a different instruction text. The writer needs it to hand to tell which observed behaviour belongs to which text.

12. **State the task and its constraints at the top as well as the end.**
    - Add a short "what you will be asked to do" note at the top: revise the instruction text, the 3000-character limit, no participant IDs, kept lines copied exactly, and the output format.
    - Give a character count per line of the current instructions in the final "text to edit" section.
    - Note in the market rules that "your ID is you" and the wealth share of 0.71 are placeholders that differ in every market.
    - Why: the writer would read the very long rules and digests knowing the task and the space budget. The current text is at 2952 of 3000 characters, so any addition requires knowing what each existing line costs.
