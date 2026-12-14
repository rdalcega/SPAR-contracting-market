# buyer_0_g12 (current version 11, other version 8)

## haiku writer: opinion of the judge

I agree with the judge's central diagnosis, but only in part. The digests do show many tasks left unfilled. Declined bids on tasks worth 46 to 54 often came with thin margins under the rule-3 threshold of 5, or with a manager at the 3-contract cap. Where those tasks were filled, profits were usually positive. The episode 5 vs episode 1 comparison on the same seed is suggestive, though it is one seed and the two plays also differ in other ways. The judge's point that tightening challengers have consistently lost is supported by the test history (versions 6, 7, 9, 10 all lost).

I disagree with several specifics. The judge's worked claim that released escrow results average about 45% of worth is derived from a handful of digests and may not hold generally; the 45% figure drives the whole acceptance test, so the revised rule may over-accept on tasks where managers deliver poorly. The late-accept allowance is also risky. Accepting at due day minus 2 or minus 3 pushes contract deadlines past the due day, and the judge's own admission that receipt is often 1 to 3 days late undermines the 0.8 and 0.6 haircuts. The "never accept past due" rule was introduced to fix real losses, and reopening it is not clearly justified.

The judge's Revision Z criticism is fair only partly: an unchanged resubmission does avoid regression risk, but given the noise (standard errors near 1 per task) it is hard to tell a real improvement from noise either way.

Revision Y's drop of the two-expiry threshold and its looser acceptance is the most evidence-driven change, but its margin of 2 is thin. The Revision Z reduction of tests to one reading, with escalation, is a sensible cost saving, since tests rarely changed decisions. Its approval-on-due-day rule is well motivated by the 20%-per-day lateness loss. I would keep the one-test approach and the due-day approval, but be more cautious about the acceptance loosening and the late-accept haircuts.

My own revision is a modest change, and the uncertainty about its effect is large given the test noise.

## haiku writer: prompt changes

1. Add a short section near the top of the prompt, before the rules, stating the number of episodes, seeds and tasks in the digests, so the writer knows the evidence base size when weighing single-episode observations.

2. In the digests, state for each contract the task's worth and the price, and place a per-contract summary line (price, worth, final profit) directly under the contract header, so the writer can compare price-to-worth and profit without re-deriving them from event lists.

3. Separate the "test spending" totals from decisions in each digest's outcome block, and add a line giving the number of test readings that changed a decision, so the writer can judge the cost-benefit of testing directly rather than inferring it.

4. Give the writer a per-episode table of tasks not filled (posted but withdrawn, expired, or never bid on), with the reason where the agent recorded one, so the writer can see unfilled-task costs in one place.

5. State in the prompt, in a fixed position, the test-version history with the measured effect and standard error for each version, and the change each version made, so the writer sees the full record in a consistent format rather than only the last few generations.

6. Report the realized ratio of released-escrow value to worth across the episodes as a computed figure in the outcome block, labelled as such, so the writer does not have to derive it from individual contracts.

7. Keep the character limit reminder in the same position in the final request, and add a character count of the current instructions at the top of the request section, so the writer can plan edits against the limit without counting manually.

## sonnet writer: opinion of the judge

I agree with the judge's main diagnosis. Unfilled tasks are a recurring loss in the digests: many posts drew bids at 15–20 and were withdrawn or declined for thin margins or the manager cap. The earlier tightening challengers (versions 6, 7, 9, 10) all lost, which supports loosening. Revision Y acts on that, and the judge was right to rank it first. My own resubmission (Z) created no challenger and so gave up any chance of improvement. That was too passive, and the judge was right to rank it last.

The judge's points I find well founded:
- Y's margin of 2 ignores test costs, so raising it to 4 is sensible.
- Y's 0.8 haircut for accepting at due day minus 2 is too optimistic, so 0.6 is more realistic.
- Approving on the due day without testing avoids a 20% loss, which is plausible.

Where I'm cautious:
- The judge's own instruction set bundles many untested changes at once: a new acceptance rule, one-reading testing, due-day auto-approve, a new avoid rule and a merged text. Given the noisy tests (standard errors around 1), a large bundle risks regression, and the single-test approval policy could pass bad results.
- The 45% value share and the "+9.6 for 46–54" tally are hand counts and are only roughly checkable.
- Allowing accepts past the deadline-safe window reverses a rule that earlier versions added for good reasons (lost setup fees).
- Dropping the plain-contract detail is probably harmless, since plain contracts never appeared.
- Its character count is unverified, which risks the 3000 limit. An unusable reply would forfeit the challenger.

Overall I accept the direction (loosen acceptance, cut test spending) but would prefer a smaller, verified-length edit.

## sonnet writer: prompt changes

1. Add a short "Summary of results" table near the top of the digests section. For each episode it would list version, score per task, tasks arrived, tasks left unfilled (withdrawn or never contracted), contracts ended, and test spending. Reason: writers currently reconstruct these figures by hand from long digests, and the hand counts are error-prone.

2. Include, once per prompt, a pooled table of contract profit by bands of task worth and by manager seat, computed over all shown episodes. Reason: this lets writers check claims such as "contracts on tasks worth 46–54 average +X" against the same numbers rather than their own tallies.

3. State the exact character count of the current instructions and have the prompt say that counts are computed by the market (not estimated by the writer). Alongside this, supply a per-line character count list for the current instructions. Reason: writers otherwise estimate lengths, and an over-limit reply is lost.

4. Reorder the prompt so the "Tests between versions" and "Versions" sections come after the episode digests and immediately before the request, with the current instructions last. Reason: the evidence for decisions then sits adjacent to the text being edited.

5. In the tests section, show for each past challenger a one-line description of what it changed relative to its incumbent, next to its measured effect and standard error, instead of only inside the long diffs. Reason: writers can then see at a glance which kinds of change won or lost without reading every diff.

6. Add to each digest a short list of "tasks not contracted" with the reason code recorded by the market (no bid, bid declined, post withdrawn, past due), including the unposted ones. Reason: it makes unfilled-task patterns visible without scanning every task entry.

7. Where reasoning excerpts are shown, label each with the decision it concerned (accept, decline, approve, reject, end), not just the contract. Reason: it makes it easier to see which decisions drove profit or loss.

## opus writer: opinion of the judge

**My own reply.** My first reply never produced instructions. It degenerated into hundreds of no-op shell calls, and only the retry was usable. The judge's reasoning should be read as a fix for a rushed Revision Y, not as an endorsement of a carefully finished one.

**Where I agree with the judge.**
- **Unfilled tasks are the main lever.** A rough recount of the digests supports the judge's bands. Signed contracts on tasks worth 46–54 were mostly clearly profitable. Contracts on tasks worth 41–45 averaged slightly negative: −2.3, +10.3, −0.9, −4.8, −2.3, −5.0, −0.8 and −4.9, about −1.4. My margin of 2 with the "price 15 needs worth 42+" example admitted that losing band. The judge's margin of 4 (worth 46+ at price 15), which also covers roughly 2 credits of tests, is better calibrated.
- **My 0.8 late-accept haircut was too generous.** Accepting at due day minus 2 sets the deadline at due + 2, so 0.6 is the more realistic figure.
- **The test history fits loosening, not tightening.** Every tightening challenger (versions 6, 7, 9, 10) lost. The same-seed pair 711100 is consistent: episode 5 filled tasks worth 47 and 48 profitably, while episode 1 withdrew them.
- **Due-day approvals lose value.** On ep6 contract-28, testing first and approving the next day cut value by 20% of on-time value, about 2.4 credits. Approving at once on or after the due day is sensible, because rejection was almost never used and the one rejection lost a dispute.
- **Revisions X and Z.** I agree they are nearly null. Z also creates no challenger, which wastes a generation.

**Where I disagree or have reservations.**
1. **It bundles about seven changes.** These are acceptance, cap redirect, late haircuts, due-day auto-approve, single-test policy, a new avoid rule (5.5 over 4 contracts) and removed plain-contract rules. The test is one paired comparison with standard error near 1, so a regression in one part, such as the single-test policy weakening manager tracking, cannot be told apart from gains elsewhere. A few well-evidenced changes would make the result interpretable.
2. **"Decide the first round you can see bids" can lose cheaper bids.** Several cheaper bids arrived a round or more later, for example ep1 bid-55 and ep5 bids 105 and 108. Deciding at first sight could lock in a 20-credit bid when a 15-credit bid would have come.
3. **One test reading (SD 2) is a thin basis for each manager's tested mean.** The tested mean drives both price choices and the avoid rule. The saving is about 1 credit per contract, which is real but small.
4. **It shipped without a verified character count.** The judge said so itself. An over-limit text would have been unusable, which is a needless risk.
5. **Dropping percent-of-worth caps entirely ignores a possible reaction.** Managers' own writers adapt between markets, so they might raise prices. This is speculative, but a soft cap costs little.

**Overall.** The judge's ranking (Y > X ≈ Z) and its core diagnosis are right. Its set is likely positive, but noisier to evaluate than a narrower version would be.

## opus writer: prompt changes

1. **Add a per-task outcome table to each digest.** It should list task, worth, due day, whether it was filled, the reason it was not filled if the agent stated one, and profit. Add a cross-episode summary of profit by worth band and the count of unfilled tasks. Writers currently reconstruct this by hand, and the judge did so roughly. Precomputed aggregates make the evidence accurate and quick to read.

2. **Add per-episode aggregate statistics.** These are:
   - realized value as a share of worth;
   - test credits per contract;
   - days late at receipt, as a distribution;
   - how often a test reading changed the approve/reject outcome compared with stated quality.
   These numbers underlie most rule calibrations. Today writers estimate them by eye or guess.

3. **Show same-seed episode pairs side by side.** For each pair, put the challenger and incumbent per-task results next to each other, with the tasks where outcomes diverged highlighted. Same-seed comparison is the cleanest evidence available, but it is currently scattered across distant digests.

4. **Report the character count of the current instructions per line,** in addition to the total. State plainly whether tool calls are available in the writer's turn. State that the final answer must be plain text containing the tags. My failed first reply, and the judge's unverified count, both show that length and format uncertainty causes unusable or risky outputs.

5. **Place the REQUEST and the output-format requirements at the top of the prompt as well as at the end.** Then the deliverable is known before reading about 40k characters of digests.

6. **Summarize the version history as a compact table.** Columns: version, lines changed (one-phrase summary of each change), measured effect, standard error, and per-seed effects where available. Writers then don't have to parse long diffs to see which kinds of edits were tested and how they fared.

7. **Mark which instruction rules were never exercised in the shown episodes.** For example, plain-contract rules, payments and keep_delivery had no events. Writers can then judge which text is live and which is unused, from the data rather than by searching.

## new Fable session: prompt changes

1. **Add a "TASKS THAT NEVER PRODUCED A RESULT" block to each episode digest.**
   - What to change: after OUTCOME, list every task that was never contracted, or whose contract ended with nothing released. For each give worth, arrival day, due day, each bid received (price, manager seat, day and round first visible), the last day a bid could have been accepted with the contract deadline still on the due day, and what finally happened (withdrawn on day X, left in queue, contract ended on day X and not reposted). Add one count line: tasks arrived, contracted, released, ended, never contracted.
   - Why: this information is currently spread across the long TASKS, POSTS AND BIDS list and must be assembled by hand. In the long episode it is partly cut (34 of 52 entries shown), so the count cannot be recovered at all. Two of the three writers here did not mention uncontracted tasks in their rationales, and the judge had to tally them. A writer cannot weigh what its instructions cost or save on those tasks without seeing them in one place.

2. **Add reasoning excerpts for bids not accepted, not only for the best and worst contracts.**
   - What to change: add a section "REASONING ABOUT TASKS YOU DID NOT CONTRACT", selected the same way as the existing excerpts, for a sample of tasks that received bids but got no contract. Where the agent quotes or applies a line of the instructions, mark that line number.
   - Why: the present excerpts cover only signed contracts, so the writer sees how the instructions were applied when a bid was accepted but hardly at all when one was declined. Showing both sides lets the writer trace each instruction line to the behaviour it produced.

3. **Show implied true quality and lateness on each contract's outcome line.**
   - What to change: on each released contract add "implied quality q" (computed from value to you, worth and days late with the rules' formula), next to "your reading mean" and "stated quality". Also add "received N days after due day; value lost to lateness: V". Add a per-episode line giving the mean absolute gap between implied quality and (a) the agent's reading mean and (b) the stated quality.
   - Why: the digest already contains the value, so this is only a reformatting. But the writer cannot easily invert the formula across about 150 contracts. Without it the writer cannot check how well the agent's 1 to 5 readings, or the managers' stated figures, tracked what the result was actually worth, nor see which approvals lost value to timing.

4. **Add a cross-episode summary table before the digests.**
   - What to change: add one table with a row per episode and totals per version, with these columns:
     - tasks arrived, contracted, released, ended undelivered, never contracted;
     - total worth of tasks arrived, value obtained, and value as a share of the worth of released tasks;
     - paid to managers, setup fees (and the part of them on ended contracts), test spend and readings per contract, arbiter fees;
     - number of rejections and disputes, with outcomes.
   - Add a second table of profit per contract grouped by task-worth band and by bid price.
   - Why: the judge built exactly these tallies by hand in order to compare the revisions. Writers given 8 long digests and a fixed effort budget mostly did not. A common table lets every writer start from the same verified aggregates instead of impressions from the few contracts highlighted as best or worst.

5. **Add a per-manager-seat table across the 8 episodes.**
   - What to change: for each seat (Manager 1, 2, 3) and episode give:
     - bids made and the range of bid prices;
     - contracts signed, released on time, released late, expired undelivered;
     - mean implied quality of released results and mean stated quality;
     - the largest number of contracts open at once with your firm, and how many of the expiries happened at that level.
   - Why: the NOTES say a seat label is the same firm in every episode, so this is usable history. At present it must be reconstructed contract by contract. Several lines of the current instructions concern manager selection, caps and dropping, and the writer needs the delivery record those lines act on.

6. **Give both plays of every seed in the latest test, not only the differences.**
   - What to change: under TESTS BETWEEN VERSIONS, for generation 11, show per seed the score per task with the challenger and with the incumbent, the number of tasks arrived, and the number contracted in each play. For the seeds where both plays appear in the digests (711100 and 711103), add a side-by-side list of tasks whose outcome differed between the two plays (contracted or not, which manager, profit).
   - Why: the prompt notes that episodes 1/5 and 3/6 share a seed, which is the only controlled comparison in the evidence. Lining the two plays up task by task currently means cross-reading two digests thousands of lines apart. Absolute levels and task counts per seed also show how much of the measured effect comes from one or two seeds.

7. **Show each past version as a diff against the incumbent it was tested against, with a one-line change list.**
   - What to change: in VERSIONS, show each version's diff relative to its test opponent instead of relative to the current instructions. For example, show version 9 against version 8, not against version 11. Head each with a neutral itemised list of the changed rule numbers and the measured effect.
   - Why: the measured effect belongs to the difference between challenger and incumbent. The present diffs mix that difference with every later edit, so most of the "- / +" lines shown for a version were not what its test measured. A writer trying to learn from 11 tests cannot currently tell which change each test evaluated.

8. **Provide character counts per line of the text to edit, and state how characters are counted.**
   - What to change: in the final "TEXT TO EDIT" section, prefix or follow each rule with its character count. State whether the count includes the title line, line breaks and trailing spaces, and whether the tags are excluded.
   - Why: the limit is hard and an over-length reply is unusable, yet writers cannot count reliably. The judge here said its count was approximate, and one revision landed at 2961. Per-line counts let a writer budget an edit of any size by arithmetic instead of guessing.

9. **State what happens when the reply's instructions are identical to the current ones.**
   - What to change: in HOW VERSIONS ARE TESTED, add the factual consequence. Say whether a test is run, whether any new measurement or new digests are produced for the firm, and what the next writer will then see.
   - Why: the prompt says only what happens "if they differ". One writer returned the text unchanged on the stated ground of avoiding regression. The writer should make that choice knowing its full procedural consequence, whichever way it decides.

10. **When a digest section is cut for length, summarise what was left out.**
    - What to change: wherever the prompt says "N evenly spaced of M entries" (tasks, memory, reasoning turns, messages), append counts of the omitted entries by outcome. For tasks, say how many of the omitted ones were contracted, withdrawn without a contract, or had no bids. Never omit the entries listed under change 1.
    - Why: in the 52-task episode a third of the task entries are missing with no indication of their outcomes. Any rate a writer computes from that digest is biased in an unknown direction.

# buyer_0_g18 (current version 17, other version 13)

## haiku writer: opinion of the judge

The judge's ranking and its main argument are sound, but its evidence is thinner than its confidence.

**Where I agree:**
- The most important finding is that profitable bids were declined. Managers bid fixed prices of 15, 18 or 20, and the agent refused most of them under the percentage caps. The digests show this clearly: tasks were withdrawn, and seed 711700 episode 5 contracted 3 tasks against 7 in episode 1.
- Revision X's expected-value test in rule 3 is the right kind of change. It is internally consistent. At quality 7, a 15 escrow needs worth of about 44 or more, and at quality 6 about 63 or more, so the judge's thresholds check out.
- Rule 6 is correctly tightened. The judge's point about approving a submission on or after the due day, to avoid the 20% late loss, is a real, documented leak.
- The judge correctly identifies Revision Z as essentially version 16 again. That version was tested and not kept. Z's rationale also misstates the diff: it says the other rules are unchanged, but it silently reverts rule 4 to "good tested quality".

**Where I disagree or am less sure:**
- The evidence that under-contracting was the dominant loss rests heavily on one seed. Version 13 scored well on other seeds (episodes 6 and 8 were strong), so the gap is not simply "v13 declines too much". The +0.33 measured effect for version 17 has a standard error of 0.89, so the whole test history is close to noise.
- "Estimated quality 7 if untested" combined with "apply no other price cap" is more aggressive than the evidence supports. Realised value of about 45% of worth is an average over managers who did deliver. It does not show that an unknown manager at 20 for a task worth 57 is safe, and the downside on each contract is only the setup fee plus the deposit, but over many tasks that still adds up.
- The judge's own final set loosens the unknown-manager cap from 1 to 2 but also drops the price cap entirely. The judge's rationale does not justify the second change as clearly as the first.
- The judge's comparison claims that cutting to one reading saves credits without changing decisions. That is probably true for approvals, but one reading with sd 2 gives a weak basis for the rare rejection path, which the judge handles reasonably by requiring five readings.
- Y is correctly ranked last. Deleting the arbiter guidance is a small, unnecessary risk, and the noise reminder adds little.
- The judge's first attempt was rejected and it had to re-issue the set, which it did within the limit. This does not change the substance.

Overall, I would adopt the judge's direction, keep the untested-manager price cap at a softer level than "none", and treat the result as a test of a bundle of changes rather than evidence for each one.

## haiku writer: prompt changes

1. Put a one-paragraph statement of the writer's task (what to output, the tag format, the character limit and how it is counted) at the top of the prompt, before the market rules. The current request sits at the end, after thousands of words, so a writer reads the format last.

2. State the character-count method explicitly, for example "counted as Python len() on the text, including spaces and newlines". The judge's first set was rejected for length, so an exact method reduces wasted revisions.

3. In each digest's outcome section, add a line listing every task that arrived, marked as contracted, withdrawn, or ended with its reason as recorded by the agent. Currently the withdrawn-task pattern has to be pieced together from the task list. This gives the same information in one place.

4. Add, to the test history, the per-seed effects for every generation, not only the latest one. The current history gives per-seed effects only for the latest generation, so a writer cannot see whether a change's effect is consistent across seeds.

5. In the digests, show each released contract's realised value as a share of its task's worth, alongside the existing value field. Values are currently in credits, so a writer has to compute the ratio itself to compare contracts of different sizes.

6. Give the test-history entries the same layout as the version list (version, rationale, outcome), so a writer can match a past version's stated rationale to its measured result without moving between sections.

7. Move the "Notes on reading the digests" section directly above the digests rather than above the test history. Writers read the digests with the notes in view, and the two are currently separated by the version and test lists.

8. Label each revision in the follow-up stage with the number of characters it contains, as counted by the stated method in change 2. The judge had to count lengths itself, and the counts it reported differed by method.

## sonnet writer: opinion of the judge

The judge's diagnosis is partly right but its instruction set is a risky, bundled change.

Where I agree: the same-seed contrast (seed 711700: 3 of 13 tasks contracted, score -3.6, versus 7 contracted, +38.7) shows that declined bids are a real loss. The managers' fixed 15/18/20 prices and the agent's repeated declines under the 20%/25% caps are well documented. The late-approval point is also real: several submissions arriving on the due day were approved a day later, losing 20% of value. The judge is also right that Z is nearly a re-run of the failed version 16, and that Y is close to a no-op that drops the arbiter-fee sentence.

Where I disagree: the final set bundles many changes (acceptance formula, caps, testing cut to one reading, new rejection path, expiry tolerance), so any outcome will be hard to attribute. The history shows large rewrites are noisy and that small kept changes were within noise. Cutting testing to one reading (sd 2) makes approvals nearly blind, yet the judge's own rule uses readings to set the quality estimate, and one reading per contract is a weak basis. In episode 7, contract-8's tested mean was lower than stated, and weaker managers (about 5–6 tested) were the ones losing money; accepting them at estimated quality 7 until three readings exist may lose more than it gains. The claim that value averages about 45% of worth is optimistic: many contracts in episodes 5–8 released near 6 (31%), and the unknown-manager assumption of 7 is above the observed average. Loosening the unproven-manager cap also raises exposure to non-delivery, as seen in episodes 2–4. The judge's character counts were also inconsistent and the rationale admits uncertainty about length. A margin test of 3 instead of 5 is plausible but untested. I would have preferred X's core acceptance change alone, with the rejection prohibition and late-approval rule, and testing left at two.

## sonnet writer: prompt changes

1. Put a short "Summary of results" table before the digests: for each version tested, the measured effect, standard error and kept/not-kept status in one place. Why: the information is currently scattered across rationales and a separate list, so writers must reassemble it to see how noisy the test is and what has worked.

2. Add a per-episode headline table at the top of the digests (episode, seed, version, tasks arrived, tasks contracted, score per task, contracts by outcome). Why: it lets a writer compare episodes and same-seed pairs at a glance before reading long details.

3. State the standard errors' meaning explicitly (for example, that a measured effect within about one standard error of zero cannot be told from noise), as a factual note in "How versions are tested". Why: writers may otherwise over-read small gains; this is information about the test, not about strategy.

4. Report the character count of the current instructions and a note that counts include spaces and newlines, and show the count of the previous failed reply in the same place. Why: this reply was rejected for length twice; giving counts reduces unusable replies.

5. Reorder sections so the instructions-to-edit and request come immediately after the market rules, with the version history and episode digests following under clear headings. Why: the writer then knows the task and the text being edited before reading the long evidence.

6. Include for each episode a small table of per-manager outcomes (contracts, tested readings mean, on-time count, price), computed from the logs. Why: this removes repeated manual aggregation from reasoning excerpts and memory notes, so evidence is easier to compare across episodes.

## opus writer: opinion of the judge

**Where I agree with the judge**

The judge read the evidence correctly. The main loss was under-contracting, not bad contracts.
- On seed 711700, episode 5 contracted 3 of 13 tasks and scored -3.6; episode 1 contracted 7 and scored +38.7.
- Across all episodes, many tasks with bids of 15 to 20 were withdrawn unused.
- Realised value on released contracts was roughly 45 to 50% of worth. For example, episode 8 got 630 of value from about 1,260 of contracted worth.
- Earlier tightening edits lost in tests (versions 10 and 14), while wording tweaks landed within noise.

The judge's ranking of X, Z, Y is justified.
- It correctly found that Z silently reverts rule 4, making it nearly identical to the already-rejected version 16.
- It correctly called Y a no-op, and one that deletes useful arbiter-fee guidance.

**Improvements the judge made to X**

1. **Late-approval loss (rule 6).** This is a real leak that I missed.
   - When a submission lands on the due day, testing first and approving the next turn makes the result one day late.
   - That costs 20% of value: episode 1 contract-5, and contract-10 in episodes 3, 6 and 7.
   - Since rejection almost never happens, approving immediately and testing afterwards is strictly better.
2. **Prior of 7 until three readings (rule 3).** This handles a weakness in X. With one reading per contract (sd 2), X's "tested mean" could swing on a single noisy reading.
3. **Unproven-manager cap set to 2, not removed (rule 4).** This is a sensible middle ground. It limits how much early work goes to one unseen manager.
4. **Worked break-even thresholds for the 15/18/20 price points (rule 3).** These should cut dithering. The agent spent many turns re-deriving the same margins.

**Where I disagree or have reservations**

1. **Bundling.** The judge stacks even more simultaneous changes onto X: rules 3, 4, 5, 6, 8, 9 and 12. The SE per test is about 0.7 to 0.9 per task, so a win or loss will be unattributable. If it loses, the useful loosening may be thrown out with a harmful piece.
2. **The deadline rule went unexamined.** Neither X nor the judge tested the "never accept a bid whose deadline falls after the due day" rule.
   - Managers typically submitted 2 to 4 days after signing, often well before the deadline.
   - So accepting at due-3 or due-2 would often still deliver on time.
   - Tasks lost purely to this rule include episode 1 tasks 12, 20 and 23; episode 7 tasks 44 and 45; episode 3 tasks 8 and 16; and episode 4 task 6.
   - This is probably the second-largest leak, and it is untouched.
3. **"Managers rarely lower prices" is slightly overstated.** In episode 1 a manager re-bid at 13. It is true enough, though.
4. **Small removals with little upside.** Dropping the third plain-delivery test and the explicit "name contract_id" line saves characters but removes guard-rails for plain contracts.
   - Plain contracts are rare here, so this is a minor issue.
5. **Unreliable character counting.** The judge's first set failed the limit despite its own count of 2,983, and its explanation of the discrepancy was guesswork.
   - My own reply also failed at 3,010.
   - This points to an unclear counting method rather than carelessness.

## opus writer: prompt changes

1. **State the length-counting method precisely.**
   - Add one line under REQUEST saying exactly what is counted. For example: "length = number of Unicode characters of the text strictly between the tags, after stripping one leading and one trailing newline; each line break counts as 1."
   - Report the current instructions' length by that same method; it is already given as 2,960.
   - Why: two of the replies shown (mine and the judge's) failed or were miscounted. Writers trimmed content blindly instead of spending effort on substance.

2. **Add a per-episode summary table above the digests.**
   - Columns per episode: version, seed, tasks arrived, tasks contracted, tasks withdrawn or never contracted (with their total worth), bids received and declined, contracts per manager label with summed profit, test spend, lateness loss, score per task.
   - Why: the key patterns (under-contracting, per-manager profitability) currently have to be reconstructed by hand from long lists.

3. **Show lateness explicitly in each contract entry.**
   - Add: due day, submission day, decision day, days late at receipt, and value lost to lateness in credits.
   - Why: the late-approval loss was spotted by only one of four readers, because it had to be inferred from dates scattered across lines.

4. **Show signing-to-submission timing statistics.**
   - For each episode, give the distribution of (submission day − signing day) and (submission day − contract deadline).
   - Why: writers need this data to judge any timing-related rule. Right now it must be computed manually.

5. **Report all plays, not just samples.**
   - Give the aggregate score per task for all 16 plays of the last generation, by version, alongside the 4 sampled digests each.
   - Pair same-seed plays side by side wherever both are shown.
   - Why: sampled episodes can be unrepresentative, and the same-seed comparison was the most informative evidence available.

6. **Compress idle reasoning in the digests.**
   - Drop reasoning excerpts from turns with no action and no decision. These are lines like "nothing open, keep memory brief."
   - Use the space for more decision turns or more episodes.
   - Why: many excerpt slots (for example, episode 3 contract-1 and episode 2 contract-17) are filled with idle turns and carry no information.

7. **Restructure the version history into a compact table.**
   - Format: version, generation, opponent, effect ± SE, kept or not, one-line summary of what changed.
   - Put the full diffs in an appendix after the digests.
   - Why: the current diffs are long and repetitive. The question "which kinds of edits won or lost" is hard to answer at a glance.

8. **Note the noise level next to the test results.**
   - Show the per-seed difference standard deviation from past generations near the test list.
   - Why: writers can then see how large an effect would have to be to be measurable. This is information only, not a recommendation.

9. **Move REQUEST and its hard constraints to the top as well as the end.**
   - Cover the tags, the length limit and the no-IDs rule.
   - Why: writers read the long evidence with the constraints already in mind, which reduces unusable replies.

## new Fable session: prompt changes

1. **State the exact character-counting rule in REQUEST, and give per-line counts of the current instructions.**
   - What to change: replace "under 3000 characters, every character counted, spaces and line breaks included" with a precise definition. It should say what text is measured (everything between the tags, and whether leading and trailing whitespace is stripped), how a line break is counted (as 1 or 2), and how non-ASCII characters are counted. In "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN", add the checker's own count after each line (e.g. "[rule 3: 588]") and the total.
   - Why: all three revisions and the current text sit within 30–150 characters of the limit, so every edit is a budgeting exercise, and writers without a counting tool can only budget by arithmetic from reliable per-line counts. The judge's own first instruction set could not be used; its second reply says the set was counted at 3,023, although its own tool had counted 2,983 characters. A set that is over by an unexplained margin costs the firm an attempt or its challenger.

2. **Describe the omitted versions 0–9.**
   - What to change: instead of "(The oldest versions are left out…)", give each of versions 0–9 at least a compact entry: what it changed relative to the version it was tested against, its writer's rationale in a sentence or two, and its measured effect.
   - Why: the largest measured effects in the whole history are among these (+4.72, +4.08, −2.76, −2.43), yet the writer cannot see what produced them. A writer therefore cannot tell whether a change it is considering has already been tried and what happened, and may unknowingly resubmit it.

3. **Show past versions as word-level diffs, and add a one-line index of tried changes.**
   - What to change: in "VERSIONS", mark only the words that differ within a rule instead of reprinting whole 500-character rules as "−"/"+" pairs. Several of those pairs differ by a comma or one phrase. Before the diffs, add a table with one row per version: rules touched, a short statement of the change, kept or not kept, effect and standard error. Also state whether a reply identical to an earlier tested version is still run as the challenger.
   - Why: the real difference between versions is very hard to spot in the current format. Revision Z reproduced version 16 almost word for word (already tested, −0.52), and its rationale wrongly said other rules were unchanged while it also reverted rule 4. A clear index lets writers see what is already tested.

4. **Give every contract's derived facts in its outcome line.**
   - What to change: for each released or delivered result add the true quality (it is implied by value and worth, so nothing new is revealed), the on-time value, days late, and value lost to lateness. Also give the mean and count of the agent's readings.
   - Why: the writer currently has to invert the value formula by hand to see how readings and stated quality relate to actual quality. Lateness losses are invisible unless the writer compares "result received day" with "due day" (e.g. submitted on the due day, approved the next day). These facts are needed to judge any testing, approval or acceptance rule, whichever direction the writer takes.

5. **Add a per-episode table of all tasks, including those that ended with no contract.**
   - What to change: after each OUTCOME, add one row per task: worth, due day, the bids available (manager seat, price), the final status (contracted, withdrawn, or left unposted or past due), the day of the last round in which a bid could still have been accepted on time, and the profit if contracted. Add totals: tasks arrived, contracted, uncontracted, and summed worth of each group.
   - Why: score per task is divided by all tasks that arrived, but the digest's accounting covers only contracts. What happened to the other tasks is scattered across the long "TASKS, POSTS AND BIDS" list and has to be tallied by hand.

6. **Select reasoning excerpts for uncontracted tasks too, and collapse idle turns.**
   - What to change: besides "best and worst contracts", show the agent's reasoning for a sample of tasks that ended without a contract (the turns in which it considered their bids), and for every rejection and dispute. Replace runs of no-action turns with one line (e.g. "18 further turns, days 13–24: no action"). Cut the MEMORY samples from 10 to about 3, since they mostly restate the instructions.
   - Why: selecting by contract profit means the agent's reasons for not contracting appear only incidentally. Meanwhile a large share of the digest is repeated lines such as "task-1 is past due, no action". Writers need to see how the agent actually reads and applies each rule at every kind of decision point.

7. **Add a cross-episode summary before the digests, with same-seed plays side by side.**
   - What to change: insert one table with a row per episode: version, seed, tasks arrived, contracts made, released/ended/disputed, value obtained, spend by category (escrow price, setup fees, tests, arbiter fees), score and score per task. For the paired seeds (1/5, 3/6, 4/7), add a task-by-task comparison ("task-13: episode 1 contracted at 15, profit 19.26; episode 5 withdrawn"). Label each episode heading with its pair ("same seed as episode 5").
   - Why: the same-seed pairs are the most controlled evidence in the prompt, but comparing them now means scrolling between digests tens of thousands of characters apart. Two of the three writers made no use of them.

8. **Add a per-manager-seat summary across episodes.**
   - What to change: for each manager seat in each episode, list the number of bids, the bid price range and whether any bid was ever changed, contracts won, results delivered on time, late or never, and the mean true quality delivered.
   - Why: seats name the same firm across episodes, and the instructions must work against these counterparties. The facts are present but spread over hundreds of bid and contract lines. A neutral tabulation lets every writer start from the same accurate picture instead of impressions from a few contracts.

9. **Give fuller test data.**
   - What to change: in "TESTS BETWEEN VERSIONS", give per-seed differences for every generation, not only the latest. For the latest generation, give per-seed levels for both arms on all 8 seeds (score per task, tasks arrived, contracts made), including the plays not chosen for digests, and mark which plays have digests.
   - Why: the eight digests are a random half of the sixteen plays. Writers cannot tell whether the episodes shown are typical of each version, or how large seed-to-seed variation is compared with the effects being measured. That matters for deciding how much weight to give any single episode.

10. **Flag the episode-specific values in the market rules.**
    - What to change: where the rules say "your wealth share is 1.21 … starting balance 72.60 … per-task budgets 36.30", add a bracketed note in the writer-facing text that these are one episode's values. Say that the agent sees its own values each market (wealth share 0.6–1.4), and that the instructions text is the same in every market.
    - Why: it stops a writer from treating 1.21 or 36.30 as constants when weighing the evidence. The digests show starting balances from 53.40 to 79.80.

11. **Add a short table of contents and move the reading notes up.**
    - What to change: at the top, list the sections in order with their approximate sizes, and state that the task and output format are under REQUEST at the end. Move "NOTES ON READING THE EPISODES" and "HOW VERSIONS ARE TESTED" ahead of the version history, so the definitions of profit, score per task, seats and the kept/not-kept rule are read before the numbers that depend on them.
    - Why: the prompt is very long, and the definitions needed to interpret the version tests and digests currently come after or between them. A map and definitions-first order reduce misreading.

# buyer_1_g11 (current version 7, other version 9)

## haiku writer: opinion of the judge

I agree with the judge's ranking, with Z first, and with its diagnosis of several leaks. Version 7 did over-test. The rules make approval and auto-release pay the same price, so testing only matters for rejection. Waiting for auto-release on due-day submissions does cost value, since the buyer's value counts from receipt and the 20% daily lateness penalty applies. The deadline line in version 7 is also wrong: the rules say the deadline is the later of the due day and signing day + 4, capped at due day + 4, so "min" is incorrect. Several escrows expired because the agent declined in-cap bids and then sat on tasks, and an expiry costs only the setup fee. The judge's point that Y's and X's edits target rare events is fair. My own revision was marginal, and the judge was right to rank it last.

I disagree with some of the judge's conclusions. The claim that delivered results averaged about half of worth mixes high-quality approvals with the many results near quality 5 to 6. At quality 5 to 5.5 a result is worth only about 20 to 25% of worth, so a 30% cap loses money on those deals. The digests support a cap near 25 to 28%, not 30% across the board. The judge's back-solving of true quality from values is sound for a few cases, but it is a small sample. "Managers' readings are 4x as precise as yours" is a correct reading of the rules (sd 0.5 vs 2), though it does not show the agent's means are wrong in a specific direction. Approving on the due day without tests is defensible, because rejection is rare and the only thing tests could change. Immediate approval for any submission whose manager has a clean record is also reasonable. Removing the gray-zone rule is consistent with that logic, since the agent would approve those results anyway at the same price. The "messaging bidders cut bids to 13" finding rests on one episode and should be treated as weak evidence.

Overall, Z's changes are more likely to help, but its 30% cap and its "cheapest in-cap bid" rule carry real downside risk that the judge's own evidence only partly supports.

## haiku writer: prompt changes

1. At the top of each episode section, add one line of counts: tasks that arrived, tasks contracted, contracts released, contracts expired or ended unsubmitted, and disputes opened. These are currently spread across the outcome, contract and task sections, so a writer has to add them up by hand.

2. In each contract entry, state explicitly the day of submission relative to the due day and the day of decision or release, for example "submitted 0 days before due; released 2 days after submission." The digest gives the raw days, but the timing relationship is what matters for lateness and is easy to miss.

3. Group each episode's contracts by manager, with each manager's contracts listed together and their outcomes shown. Manager IDs are random per market, so this grouping stays inside one episode and does not name anyone across episodes.

4. Add headings to the market rules that match the decisions the agent faces, such as "Deadlines and lateness," "Escrow submission and release," "Disputes and arbiter," and "Payments and refunds." Put each rule under the heading that matches the decision it governs, and keep the rule wording unchanged.

5. Show the current instructions in full once, then show each earlier version as a full text with its tested effect on the same line, instead of only as diffs from the current version. Diffs chained across eight versions are hard to follow, and the full text lets a writer see each version as a whole.

6. Add a short note in the digest section on how the reasoning excerpts were selected (which turns, and what was cut for length). Writers currently cannot tell whether a missing rationale means the agent did not think about a contract or that the excerpt was omitted.

## sonnet writer: opinion of the judge

Agreement: The judge is right that X and Y barely change anything. The rejection rule already required a clear shortfall, so tightening it targets a rare event, and the likely effect is near zero. Its observation that many tasks went unfilled (e.g., 3 of 11 in episode 4, 9 of 17 in episode 2) because bids of 15-18 sat at 26-30% of worth matches the digests. The point that tests cost 31-56 credits per episode while approval and auto-release pay the same price is also well supported. Ranking Z first is reasonable.

Disagreement and caution: The judge's own instruction set makes many simultaneous, aggressive changes: a 30% cap, approving without tests, dropping the max(threshold, 6) floor, a new threshold rule, counter-offer messages, a new manager-preference scheme. The history shows large untested rewrites often lose (versions 3, 8 and 9 each lost, by 0.75 to 1.3 per task, with standard errors around 1). Several claims rest on thin or back-solved inference. "Stated quality has been accurate" is shaky: in episode 2, contract-9 stated 5.3 and the arbiter-level evidence plus six readings suggested lower. The claim that managers' readings are more precise is true in the rules, but managers can still inflate claims. Approving every submission without verification removes the buyer's only protection against bad managers, and the lost-dispute evidence concerned rejections, not approvals. A 30% cap on plain and escrow means paying 33% of worth with fee, which is marginal when average realised value is about 40-50% and variance is high. The sense that waiting loses value is a real insight (due-day submissions auto-releasing two days late), and the "approve now on due day" rule is a good, targeted piece. But the judge's package would have been safer as an incremental challenger: raise the cap modestly, approve immediately on due-day submissions, and cut redundant tests. Overall: right diagnosis, overreaching prescription.

## sonnet writer: prompt changes

1. Put a compact table of the test history first, one row per version with the measured effect and standard error. Say plainly that effects within about two standard errors of zero are indistinguishable from noise. This lets writers weigh how much evidence each past result carries.

2. Add a per-episode summary line before each digest: tasks arrived, tasks contracted, total test spend, total escrow fees, and the count of contracts by outcome. Writers currently have to reconstruct these from long listings, and they are the quantities that show where credits went.

3. Label each digest header with which version produced it and which other digest shares its seed. Place paired seed episodes adjacent so differences between versions on the same market are easier to compare.

4. Replace the repeated full-text copy of the current instructions at the end of the prompt with a pointer to the earlier copy, apart from the editable text itself. This frees space for the digests, and the character limit remains stated once, in the request.

5. Add a short glossary of fixed rule facts that writers have gotten wrong, taken directly from the market rules: for example the exact deadline formula and when value counts from for escrow results. State them as quotations from the rules, with no commentary on strategy. This reduces the chance that a revision carries forward a mistaken restatement of the rules.

6. In the digests, add for each contract the day the result was received and the due day side by side, so lateness is visible without calculation.

## opus writer: opinion of the judge

**Overall verdict.** The judge's analysis is the strongest of the four documents, mine included. Its ranking (Z, then X, then Y) is right. Its own instruction set fixes real errors in Z, but it also brings in one change that works against its own main argument, and it bundles too many changes into a single challenger.

**Where I agree, with the evidence checked:**

1. **Value counts from the day of receipt; pay is fixed at submission.** This is the most important point, and I missed it. My Z kept "otherwise take no action (auto-release pays the same)", which is false from the buyer's side whenever a submission arrives near the due day. The cases bear the judge out:
   - Contract-12 in episode 1 was submitted on day 14, its due day. Auto-release came on day 16, so it was 2 days late, and 8.79 is about 60% of its on-time value.
   - Contract-71 in episode 1 was submitted on day 47, its due day, and released on day 49. It was worth about 20 on time and returned 12.12.
   - Contract-28 is the same result in two episodes. In episode 5 it was tested on the due day and approved the next morning, returning 30.34. In episode 1 it was approved on time and returned 37.92.

   "Approve at once on or after the due day" is cheap and clearly positive.

2. **Stated quality was accurate; 3-reading means were not.** Back-solving true quality from realised value confirms this. Contract-73 in episode 1 was stated 5.9, read at a mean of 7.67, and implies about 5.7. Contract-33 in episode 1 was stated 8.7, read at a mean of 6.47, and implies about 8.3. Manager readings have a quarter of the buyer's noise. Since approval and auto-release pay the same, tests only matter for rejection. Testing only first submissions or past over-claimers is sound, and it saves 1-2 credits per task.

3. **Unfilled tasks and a cap near 30%.** Fill rates were 21/35, 9/17 and 3/11 in the version-7 episodes, and released results were worth roughly 40-60% of task worth. Bids of 15-18 on tasks worth 50-65 had positive expected value.

4. **The deadline formula in version 7 contradicts the rules.** The rules make the deadline the later of the due day and signing day + 4, not the minimum.

5. **The counter-offer message has real support.** In episode 5, after messages, bids fell from 18-20 to 13.

6. **X and Y.** I agree they are near-zero edits aimed at a case the 2-below-threshold rule already forbade.

**Where I disagree or have doubts:**

1. **Threshold 6 for tasks worth 60+.** This works against fill rate, the judge's own main lever.
   - The same-seed comparison is the cleanest evidence available. Episode 3 posted at threshold 5 and filled 12 contracts for 240.96. Episode 7 posted mostly at threshold 6 and filled 8 for 149.63.
   - The better results at threshold 6 may come from which manager bids, not from the threshold itself.
   - The fallback of editing the post back to 5 costs at least a round and probably a day.

   Threshold 5 everywhere would be the safer default.

2. **Too many simultaneous changes.** These include the cap, approval timing, test policy, threshold, messaging, ledger format and the end-contract wording. Versions 2, 3, 8 and 9 all lost, and the kept versions were mostly incremental. With a standard error of about 1 per task, a multi-change bundle that includes one harmful change (the threshold) can hide its gains. I would keep:
   - immediate approval;
   - the test-only-to-verify rule;
   - the 30% cap;
   - the counter-offer message;

   and drop the threshold-6 rule.

3. **"Stated quality has been accurate" invites exploitation.** A manager that learns the buyer never tests could inflate its claims. The judge's rule to test after an over-claim of 2 or more limits this, but only after one loss. Since pay is fixed either way, the exposure is mainly to the prices accepted, so the risk is moderate.

4. **Smaller points.**
   - Arbiter fee judged at threshold quality: reasonable.
   - Dropping "do not end an escrow while a submission is under review": harmless, since the rules prevent it.
   - The "fewer than 2 unsubmitted contracts" preference: a softer echo of version 8's per-manager limit, which tested worse. It should be watched.

**On my own Z.** I got the cap, the testing waste, the deadline formula and the softened ban right. I got the auto-release claim wrong. "Cheapest in-cap bid" was too blunt given episode 2, where one manager let four escrows expire.

## opus writer: prompt changes

1. **Add per-contract value columns to each contract entry.** Show:
   - the on-time value;
   - the day of receipt against the due day;
   - the share of value lost to lateness;
   - the result's true quality, which the market knows.

   **Why:** the most costly mechanism (value counts from receipt, pay from submission) had to be reverse-engineered from scattered numbers, and I missed it. True quality next to stated quality and buyer readings shows directly how reliable each signal is.

2. **Add a per-episode table of uncontracted tasks.** For each task, show its worth, due day, the lowest bid, the lowest bid as a percentage of worth, and the bidder's threshold.

   **Why:** the size of the "unfilled task" loss, and how it depends on threshold and price, is hard to total from long bid lists. Some of those lists are also truncated ("31 evenly spaced of 35").

3. **Add a short cross-episode summary table at the top of the digests.** One row per episode, with:
   - version and seed;
   - tasks arrived and contracts made, split into released, ended and expired;
   - spending on tests, fees and tokens;
   - lateness losses;
   - disputes;
   - score per task.

   **Why:** writers currently tally these by hand and make errors. A table makes the main costs comparable at a glance.

4. **Place same-seed episode pairs next to each other, with a per-contract diff.** Seed 711000 (episodes 1 and 5) and seed 711004 (episodes 3 and 7) are the best controlled evidence, but they sit far apart in the prompt. Label each pair explicitly, and list where the two plays diverged, such as different posting thresholds or different accepted bids.

5. **Add a rules quick-reference block before the digests.** Extract the exact timing rules from the market rules, without commentary:
   - how the contract deadline is computed;
   - when auto-release happens;
   - from which day a result's value is counted under approval, auto-release and dispute;
   - when escrow pay is reduced.

   **Why:** these rules are buried in long prose. Current instructions misstated one of them, and writers did not catch it.

6. **Show the per-seed breakdown for every past generation, not only the latest,** together with each version's measured effects next to its diff.

   **Why:** this helps writers judge noise against signal and see which kinds of edits have survived testing.

7. **Show the character count of each version beside its text,** and show the diff of the current instructions against the last kept version.

   **Why:** it makes the length budget visible and shows what was actually tested.

8. **Report each other participant's bidding pattern per episode as neutral counts.** For each participant, give the number of bids by threshold, the price range, and the counts of on-time submissions and expiries.

   **Why:** much of the evidence about who bids on what, and who delivers, is spread across long lists and partly cut off.

## new Fable session: prompt changes

1. **Add true quality and a lateness breakdown to every contract outcome line.**
   - Change: in each "outcome" line under == CONTRACTS ==, add the result's actual quality, the mean of the agent's readings, the day submitted, the day received, days late at receipt, the on-time value and the value lost to lateness. Example: "quality 5.6 (stated 5.4, your mean 4.35 over 2 readings); submitted day 14, received day 16, 2 days late; on-time value 14.65, lost to lateness 5.86, value to you 8.79".
   - Why: the digest gives only the final value, so a writer must back-solve quality from the value formula. That is the only way to see how stated quality and the agent's readings compare with the truth, and how much value was lost between submission and receipt. Two of the three writers never did this arithmetic.

2. **Add a task-funnel table at the top of each episode, and one across all 8 episodes before the first digest.**
   - Change: after each == OUTCOME ==, add a table of counts and summed worth for:
     - tasks arrived;
     - tasks posted;
     - tasks contracted;
     - results received on time;
     - results received late;
     - contracts ended or closed with nothing released;
     - tasks that drew at least one bid but were never contracted;
     - tasks that drew no bid.
   - Change: for never-contracted tasks, also give the lowest bid as a percentage of worth (minimum, median, maximum).
   - Change: repeat the same rows in one cross-episode table, one column per episode with its version, placed before EPISODE 1.
   - Why: profit is reported only per contract, so tasks that never became contracts appear nowhere in the accounts. A writer can find them only by reading every task entry and dividing bid by worth by hand.

3. **Add a per-episode profit breakdown by how each contract ended.**
   - Change: under "Your contracts by outcome", give count, total profit, total test spend and total lateness loss for:
     - approved;
     - auto-released with no decision;
     - released after a dispute;
     - rejected and ended;
     - ended overdue or closed late;
     - plain contracts paid;
     - plain contracts unpaid.
   - Why: the totals for tests, fees and value are given only for the whole episode. A writer cannot see which type of outcome produced the gains and losses without summing 20 contract entries.

4. **Add a per-manager table for each episode and across episodes.**
   - Change: for each manager seat, show:
     - number of bids on the firm's posts;
     - bid price range, and bids as a percentage of worth;
     - how many of its bids were on posts at each requested threshold;
     - contracts signed;
     - submissions on or before the due day, and after it;
     - contracts with nothing submitted;
     - mean stated quality, mean actual quality and mean of the agent's readings;
     - the firm's total profit with that manager.
   - Change: keep the existing note that a seat's instructions can differ between episodes.
   - Why: the manager labels are stable across episodes, but the facts about each one are scattered over hundreds of bid and contract lines. Patterns by manager, such as who bids on which posts, who lets contracts lapse and whose claims match results, currently need manual tallying.

5. **Add a side-by-side comparison for episodes on the same seed.**
   - Change: for seeds 711000 (episodes 1 and 5) and 711004 (episodes 3 and 7), add one table with a row per task, covering under each version:
     - manager;
     - price;
     - threshold;
     - day submitted and day received;
     - outcome;
     - value;
     - profit.
   - Why: these pairs have the same tasks and often the same result labels, so they are the cleanest evidence in the prompt of what a difference in behaviour did. The two plays are now thousands of lines apart and must be matched by hand.

6. **Show every task entry, and put messages into the post timelines.**
   - Change: stop dropping task entries for length ("31 evenly spaced of the 35 entries"). To make room, use one compact line per task: worth, due day, posted day and round, threshold, each bid as "manager: price (% of worth), threshold, day.round, any change", and what became of it.
   - Change: insert each message the agent sent or received, with day and round, into the timeline of the post it concerns, in addition to the == MESSAGES == section.
   - Why: the dropped entries are mostly uncontracted tasks, which contract profit does not cover. With messages listed apart from bids, a writer cannot easily tell whether a bid change followed a message.

7. **Cut repetition in the reasoning excerpts and add excerpts for uncontracted tasks.**
   - Change: collapse consecutive turns in which the agent took no action on a contract into one line, for example "days 19-25: 21 idle turns, no action".
   - Change: reduce memory samples from 10 to about 4 per episode.
   - Change: use the space for a new section per episode, "REASONING ABOUT TASKS YOU NEVER CONTRACTED". It should show the agent's reasoning on the turns it looked at bids for a sample of such tasks, plus the turn where it first saw each submission that was later auto-released.
   - Why: the "worst contract" slots are now filled by 1.50-credit lapsed escrows with dozens of near-identical idle turns. Reasoning is selected by contract, so the agent's thinking about tasks without a contract appears only by accident.

8. **Give per-seed differences and task counts for every past test.**
   - Change: under == TESTS BETWEEN VERSIONS ==, list the per-seed score-per-task differences for all generations, not only generation 10. Add the number of tasks the firm received on each seed.
   - Why: with one mean and one standard error per test, a writer cannot tell whether a result came from one or two seeds or was consistent. Without that, it is hard to judge how much weight each kept or not-kept verdict deserves.

9. **Add the other buyer's results in the same markets, if available.**
   - Change: in each == OUTCOME ==, add one line for the other buyer seat:
     - score per task;
     - tasks arrived and tasks contracted;
     - mean accepted price as a percentage of worth, if its worths are available, otherwise the mean accepted price.
   - Why: the writer sees only its own firm's results and has no reference for what the same market, with the same managers, yielded to the other participant on the same side.

10. **State the permitted scope of revision neutrally in the REQUEST.**
    - Change: replace "Edit the current instructions, repeated just above (2855 characters, 145 under the limit): change, add or remove any lines, and copy each line you keep exactly" with wording that says:
      - the reply may leave the text unchanged, change any number of lines, or replace it entirely;
      - the only length constraint is the 3000-character total;
      - exact copying applies only to lines the writer chooses to keep, so the diff is clean.
    - Change: rename the last heading from "THE TEXT TO EDIT" to "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN".
    - Why: the present wording and the "145 under the limit" figure can read as a limit on how much may change. Two of the three writers changed one or two lines. A statement of what is allowed, with no preference among the options, removes that unintended framing without pointing to any kind of content.

# buyer_1_g21 (current version 19, other version 17)

## haiku writer: opinion of the judge

The judge's core diagnosis is well supported by the digests. The clearest avoidable losses come from rejections above the 3.0 cutoff: contract-38, contract-3, contract-19 (two episodes), and contract-53 were all rejected or disputed at buyer means of 4.0 to 4.7, and the arbiter read 5.4 to 6.2 each time. Those are the largest single losses in the batch, and the rule text already states the cutoff, so the failure is one of application, not missing information. The judge is right that the lessons cited by the agent ("auto-releases at mean 5-5.5", "auto-releases below 4.5 lost money") pushed it toward rejecting, and that removing or rewording them is sensible.

I agree with the judge that Revision Y is the strongest of the three. It puts the evidence at the decision point, and its arbiter-fee fix is genuinely useful. The episode 3 buyer skipped a 9-credit fee on a result the arbiter had read at 5.4, and valuing the result at the arbiter's precise reading rather than the buyer's noisy mean is a sound correction. The point about waiting for auto-release past the due day is also a valid observation about lateness.

I disagree with several parts of the judge's composite. First, the re-bid change (any bid over cap, up to 30% over) is the least supported. The digests show re-bids sometimes succeeding, but the evidence is thin, and the judge itself admits it is the least tested change. Widening it while the narrower version measured only +0.54 with a standard error of 0.94 is a risky stack of untested changes. Second, the gray-zone rule as rewritten ("never reject") with an approve-early clause mixes two decisions and removes the 20% price cap, which the digests do not show was harmful. Third, the judge's rationale says the arbiter fee fix "would have recovered about 9", which overstates the case, since the arbiter fee was paid in some episodes and not others depending on value at the buyer's own reading.

Overall, the judge is right about the main error and the arbiter-fee issue, but the bundle of untested changes in its final instruction set goes beyond what the evidence supports. I would take the reject-line fix, the lesson removals, and the arbiter-reading valuation, and leave the re-bid expansion for a separate test.

## haiku writer: prompt changes

1. In the section that describes the scoring, add a short worked example of how one escrow contract's profit is computed (price, setup fee, value from quality, lateness discount). The current prompt gives the formula but no concrete numbers, so writers must reconstruct the arithmetic themselves, and a worked case would make the cost of a 1-credit test versus a 15-credit price easier to reason about.

2. Present the per-episode outcome table in a fixed, labelled order (for example, contract, buyer readings, arbiter reading, dispute result, profit), not as free text, so the writer can compare contracts across episodes without re-parsing each entry.

3. State explicitly, in the rules section, what information the arbiter's reading is based on (noise SD 0.5 and its timing), in the same place as the dispute rules, rather than only in the dispute paragraph. This places the precision difference next to the decision it affects, without suggesting what to do with it.

4. Move the "Money outside any contract" and token-cost description into the same block as the other score components, so the score definition is in one place and writers do not need to infer which costs are counted.

5. Separate the market-wide facts (fixed rules, the value table, the cap arithmetic) from episode-specific observations, under distinct headings, so writers can tell which claims are rules and which are observed patterns that may not hold in a new market.

6. Give each digest's contract list the same field order and units, and state the units (credits, days, round numbers) once at the top of the digests, to reduce ambiguity in reading prices and deadlines.

7. Ask the writer to state, for each changed line, the digest evidence it relies on, in the rationale, so that the reviewer can check each change against the evidence rather than against the writer's summary.

## sonnet writer: opinion of the judge

Agreement: The judge's diagnosis is well supported. Four lost disputes (episodes 1, 3, 4, 7) came from rejecting at means of 4.0-4.7, and the arbiter read 5.4-6.2 each time. Placing the evidence at the reject line, as Y did, is the right place. The arbiter-fee fix is also sound: the arbiter's SD 0.5 reading is far more precise than a 3-4 reading mean with SD 2, so valuing the result at it is correct. Dropping the "auto-release at mean below 4.5 lost money" lesson is reasonable, since the agent cited it to justify rejecting.

Disagreement and caution: The judge's own changes go beyond Y and are untested. (a) Re-bid requests on any bid over cap, "even from 30% over", extends a rule whose narrower 10% version was only +0.54 with SE 0.94, so the evidence is weak. The claim that those contracts were profitable on average is anecdotal. It could also cost more tokens and delay posts past deadlines. (b) "Approve now if auto-release would land after the due day" is plausible but reasoning about lateness is complex and could cause approvals at mean 5-5.9, which the earlier lessons flagged as losing. The approval floor of 6 is kept, but the gray-zone approve instruction is ambiguous about the mean threshold. (c) Removing "on time (full price)" and the 20% gray-zone price clause changes several behaviors at once; the history shows multi-change versions often failed (versions 12, 14, 15, 18 all lost). I would prefer Y's smaller edit, perhaps plus only the most clearly supported piece of the judge's changes. The judge's ranking Y > X > Z is reasonable.

## sonnet writer: prompt changes

1. Add a per-version results table near the top of the tests section: version, measured effect, standard error, number of episodes, and whether kept. Currently this is spread over prose lines and diffs. A compact table lets the writer see the noise level (SEs are mostly as large as effects) at a glance.

2. Add a short "evidence summary" section before the digests that lists, for each episode, the final score per task and the version, in one line each. Writers currently must read ~8 long digests to compare outcomes; this orders information from overview to detail.

3. In each digest, put the "best and worst contracts" reasoning block directly after the outcome and contracts table, and label each contract's net profit in a single sorted list (largest loss first). This puts the largest losses where the writer reads first, without suggesting any remedy.

4. Label the old versions' diff blocks with their test result in the heading line (e.g. "VERSION 14 — tested, not kept, -1.685, SE 1.011") rather than inside a trailing parenthetical, and omit the repeated unchanged-line counts. This shortens the prompt and makes outcomes scannable.

5. State the character count of the current instructions and the limit once, at the top of the REQUEST, and state explicitly that the count includes all characters. Previous replies were rejected for length; making the constraint prominent and giving the exact remaining budget in one place reduces unusable replies.

6. Present the previous replies and the follow-up material (other revisions, judge) in a separate clearly labelled section with a heading stating its purpose, so the writer does not confuse earlier drafts with the current text to edit.

## opus writer: opinion of the judge

**Where I agree**

The judge's diagnosis is right, and it is sharper than mine.
- Four rejections above the 3.0 cutoff lost disputes, and the losses were large: -11 to -24 per contract.
- In every case the agent knew the rule and broke it. Its reasoning was the same each time: "value at my mean is below price, so paying is wasteful."
- The judge also saw something I missed. The lessons "auto-releases at mean below 4.5 lost money" and "approvals or auto-releases at 5-5.5" were cited in the agent's own reasoning as grounds for considering rejection (episode 6 contract-27, episode 7 contract-3). My revision added evidence at the reject line but left those lessons in place. Removing them is a sound improvement.
- Its check of the arbiter-fee fix holds up against the numbers. In episode 3 the arbiter read 5.4 on the due day for a worth-75 task: the result was worth about 18 against a fee of 9. In episode 7 the result was 2 days late, not 4, so it was worth about 10 against 7.5.
- Its ranking (Y, X, Z) seems right. Z's "auto-releases at mean 4-5.5" amplifies the same temptation, and its ROLE line becomes inaccurate.

The gray-zone lateness fix is also correct and was missed by all three writers. Approval and auto-release pay the manager the same amount, but value counts from the day of receipt. In episode 1, contract-32 was submitted on its due day and auto-released two days later, losing about 3 credits compared with approving a day earlier. The judge's version is in fact conservative: whenever the agent does not intend to reject, approving as soon as the readings are in is never worse than waiting. A simpler rule would do: "if not rejecting, approve as soon as you have readings."

**Where I disagree or have reservations**

1. **Too many changes at once.** The judge's set bundles four substantive changes: removing lessons, a new gray-zone action, the fee rule, and broader re-bids. The version history shows that multi-change challengers often lost (versions 12, 14 and 18). With a standard error near 1 per task, bundling makes it impossible to tell which change helped.

2. **The broadened re-bid rule is the weakest change.**
   - The evidence is mixed. Re-bids from 20-36% over cap did come in (episodes 3 and 6).
   - But several cheap contracts won that way were poor. Episode 6 contract-27 at 11.25 auto-released at mean 3.8. Episode 3 contracts 20 and 47 at 13.25 each lost about 4-5.
   - The judge's own note that the 10% version measured +0.54 ± 0.94 is not support for extending it further.
   - Its "8 of 22 tasks unfilled" figure in episode 8 is true. But many of those tasks were worth 42-52, where at a fair price the margin is thin even when they are filled.

3. **Dropping "Message with readings" and the 20% gray-zone price clause.** Both cuts are defensible. Still, removing text that never caused a loss adds untested variation for little gain.

4. **Length.** The judge says "about 2,960 characters by my count." Its two longer lines make an overrun plausible, and an over-length set is unusable. That should have been verified, not estimated.

Overall, I would keep the judge's first three changes: the rejection wording, removing the misleading lessons, and the fee rule. I would make the approval rule a simpler "approve promptly when not rejecting." I would leave the re-bid rule at 10% for now.

## opus writer: prompt changes

1. **Add one cross-episode contract table before the episode digests.** One row per escrow or plain contract across all 8 episodes, with these columns:
   - version, episode, price as % of worth
   - stated quality, buyer's mean and number of readings, arbiter reading if any
   - action taken (approve / reject / auto-release / end)
   - submission day versus due day, receipt day versus due day
   - profit

   *Why:* Writers currently have to reconstruct recurring patterns, such as repeated rejections at similar means, by scanning eight long digests. A compact table makes frequency and size comparable at a glance.

2. **Add two lateness columns to each contract entry: "days late at receipt" and "value lost to lateness."** *Why:* The rules make value depend on receipt day, while manager pay depends on submission day. This distinction is easy to miss, and the digests only show the final value. All three writers missed a lateness-driven loss that the judge found.

3. **Add a per-episode list of tasks that never got a contract.** For each such task, list its worth, due day, every bid as % of worth, and any re-bid messages and responses. *Why:* Unfilled tasks are currently scattered across the bid lists. Their total cost (or saving) is invisible next to the contract losses.

4. **Add a per-version aggregate block.** For each version, show counts and total profit by outcome type (approved, auto-released, disputed won/lost, ended unsubmitted, plain paid), plus the number of tasks left unfilled. *Why:* This lets writers weigh categories of gain and loss without hand-tallying.

5. **Index each digest's reasoning excerpts to the instruction lines they invoke or quote.** For example: "cites LESSONS line 4." *Why:* It shows writers which lines actually drive the agent's decisions, including lines that are misread. Today this can only be inferred from free text.

6. **Print the current instructions once with line numbers and per-line character counts, next to the REQUEST, and state the total.** *Why:* Writers edit under a hard 3000-character limit. Per-line counts make trade-offs exact and reduce the risk of an over-length reply. A numbered copy also makes the version diffs easier to read.

7. **Show per-seed results for every past generation, not just the latest. When two shown episodes share a seed (as episodes 4 and 7 do), put a side-by-side diff of their decisions where they diverged.** *Why:* Same-seed pairs are the most direct evidence of what an instruction change did. Currently writers must align two long digests by hand.

8. **Reorder the prompt.** Use this order: rules, then version history with tests, then aggregate tables (items 1, 3, 4), then episode digests, then the text to edit, then the request. *Why:* Summaries before details help writers form hypotheses first and then check them in the digests, rather than the reverse.

## new Fable session: prompt changes

1. **Add a cross-episode summary table before the first episode digest.**
   - Under a heading such as "== SUMMARY OF THE 8 EPISODES ==", give one row per episode: episode number, seed, version, days, tasks arrived, tasks contracted, tasks never contracted, score, score per task.
   - Under it, give a second table with one row per way a contract or task ended, and columns for count and total profit, split by version. The rows would be:
     - escrow approved;
     - escrow released automatically;
     - escrow rejected, dispute lost, arbiter's fee paid;
     - escrow rejected, dispute lost, fee not paid;
     - escrow rejected, not disputed;
     - escrow ended with nothing submitted;
     - plain delivered and paid;
     - task never contracted (count and total worth).
   - Why: the writer currently has to build these totals by hand from about 100 contract entries. All three writers targeted one loss category and missed others that the same data shows. A mechanical tally lets the writer see where score was gained and lost before reading the detail, and check figures quoted in the current instructions (such as "one in five escrows expired") against the data.

2. **Show the true quality of each result in the contract entries.**
   - For every result submitted or delivered, including rejected results and results that never became the buyer's, add "true quality q" next to the agent's readings and the stated quality.
   - For a result that never became the buyer's, also add the value it would have had if received on the day it was released.
   - Why: "value to you" already implies true quality for released results, but only through a calculation, and not at all when the value is 0. Showing it directly lets the writer judge how far the agent's readings, the manager's stated quality and the arbiter's reading each were from the truth.

3. **Put the agent's reading mean and count on every decision event line.**
   - On each "you approved", "you rejected", "released automatically", "you paid" and "you paid / did not pay the arbiter's fee" line, append "(your mean M over n readings at that time)".
   - Why: the writer now has to average the readings by hand to see what the agent knew when it acted. Having it on the line makes it quick to compare what the agent did with what its instructions said at that mean and count.

4. **State lateness and unpaid arbiter's fees explicitly in each contract's outcome line.**
   - Add "received N days after the due day; value lost to lateness X" whenever N > 0.
   - After a lost dispute where the fee was never paid, add "arbiter's fee of F never paid; the result never became yours".
   - Why: these facts are currently only implied, by comparing "result received day" with "due day" or by "value to you 0.00". The writers overlooked both the lateness of several automatic releases and the unpaid-fee cases.

5. **Add a per-episode tally of unfilled tasks and re-bid requests to the "TASKS, POSTS AND BIDS" section.**
   - For each task never contracted, add its lowest bid as a percentage of worth.
   - At the end of the section, add: "re-bid requests you sent: N; followed by a lowered bid from that manager on that post: M", with the original and revised price of each as a percentage of worth.
   - Why: unfilled tasks score zero but appear only as scattered "you withdrew" lines. Whether managers lowered bids after a message can now be found only by cross-reading the MESSAGES and bid lists. A tally shows the writer how much worth went uncontracted and how managers actually responded.

6. **Show each earlier version as a diff against the incumbent it was tested against, not against the current instructions.**
   - Keep the test result and the writer's rationale next to each diff.
   - Add a one-line index at the top: version, incumbent, lines changed, measured effect, standard error, kept or not.
   - Why: diffs against the current text repeat the same unrelated differences for every version (the same ROLE and LESSONS lines appear in six diffs) and hide the one change each test measured. A diff against the incumbent shows what was tested and what its measured effect was.

7. **Give per-seed scores per task for both arms of the latest test, and say which sampled episodes they belong to.**
   - Replace the list of per-seed differences with a table: seed, challenger score per task, incumbent score per task, difference, tasks arrived, and the episode number where that play is one of the 8 digests.
   - If available, give the same table for earlier generations.
   - Why: the writer sees four episodes per version on mostly different seeds, and cannot tell how much of the gap between, say, episode 5 and episode 1 is the seed rather than the version. The table lets the writer place each digest within the full test and see how large the seed-to-seed variation is relative to the measured effects.

8. **Trim idle-turn excerpts from the "REASONING" sections and use the space for decision turns.**
   - Keep only turns in which the agent took, or explicitly considered and declined, an action on that contract: accepting, testing, approving, rejecting, ending, paying the arbiter's fee.
   - Replace runs of idle turns with one line such as "(14 further turns mention it with no action)".
   - Add the same decision-turn excerpts for every contract that involved a rejection, a dispute or an automatic release, even when it is not among the two best or two worst.
   - Why: many excerpts are dozens of near-identical "nothing to do, task past due, not reposting" lines. They push out the few turns where the agent weighed its instructions against a decision, which is what a writer needs to see how the instructions were read.

9. **Reduce the MEMORY section to entries that differ materially.**
   - Show the first memory write, the last one, and any write that adds or changes a rule, a manager assessment or a stated lesson. Mark omitted writes with a count.
   - Why: the ten evenly spaced entries mostly repeat the same ledger and restated rules. Selecting changed entries shows how the agent's working rules drifted from the instructions, in less space.

10. **Add character counts per section and per line of the current instructions where they are repeated before the REQUEST.**
    - For example, prefix each line with "[143]" in a separate annotated copy, clearly marked as not part of the text, and give section totals.
    - Why: the limit leaves 31 characters. Every writer had to cut text to fit, and one rationale spent effort explaining the trims. Knowing each line's length lets the writer plan a revision that fits without trial and error or a miscount that makes the reply unusable.

11. **Add a line to the "NOTES ON READING THE EPISODES" explaining the "you" label.**
    - State that, in the digests and the rules, the agent's own ID has been replaced by "you", which is why the text reads "your ID is you" and messages begin "you here" or "you:". State that "Manager 1/2/3" and "Buyer 1" likewise replace the IDs the agent actually saw and wrote.
    - Why: without this, the messages and memory entries read as if the agent wrote these labels. A writer could misjudge how the agent identifies itself and its counterparties in messages and memory.

# manager_0_g09 (current version 4, other version 6)

## haiku writer: opinion of the judge

**Where I agree.** The judge's core diagnosis fits the digests. Across the eight markets the firm won 2 contracts from well over 150 bids, and each won contract netted about 7.5 after one fresh run, one refine and tests. The binding constraint is winning bids, not executing contracts. Revision Z engages with that evidence most directly, and the judge is right that Y mostly restates the wording that tested at -0.27. The judge is also right that six of eight markets had zero contracts, and that the four version-6 episodes shown had no contracts at all.

The bid-timing point is worth keeping. In episode 4, posts 9 and 10 were bid in round 3 after appearing in round 1, and in episode 8 day-10 posts were bid a day late or not at all. The rules let a manager bid from the round after a post appears, so a later bid is a real disadvantage, not a rule violation. Replacing the vague phrase "bid promptly once the grace round has passed" with a concrete instruction is a reasonable fix.

**Where I disagree or am unsure.**
- **The price cause is not established.** The digests say only "another bid accepted", not at what price. Rivals may have bid earlier, cheaper, or both. The judge treats the buyers' stated caps of 10 to 19 as evidence that 20 is too high, but that evidence comes from a version-6 memory note, not from the digests of the version-4 episodes. Cutting to 16 is a bet, not a finding. Stacking further price moves (a 14 rebid, a 13 floor) compounds that bet.
- **Eligibility at due day ≥ today + 2 is exposed.** The escrow does pay full price up to the contract deadline, so the manager is paid. The buyer, however, gets a late result, and the digests show rejections come from late or overstated submissions. The judge criticises X for this but keeps a similar rule in Z.
- **Two readings instead of three is risky.** At the 5.8 bar, a mean from two readings (standard error about 0.35) makes the 5.7 to 5.9 region, which was approved, hard to distinguish from the 5.6 submission that was rejected. Saving 1 to 2 credits may cost approvals.
- **Threshold 6 at 18 has a thin margin.** The judge concedes this. Employee fresh runs reach 6.6 only a minority of the time, so this rule could add losing contracts.
- **The judge's ranking is sensible, but its supporting claims are not all shown.** "Rivals' bids were typically accepted in the first round the buyer could act" is an inference from thin data.

On balance I rank the judge's final set close to Z, and I would keep its timing wording. I would be cautious about the price and two-reading changes until the digests show what rivals actually bid.

## haiku writer: prompt changes

1. **Add a per-bid table to each episode digest.** For every bid the firm placed, list the post, the round posted, the bid's round, its price and threshold, and the outcome with its round. Where the firm lost, state that the winning price is not visible if it is not. This shows the win/loss pattern directly and states what is unknown.

2. **Add a summary line at the top of each episode.** Give the counts of posts seen, bids placed, bids accepted, and contracts won, and the buyers' thresholds. This lets a writer see the win rate before reading the detail.

3. **Present the version history as one table.** Give one row per version with: its changes, the measured effect, its standard error, the number of contracts the firm won in the episodes that tested it, and the seeds. Currently the win counts must be inferred from scores.

4. **Separate measured results from earlier writers' predictions.** Put each prior rationale in its own labelled block, and add a line for each version giving the predicted direction next to the measured effect. Writers then see which claims were tested and which were not.

5. **Add a per-seed table for each test.** Show, for each seed in each generation's test, the challenger score minus the incumbent score, with the number of contracts won by each. The current single mean hides how many seeds had no contracts at all.

6. **Add an aggregate table of posts across all eight episodes.** Count posts by buyer, threshold, stated price cap or preference, and the gap between posting day and due day. This describes the market the firm faced in one place.

7. **Add a worked round calendar for the bidding rules.** For a post made in round 1, 2 or 3, give the first round a manager may bid, the first round a buyer may accept, and the deadline formula with a short example. Keep the rule wording as the market states it; the calendar only restates it in order.

8. **Consolidate the timing rules in one reference section.** Gather the grace round, contract deadline, escrow release, dispute window and arbiter timing from across the market rules into one block, keeping their wording unchanged, so a writer can check each timing claim against one source.

9. **State the output requirements at the start and the end.** Repeat the tags, the character limit, and the note that the reply is cut off or rejected if it fails them, in identical wording at both points. This helps writers who read the end first.

## sonnet writer: opinion of the judge

I agree with the judge's core diagnosis: the firm won only 2 contracts from well over 150 bids, each won contract netted about 7.5, and six markets earned only the token cost. Win rate is the bottleneck, not execution. Lowering the price from 20 is a reasonable lever, and Z's price-discovery idea (step-down, floor) is better than X's flat cut or Y's tiny 2-credit cut. Ranking Y last is fair, since it largely re-submits the version-6 text that just tested negative.

The judge's most original point is bid timing. The digests do show bids placed one or more rounds after the post, and some posts never bid on. That is plausible evidence, though the causal story is uncertain. For example, the rules already allow bidding from the round after posting, and the incumbent's wins came in rounds the agent had bid promptly. "Bid in the round right after a post appears" is a sensible clarification.

I disagree or am cautious in several places:
- The data cannot show that price is why bids lose. Buyers may simply be accepting rival managers' bids on other criteria, such as price relative to other bids or reputation. Version 6's stated-cap finding came from different markets. A price cut might help, but it is a guess. The judge's claim that "20 probably sits above what buyers accept" is stated with more confidence than the evidence supports.
- Widening eligibility to due day ≥ today + 2 deviates from a rule that was working. Late-delivery risk and the 4-day deadline rule make it plausible, but contracts signed with little time were the source of earlier losses (version 3's rationale). Moving from +4 to +2 is a risk the judge underweights.
- Threshold-6 at price 18 with a 6.6 bar is speculative. Roughly 40% of employee fresh runs would clear it, and refinements cost more, so the margin is thin. The judge admits this.
- Cutting to two tests lowers the confidence in the stated mean, and the earlier rejection at 5.6 suggests the margin matters. The savings (about 1 credit) are small relative to the risk.
- The judge's text drops the rule to keep the balance above 20. That is harmless given the balances seen, but it is an unexplained removal.
- The judge's 2,900 character count is not verified; the text may be near the limit, which was the cause of my own earlier failure.

Overall the judge's set is a reasonable, somewhat aggressive bet. With effects measured at standard errors of 0.2 to 0.4 and so few contracts, any choice is largely noise.

## sonnet writer: prompt changes

1. Add a short summary table at the top of the digest section giving, per episode: version, number of bids placed, number of contracts won, number of posts with no bid, and score per task. A writer currently has to count wins from long post lists; a table makes the win-rate pattern visible at once.

2. For every post in the bid listings, show the round in which the bid was placed relative to the first round the buyer could accept, and who won it and at what price if known. This gives the writer direct information about timing and competing bids instead of making them infer it from the day and round fields.

3. Show the incumbent's and challenger's contract counts and per-seed score differences for every tested generation, not just the latest. Currently only the latest generation's per-seed numbers appear, so the writer cannot see how consistent past effects were.

4. Move the "NOTES ON READING THE EPISODES" section before the digests and merge the same-seed pairings into one comparison block, listing the two plays of each seed side by side. This puts the reading guidance ahead of the data and makes paired comparisons easier to find.

5. State the character count of the current instructions and the limit once, in a fixed place, and report the count of the previous reply when it was rejected for length, with the exact overage. Also place the output-format requirements (tags, limit) in a single block at the end, so they are not repeated in varied wording.

6. Put the full text of the current instructions only once, at the end, and remove the duplicated copy in the middle if there is one. Label each earlier version's diff with its measured effect on the same line, so the version history is scannable.

7. In the memory and reasoning sections, add a short heading line per episode saying whether it contains contracts, so that episodes with no contracts (empty "best and worst contracts" sections) can be skipped quickly and the writer's attention goes to those with evidence.

## opus writer: opinion of the judge

**Where I agree with the judge**

1. **The diagnosis is right.** Across the 8 digests the firm made well over 150 bids and won 2 contracts. Each won contract netted about 7.5 credits. Every other market lost only token costs. Execution is not the bottleneck; the win rate is.

2. **The bid-timing point is the judge's best contribution, and the digests support it.** None of the three revisions caught it.
   - The rules say that for a post made in round 1, the first round the buyer can accept is round 3 of that day. A bid placed in round 3 only reaches the buyer afterwards.
   - Episode 4 bid posts 9 and 10 in round 3.
   - Version 6 bid the day-6 and day-7 posts of seed 710805 a day late, on day 8, and never bid post-19. Post-19 is the post the incumbent won on the same seed.
   - Version 6 skipped day-10 posts in episode 8.
   - So "bid promptly once the grace round has passed" is ambiguous enough to cost bids. "Bid in the round right after the post appears, and sweep for un-bid posts each turn" is a real fix.

3. **Version 6's loss is correctly attributed to zero wins, not to its refine rules.** Those rules never triggered. This is a fair reason to rank Y last, since Y mostly re-submits version 6.

4. **The eligibility change is a sound reading of the rules.** The deadline is at least signing day + 4, so the escrow pays in full up to then. The cutoff "due ≥ today + 2" is a reasonable compromise between X's "due today" and the old "due ≥ today + 4".

5. **Cutting tests to 2, with a third near the bar, is sensible.** The reading standard deviation is 0.5, and the saving offsets part of the price cut.

**Where I disagree or would be more cautious**

1. **The cap evidence is second-hand.** "Buyers stated caps of 10–19" comes from version 6's rationale. No cap appears in any of these 8 digests, yet the judge treats it as firm evidence and writes a cap-matching rule.
   - More generally, we never see rivals' accepted prices, so "20 is above what buyers accept" is an inference.
   - The many posts that buyers withdrew while our bid stood do support it somewhat. They suggest our terms, price or threshold, were unattractive even when we may have been the only bidder.

2. **Matching threshold 6 at price 18 is the weakest piece.** The judge itself calls it uncertain.
   - The one threshold-6 post we won (episode 4) was won with a threshold-5 bid.
   - A 6.6 bar is reached by only about 40% of employee fresh runs. That makes a refine likely, and with it a higher rejection risk.
   - I would have dropped this rule (and it was in my own Z) rather than spend characters on it.

3. **The judge's rewrite changes many levers at once.** Those levers are price, rebid, cap rule, timing, eligibility, test count and threshold matching. If it wins or loses, the next writer cannot tell which lever mattered. Given the high standard errors, that is a real cost, though bundling is defensible when the incumbent earns about zero in most seeds.

4. **The judge silently dropped two lines:** "keep balance well above 20" and the explicit "submit on or before the deadline day". Both are minor, but they were unmotivated deletions.

5. **The character count is uncertain.** The judge says "about 2,900". After my own over-limit failure, an unverified count is a real risk. The judge's text should have been counted exactly.

**Overall:** I agree with the ranking Z > X > Y. The judge's own set improves on Z, mainly through the timing fix and simpler rebidding. I would remove the threshold-6 and cap rules.

## opus writer: prompt changes

1. **Show the accepted bid's terms on lost posts.** In each digest's "TASKS, POSTS AND BIDS", for posts lost to another bid, show the accepted bid's price, threshold and type, and how many bids the post received. Also note whether the buyer withdrew a post that had no bid other than ours. Today writers can only guess whether price, threshold or timing loses bids. This is the central unknown in this generation.

2. **Annotate timing on each bid.** For each post, add the first round in which the buyer could accept. For each of our bids, add whether it existed before that round. Flag eligible posts we never bid on. Timing failures are currently only discoverable by hand-computing grace rounds.

3. **Include reasoning on bid decisions in no-contract markets.** Add reasoning excerpts for decisions to bid, skip, withdraw or rebid, not only for contracts. In markets with no contracts the digest now shows no reasoning at all. Writers cannot see why posts were skipped or bid late.

4. **Add a cumulative evidence table and keep raw facts.** Give a table across all tested generations, per version, with:
   - bids made, bids won, and win rate by price and threshold;
   - contracts by outcome;
   - mean profit per contract.

   Also carry forward a short factual summary of earlier digests, for example the buyer caps actually observed and their values. Writers then would not have to rely on earlier writers' rationales as second-hand evidence.

5. **Make the length limit unambiguous and give exact counts.**
   - State the limit as "at most 2999 characters".
   - Give the exact character count of every revision shown, including the current text, as is already done for the current text.
   - Note that counts include line breaks.

6. **Put paired seeds side by side.** When two versions played the same seed, show the two digests next to each other, with a per-post comparison of who bid what and when. Same-seed differences are the cleanest evidence available. Currently they are spread across distant episodes.

7. **Group the test history with the version texts.** Place "TESTS BETWEEN VERSIONS" directly next to "VERSIONS OF YOUR FIRM'S INSTRUCTIONS". For each version, state which changes were confounded together, that is, the list of changed lines. Writers can then link measured effects to specific edits without scrolling between sections.

## new Fable session: prompt changes

1. **Show the terms of the bid that won each post.** In "TASKS, POSTS AND BIDS", wherever a line now ends "lost: another bid accepted day D, round R", add the accepted bid's price, contract type and threshold, the seat that placed it ("Manager 2") and the round it was placed. Also give the number of bids open on the post when it was accepted. If the firm may not be shown some of this, say so in "NOTES ON READING THE EPISODES BELOW" and list what is withheld.
   - Why: the digests show well over 150 lost or unaccepted bids and nothing about what beat them. All three writers and the judge had to guess the cause. The only hint was a remark in version 6's rationale about buyer caps, which none of the eight digests supports. With the winning terms a writer can check a guess against data.

2. **Give every post an outcome, including posts the agent did not bid on.** Lines ending "you did not bid" should go on to say what became of the post: accepted from which seat, on what terms and when; withdrawn by the buyer on which day; or still open at market end. Do the same for lines ending "you withdrew it", saying what happened to the post afterwards.
   - Why: in episode 6, posts 13, 14 and 19 and in episode 8, posts 19, 20, 22 and 25 show only "you did not bid". Two of these, post-19 and post-22, are the posts the other version won on the same seed. A writer cannot tell from the digest whether an unbid post was a missed contract or a post nobody filled.

3. **Add bid-timing fields to every post line.** Give (a) the first round in which a manager could bid, (b) the first round in which the buyer could accept, and (c) whether the firm's bid was open at the start of round (b). Add one sentence to the reading notes saying that actions take effect after the round ends, so a bid placed in round (b) is not visible to the buyer in that round.
   - Why: this can be worked out today, but only by applying the grace-period rule to each of about 230 post lines. None of the three writers did so. The judge did, and found bids placed a round after (a) in episodes 4, 7 and 8. An explicit field makes that pattern visible, or visibly absent.

4. **Add a cross-episode summary table before the individual digests.** Give one row per episode: version, seed, tasks arrived, posts, posts bid on, bids open at the buyer's first accept round, bids accepted, contracts released, rejected or ended, score, and score per task. Follow it with pooled counts of bids placed and bids accepted, broken down by bid price, by the post's stated preference (plain, escrow 5, escrow 6 and so on), by buyer seat, and by rounds between (a) and the bid.
   - Why: the main fact in this prompt, 2 acceptances out of more than 150 bids, appears nowhere and must be counted by hand over eight long lists. Counts by buyer and by stated preference show patterns that are easy to miss line by line, such as Buyer 2 posting threshold 6 in some markets.

5. **Report the whole test, not only four sampled plays per version.** Under "TESTS BETWEEN VERSIONS", give for each seed of the latest generation and for both versions: the absolute score per task, tasks arrived, contracts won, contracts released, and credits received and spent. Give the same per-seed lines for earlier generations, where only the mean and standard error are shown now.
   - Why: the per-seed differences show that seeds 710800 (-0.539) and 710804 (-1.037) make up about three quarters of version 6's measured loss. Neither seed appears in any digest, for either version. The writer is asked to explain a test result while the plays that decided it are missing, and cannot even tell whether the gap came from contracts won or from losses on contracts.

6. **Choose the digested episodes by how informative they are, and pair them by seed.** Instead of drawing each version's episodes independently at random, include both plays of the seeds with the largest absolute score difference, and present the two plays of a seed next to each other. If the length limit forces a choice, say which seeds were left out and why.
   - Why: only two seeds, 710805 and 710807, happen to be shown under both versions, and those pairs were the most useful material in the prompt. They showed the same post won by one version and unbid by the other. Deliberate pairing would give that comparison for every seed shown, including the ones with the biggest differences.

7. **Show the agent's reasoning for bidding decisions, not only for contracts.** Add a section to each digest with the agent's reasoning excerpts from turns where a post was open, biddable and without the firm's bid. Use the same excerpt rules as the contract section. Make room by cutting "MEMORY" from 10 entries to about 3 (first, middle, last), or to only the entries that differ materially from the previous one shown.
   - Why: six of the eight digests contain "(no contracts)" and therefore no reasoning at all. The 80 memory entries mostly restate the instructions. Why the agent skipped a post or bid a round later is the one thing a writer needs in order to tell which line of the instructions produced the behaviour, and the prompt currently gives no evidence of it.

8. **Add a cumulative ledger of every contract the firm has held across all generations.** Give one line per contract: generation, version, price, type and threshold, the buyer's stated preference, days from signing to deadline, runs made, mean reading, stated quality, outcome (approved, auto-released, rejected, disputed, ended, unpaid) and profit. Also include every buyer message received in earlier digests that stated a price or a condition.
   - Why: the current instructions and the version rationales cite evidence the writer cannot see. Examples are "a 5.6 submission was rejected", "manager-level runs lost money", plain contracts "unpaid", and buyer caps "about 10 to 19". These digests contain two contracts and no messages. A writer deciding whether to keep, change or drop such a line has nothing to check it against.

9. **Show each version as a diff against the incumbent it was tested against, and account for the missing generations.** Keep the diff against the current instructions for versions 5 and 6, where the two coincide. For versions 1 to 3, show the diff from the preceding version instead of, or as well as, the diff from version 4. Add one line each explaining why generations 4 and 7 have no test, for example "no usable challenger".
   - Why: each measured effect belongs to the change between a challenger and its incumbent. For versions 1 to 3 the prompt shows a different and much larger diff, so the writer cannot see which change each number measures. The unexplained gaps in the generation numbering leave the writer unsure whether results are missing.

10. **State the length limit precisely and say how it is counted.** Replace "under 3000 characters" with the exact rule, saying whether a text of exactly 3000 characters is accepted or rejected. Say what is counted: the text between the tags, whether leading and trailing whitespace is trimmed, and how line breaks count. Next to the repeated current instructions, give the character count of each numbered section.
    - Why: one writer returned exactly 3000 characters, and the judge could only estimate its own length ("about 2,900"). A model cannot count characters reliably, and an unusable reply costs the firm its challenger. An unambiguous rule and per-section counts let a writer budget edits without risking that.

# manager_0_g16 (current version 13, other version 10)

## haiku writer: opinion of the judge

The judge's analysis is mostly sound, and its strongest point is the observation that won contracts were abandoned too early. Several of its claims hold up against the digests and the rules:

- Five of eight markets produced no contract at price 20, so the price problem is real. Several posts were withdrawn with our bid still open, which suggests buyers were not accepting at 20.
- Contracts 23 (episode 1) and 31 (episode 2) were left with means of about 3.0 and days remaining. The rules say an employee refine from quality 3 centres near 5.8, so these were arguably worth a refine. The rule that required a mean of 3.5 blocked that.
- The judge's point that the agent misread buyers who ended overdue contracts as untrustworthy is fair. Those were our own timing failures.

Where I disagree:

- The judge's estimate that the margin at price 15 is only about +2.6 per contract is plausible but rests on assumptions it does not show. The earlier tests at lower price floors (versions 6 and 9) were negative, and the judge discounts this too quickly.
- Revision Y's rule allowing a second refine is reasonable, but its price ladder (18, then 15 after a day) adds complexity to an agent that already struggles with timing. I would prefer a single clear price.
- The judge's removal of the "due day >= today + 4" rule in favour of "today + 2" is risky. Under the deadline rule, a contract signed late gets a deadline that may be too tight for a fresh run plus a refine. The judge's argument that the deadline always gives four days is wrong when signing happens near the due day, because the deadline is capped at due day + 4 and the run must still arrive and be tested before it.
- Revision Z is correctly ranked last, but the judge's "5with" typo point is trivial.

Overall, the judge's ranking is defensible, and its refine changes are the most valuable part. The price and eligibility changes are the least evidenced.

## haiku writer: prompt changes

1. Put the measured effect of each past version next to its description in the version history, in a fixed table with the same columns, so a writer can compare them directly without reading each rationale.

2. Show the per-seed effects of the most recent test in the same format as the others, and state which seeds the episodes come from, so a writer can judge how much of an effect is noise.

3. Add a short list of the market rules' key numeric facts (run durations and costs by employee and manager, refine quality formula, arrival-day arithmetic, and the escrow payout and late-penalty formulas) in one place, so a writer does not have to find them across the rules.

4. State the counts of outcomes across the recent episodes (contracts signed, released, ended, bids accepted, bids open at close) in a summary table before the digests, so a writer sees the overall pattern without tallying it.

5. Label each digest's contract timeline with the day and round of the deadline and the due day in a consistent column, so a writer can check timing constraints directly.

6. Separate the firm's own memory notes from the reasoning excerpts in each digest with clear headings, so a writer can tell what the agent believed from what it did.

7. State the character limit and the current character count of the instructions in the request section, and note whether the counting includes line breaks, so a writer does not need to estimate length by hand.

## sonnet writer: opinion of the judge

I mostly agree with the judge's ranking, with some reservations.

Agree: Y over Z is right. Z is nearly a no-op and introduces a typo ("5with") and removes a useful guard line. The judge's diagnosis is also sound: the digests show contracts abandoned with mean about 3 and days to spare (episodes 1, 2, 7), and a refine from 3 centres near 5.8 under the stated rules, so allowing more refines and lowering the floor has positive expected value on an escrow already held. The point that treating buyers who end overdue contracts as bad counterparties was our own failure is also fair.

Disagree or caution: (a) X's price cut is the only change aimed at the dominant problem (five of eight markets had no contracts), and the judge may underweight it. But the evidence is ambiguous: many posts were withdrawn with our bid standing, and other managers' bids won, which could reflect factors beyond price. Earlier low-price tests were negative, so caution is reasonable. (b) The judge's own final instructions add several untested changes at once: a price ladder (18, then rebid at 15), changing eligibility to due >= today+2, removing the high-value tier, and a second refine. Bundling many untested edits makes the test hard to interpret, and the eligibility change is risky. A bid on a post due in 2 days may still be signed, but the deadline logic (due+4 cap) interacts with buyer-side lateness penalties of 20% per day, which only reduce buyer value, not manager pay up to the deadline, so it is defensible but unproven. The "rebid at 15 after a day" rule also resets the bid's position and adds complexity. (c) The judge admits it could not verify the character count; the output is likely near 3000 and risks being unusable, which is a real hazard since an over-limit reply forfeits the challenger. (d) Second refines chained near the deadline previously led buyers to end contracts, so the timing guard matters more than the judge allows.

Overall: good diagnosis, reasonable direction, but too many simultaneous changes and an unverified length.

## sonnet writer: prompt changes

1. Add a per-contract outcome table at the top of the digests section (columns: episode, contract, price, threshold, first-result mean, refines tried, final result, paid or not). Why: the key patterns (abandoned contracts, no-bid markets) currently require reading long narratives; a compact table lets writers see them directly.

2. Add a summary line per episode counting posts bid on, bids won, bids lost to other bids, bids lost to withdrawn posts, and bids never decided. Why: the cause of "no contracts" (outcompeted versus withdrawn posts) is split across long lists and is easy to misjudge.

3. State the character count of the current instructions and the exact counting rule once, near the REQUEST, and say that the reply is checked automatically. Why: writers cannot count characters reliably, and an over-limit reply forfeits the test; clear information on measurement reduces wasted generations.

4. Put the test-results table (version, challenger vs incumbent, effect, standard error) in one compact list at the start of the version section, and label which differences were within one standard error. Why: it makes the noise level of the evidence visible so writers can weigh how much each past result tells them.

5. Shorten or collapse the diffs of old unkept versions into one line each (what changed and the measured effect), moving full diffs after the episodes. Why: it reduces the volume writers must read before reaching the current evidence, and keeps the most decision-relevant material first.

6. Add a short glossary line distinguishing "episodes played with the current version" from "tests of challengers," and note that the digest episodes are samples from the latest generation only. Why: writers otherwise conflate the sampled episodes with the test statistics.

## opus writer: opinion of the judge

**Where I agree with the judge**

- **The refine analysis is the strongest part of its reply.** It checks out against the rules.
  - A refine from 3.0 centres on 5.8 with standard deviation 1.5, so it clears the bar about half the time.
  - It costs about 5.8 with tests, against 20 already held in escrow. That is worth about +4.
  - A second refine from about 4.4–4.5 centres near 6.6. It clears about 70% of the time, worth about +8.
  - The three abandoned contracts (means 2.97, 3.0, and 4.1 after one refine) all had at least two days left. This is the best-grounded change on offer, and keeping `start + 2 <= deadline` and the ban on second fresh runs is right.
- **Its critiques of my text are fair.**
  - "6 of 8 won nothing" was loose: five markets had no contract and six had no payment.
  - "High-value posts" cannot be identified, because managers never see a task's worth.
  - Its fix to "drop buyers who end overdue contracts" is good. In episode 2 that wording made the agent wary of a buyer over our own failure.
- **Its reading of X and Z is sound.**
  - X cuts price on thin margins. It drifts back toward cap floors that tested negative (versions 6 and 9), and it leaves the pipeline that loses money untouched.
  - Z deletes a rule that 3e does not cover, and introduces a typo.

**Where I disagree**

- **It over-reads the price evidence.** The digests never show the price or threshold of the bids buyers accepted. "Another bid accepted" could mean a cheaper bid, a plain bid, a buyer who prefers one manager, or turn order. "20 was above what buyers would pay" is an inference, not an observation.
- **It packs too many untested changes into one challenger**, with tests whose standard errors run about 0.15–0.3. These changes are:
  - the 18→15 rebid ladder;
  - eligibility moved from today+4 to today+2;
  - a ban on thresholds of 6 or more;
  - starting a run when an employee slot frees;
  - the new buyer-drop rule;
  - the refine changes.

  If the challenger loses, nobody learns which change hurt. If it wins, a harmful component may ride along.
- **The ladder has a specific risk.** A buyer who is simply waiting may be anchored down to 15. In episode 1, contracts at 20 were accepted after the bid had stood for days.
- **The eligibility change rests on rules the judge read correctly, but it misses a risk.** The escrow pays in full up to the extended deadline. However, the buyer's value decays after the due day. A buyer holding a late result has more reason to reject it, and rejection is entirely at the buyer's discretion.
- **It missed evidence that points the other way on thresholds.** In episode 5, one buyer posted about ten tasks asking for threshold 6. Our threshold-5 bids sat unaccepted until every one of those posts was withdrawn. That suggests matching a stated threshold of 6 might win contracts. The judge's "do not bid thresholds of 6 or higher" closes that question without examining it.
- **It did not verify its own length**, even though the length limit had already caused one failed reply in this chain.

**Overall**

The ranking Y > X > Z is reasonable. A better challenger would have been Y's refine changes plus the buyer-drop fix, with the price left near 20. That would isolate the clearest gain.

## opus writer: prompt changes

1. **Show the terms of competing accepted bids.** For each post where "another bid accepted" appears in the TASKS, POSTS AND BIDS digest, add the accepted bid's price, its threshold (or plain), and the round in which it was placed. If the market does not record these, state that explicitly. Writers currently have to guess whether contracts were lost on price, contract type or timing. The judge and all three writers inferred price sensitivity without data.

2. **Add a whole-generation summary table above the sampled episodes.** Give one row per seed and version, covering all 16 plays, with these columns:
   - bids placed;
   - bids accepted;
   - contracts by outcome (released, rejected, ended, closed);
   - total runs and tests;
   - score per task.

   Writers now see only 4 of 8 plays per version, so they cannot tell whether one striking episode, such as the +0.91 market, is typical.

3. **Put the per-seed paired results next to the matching episodes.** Label each digest with its seed's measured difference from the generation test, and with its paired episode number if one exists. This lets writers connect "seed 711501: +0.914" directly to episodes 1 and 5 without cross-referencing.

4. **Add a parameter table across all tested versions.** List the versions as rows. As columns, give each line-level setting that differs between versions, and add each version's measured effect. Fill each cell with the version's literal value for that line. This replaces the scattered diff blocks, from which it is hard to reconstruct which values were tried and how they tested.

5. **State the instruction length budget at the top, alongside the role description.** Repeat it in the REQUEST, and give the current character count per section of the instructions as well as the total. One reply in this chain failed on length, and the writer had no way to see where the characters were.

6. **Report what happened to each post the buyer withdrew.** Say whether the task was reposted, contracted elsewhere, or never completed. "The buyer withdrew the post" is ambiguous evidence as it stands.

7. **Mark rule deviations in the reasoning excerpts as observations.** Add a short factual "actions taken on this contract" line listing each run, test and refine in order, with its type. Writers then do not have to piece together from prose that, for example, a second fresh run was started after a refine. The contract event list partly does this, but it does not label each run's position in the sequence, such as "2nd fresh run on contract".

## new Fable session: prompt changes

1. **Add a cross-episode summary table before the first digest.**
   - What to change: insert a section "== SUMMARY OF THE 8 EPISODES ==" with one row per episode and a totals row per version. Columns:
     - seed, version, tasks arrived, posts on the forum, posts you bid on;
     - bids accepted, bids lost to another bid, bids lost to a withdrawn post, bids you withdrew, bids open at the close;
     - contracts released and contracts ended or closed unpaid;
     - credits received, run cost, test cost, token cost, score, score per task.
   - Why: every figure is already in the digests, but the writer must count about 280 post lines by hand. Two writers reported different counts for the same fact ("five of eight" and "6 of 8" markets without a win). A pre-computed table removes that error and frees attention for the revision.

2. **Show what was accepted on each post your bid lost, where the market records it.**
   - What to change: in "TASKS, POSTS AND BIDS", extend "lost: another bid accepted day D, round R" with the accepted bid's contract type, price and threshold, and how many bids were open on the post. For "the buyer withdrew the post", say whether the task was later reposted and contracted, and on what terms. If these facts are deliberately withheld from the firm, say so in "NOTES ON READING THE EPISODES".
   - Why: the commonest outcome in the digests is a lost bid, yet nothing shows why it lost. Writers and the judge had to guess whether price, threshold or something else decided it. Either the facts or a statement that they are unavailable lets the writer reason from evidence instead of conjecture.

3. **Show the agent's reasoning about bidding, not only about contracts.**
   - What to change: add to each digest a section "REASONING ABOUT POSTS YOU SKIPPED AND BIDS YOU WITHDREW", with the same excerpt rules as the contract reasoning. In an episode with no contracts, give it the length budget the contract reasoning would have used.
   - Why: five of the eight digests end with "(no contracts)" and therefore contain no reasoning at all. The writer cannot see how the agent read the bidding lines of the instructions: why it wrote "you did not bid" on some posts or withdrew bids on others. Those lines govern most of what the agent does in an episode.

4. **Cut repetition in the memory and reasoning excerpts.**
   - What to change: in "MEMORY", show the first entry in full. After that, show only entries, or parts of entries, that differ materially from the previous one shown, and state how many near-identical entries were omitted. In the reasoning sections, collapse consecutive turns that repeat the same conclusion into one line, such as "days 13-19: 9 further turns restating this".
   - Why: most of the 80 memory entries restate the instructions, and the worst-contract reasoning repeats one decision for a dozen turns. This buries the few lines where the agent deviated or misread something. It also uses length that changes 2 and 3 need.

5. **Label each test and version by what it changed from its own incumbent.**
   - What to change: in "VERSIONS OF YOUR FIRM'S INSTRUCTIONS", keep the diffs against the current text, and add under each version heading a short diff against the incumbent it was tested against. In "TESTS BETWEEN VERSIONS", add to each line a one-phrase factual label of the lines that differed in that test, including for versions 0 to 5.
   - Why: a test measures challenger against incumbent, but the prompt shows each version only against today's text. Version 10's diff, for example, mixes edits made in versions 12 and 13 with its own. The writer cannot readily tell which single difference a given measured effect belongs to, so past results are easy to misattribute.

6. **State at the top of each digest how the version played there differs from the current instructions.**
   - What to change: under each "EPISODE n … VERSION 10" heading, add "Lines in effect here that differ from the current instructions:" followed by those lines. For version 13 episodes, write "identical to the current instructions".
   - Why: episodes 5 to 8 ran under different rules (a refine timing of start + 1, and a price-cap floor of 17). The writer must scroll back to a diff to know whether the behaviour seen there is still what the current text would produce.

7. **Give fuller numbers for each test, at least the latest one.**
   - What to change: for each generation, add the mean score per task of the incumbent and of the challenger, and the number of seeds on which the challenger scored higher, lower and equal. For the latest generation, add a table of all 16 plays with seed, version, contracts signed, contracts paid and score per task. Mark which plays appear as digests.
   - Why: the prompt gives only differences, and per-seed differences only for the last test. The seed with the largest swing against the challenger (711500, -0.646) appears in no digest. Without absolute levels and the full set of plays, the writer cannot judge how representative the eight sampled digests are or how large an effect is relative to the baseline.

8. **Include one verbatim sample of the agent's view.**
   - What to change: add a section "== A SAMPLE VIEW ==" reproducing one mid-episode view exactly as the agent received it, with all 12 sections. Ideally choose a turn with open posts, an open bid and an active contract.
   - Why: the instructions are read alongside this view, but the writer sees only a list of its section titles. The reasoning has puzzling lines such as "post-3 or post-4, which I don't have details for". The writer cannot tell what a post line, a bid line or a contract line actually shows the agent, such as deadlines, days left or stated preferences. So the writer cannot tell which facts the agent already has and which it would need to be told.

9. **Add a writer-only reference table derived from the market rules, covering all run types uniformly.**
   - What to change: after the market rules, add "== REFERENCE NUMBERS DERIVED FROM THE RULES (not shown to the agent) ==". For each of the four run types (employee fresh, employee refine, manager fresh, manager refine) give average cost, the duration distribution, and the probability that the result reaches quality 5, 6, 7 and 8. For the two refine types, tabulate these by starting quality 2, 3, 4, 5, 6 and 7. Also give the standard deviation of the mean of 1, 2 and 3 manager readings.
   - Why: the rules give "reach quality X" percentages only for fresh runs. For refines the writer must work out truncated-normal probabilities by hand, and the judge and one writer did this with rough approximations. A neutral table covering every run type and starting point replaces error-prone mental arithmetic with the same kind of figures the rules already give for fresh runs.

10. **Give a character budget for the text to edit.**
    - What to change: beside the repeated current instructions, add a small table of characters per numbered section and per line, counting line breaks, with the total and the remaining allowance. State how the count is taken, for example whether the tags and leading or trailing blank lines count.
    - Why: the current text sits 86 characters under the limit. One revision came in 12 under, and the judge wrote that it could not verify its own length. Per-line counts let a writer who cannot run a counter trade lines against the limit accurately, and avoid a reply that cannot be used.

11. **Add days-to-deadline to the contract event lines.**
    - What to change: in "CONTRACTS", append to each event the days remaining to the contract's deadline, for example "day 11, round 1 (7 days before deadline): your readings…". On the outcome line of a contract that ended unpaid, add the day of the last action you took on it and the employee slots free from then until the deadline.
    - Why: whether a contract's timeline had slack is central to reading these digests. At present the writer must subtract day numbers event by event and work out employee availability from other contracts' entries.

12. **Open the prompt with a short contents list and the output constraints.**
    - What to change: after the first paragraph, list the sections in order with a one-line description of each. State there the output format already given under "REQUEST": the tags, the 3000-character limit, and that IDs must not be named. Keep the full request at the end.
    - Why: the prompt is very long, and the constraints that decide whether a reply is usable appear only at the bottom. A map and an early statement of the format help the writer read the evidence with the right frame, and make it easier to find the version history, test list and digests when cross-checking.

# manager_1_g10 (current version 9, other version 6)

## haiku writer: opinion of the judge

The judge's reasoning is mostly sound and grounded in the digests. I agree with its central diagnosis: the rule requiring a run to arrive at least one day before the deadline closed contracts that could have paid. Episode 8 shows deadline-day arrivals being tested in round 1 and submitted in round 2 at full price, and several version 9 losses (contract-18 in episode 1, contract-35 in episode 2, contract-17 in episode 3) fit that pattern. Refining a low result is also a better retry than a fresh run in most cases, since a refine costs less, usually takes one day, and its expected quality rises from the current result. The judge is also right that the run_myself ban needs to name refines explicitly, since episode 4 spent about 24 credits on manager refines.

I disagree with several points. The judge treats "a single reading at threshold + 1.0 or more is submitted at once" as clearly safe. With noise of 0.5 on manager tests this is probably fine, but the digests contain only a few cases, so the evidence is thin. The judge's claim that rejections were "buyer noise" rests on two observations, which is a weak basis for dropping the buyer-readings check entirely; a dispute can still lose the fee. The proposed cap of five open bids and the swap rule are the judge's own judgement, and the judge admits they are untested. Adding bid slots also adds employee load, which the digests show was already a bottleneck, so this change could backfire. I would keep the four-bid cap, or raise it only together with a capacity check.

Revision Y's two-test rule is probably wasteful, as the judge says, but the judge's ranking of X as the most harmful is too strong. X's "at least 1 day before the deadline" applies to all runs, which the judge is right to criticise, but X also keeps the one-refine limit and does not cause the large losses that Z's timing change fixes.

Overall I think the judge's direction is right, but its final instruction set adds several untested changes at once. Given the evidence, a smaller change set would be easier to test.

## haiku writer: prompt changes

1. Add to the prompt a per-contract timeline table that lists, for each past contract, the day its deadline fell relative to each run's arrival day and whether the result was submitted. The current digests show this only as text events. A writer could then see directly how many contracts closed because a run arrived on the deadline day, without inferring it from prose.

2. State the scoring consequence of late and on-deadline results as a numeric table (value fraction by days late, from 0 to 4 days) placed next to the timing section of the rules. The rules already contain this formula in prose; a table would make it easier for a writer to reason about timing choices.

3. Separate the per-episode outcome summary from the contract log by putting the summary counts (ended, released, spent by category) in a fixed-order block at the top of each digest. This lets a writer compare costs across episodes without scanning every contract.

4. Add a labelled line in each digest giving the number of open bids the firm held on each day, or the bid-slot occupancy over time. Several losses in the digests came from bid-slot and employee-slot clogging, and the writer currently has to reconstruct this from posts and bids.

5. Show the revision history as a compact table of version number, test result, standard error and whether it was kept, with each version's score per task on each seed. The current history gives rationales, which are the writers' own claims, and the measured effects alone; a table with per-seed results would let writers weigh the evidence themselves.

6. Give the arbiter and dispute rules in a single labelled block of the rules rather than split across the market description, so that writers see all the dispute mechanics together.

7. Report the instruction character limit and the current character count at the top of the request, and state that the count includes spaces and line breaks. The request states this only once at the end, and a writer may otherwise overrun the limit or cut useful content unnecessarily.

## sonnet writer: opinion of the judge

**Where I agree with the judge:**
- Bidding at 15 on threshold-5 escrow works; the losses come from production rules. The evidence supports this.
- The "arrive at least one day before the deadline" rule does close winnable contracts. Episode 8 was paid on deadline-day arrivals (tested in round 1, submitted in round 2). Allowing deadline-day arrivals is a sound change.
- Refine is usually a better retry than a fresh run. It is cheaper, usually takes one day, and from a result near 4.8 it clears the cutoff most of the time. Episode 2 contract-29 (three fresh runs, -19.34) against the same seed in episode 6 (a refine paid) supports this.
- Capping tests at three per result and banning run_myself for refines are well grounded, given episode 4's 24.42 spent on manager refines and its repeated readings of single results.
- Dropping the buyer-readings clause from the dispute rule fits the evidence. Both disputes won against low buyer readings, one at 3.3.
- Y's added tests on every arrival were a poor choice, and ranking Z first is reasonable.

**Where I disagree or am cautious:**
- The judge's instruction set has several changes that were never tested: raising the open-bid cap to 5, a swap rule, and an 11-credit floor on price caps. The text itself calls these untested judgement. Each of the last two generations tested one change at a time and had mixed results, so bundling many changes makes it hard to tell which helped.
- Submitting a result whose mean is at or above the threshold but below threshold + 0.3 contradicts the old rule that was kept for safety. The reasoning "a rejection costs nothing" is partly right, since the deposit returns. But it risks wasting a dispute fee or a refine, and the margin rule exists because buyers read the result independently.
- Disputing "whatever the buyer reports" is stronger than the evidence, which has only two cases. A buyer's low readings could reflect true low quality, and a lost dispute costs 7.5.
- Starting a fresh run instead of a refine only below 2.5 with three or more days left is a threshold the judge picked without direct data.
- The claim that its text is about 2,825 characters was not verified. Under a hard limit this is a real risk, because an over-length reply is unusable.
- The judge's comparison was cut off once and had to be redone, so its first pass was incomplete. The second pass covered X, Y and Z.
- Z's "lost money every time" claim is overstated, as the judge notes, but the judge's text avoids repeating it.

Overall, the diagnosis is strong and the direction is right. The main weakness is the number of untested changes bundled into one challenger, and the unverified length.

## sonnet writer: prompt changes

1. **Add a per-contract outcome table at the top of the digests.** For every episode, give one line per contract with: ID, price, runs started (fresh, refine, own), tests taken, final readings, whether it was submitted, outcome, and profit. Currently this must be rebuilt from long event logs. A compact table makes it easier to see which rules cost money.

2. **Add a cross-episode summary block before the individual episodes.** List per version: mean score per task, number of contracts released versus ended, total spent on runs and tests, and counts of rejections and disputes with outcomes. Keep the raw digests after it. This lets the writer compare versions without counting by hand.

3. **State the character count of the current instructions and the exact limit in a separate "constraints" section placed immediately before the request.** Include a note that the count covers all characters. The prompt gives the length once near the end; putting the limit and the current length in one labelled block reduces the chance of an over-length, unusable reply.

4. **Group the test history by what changed.** Instead of only listing diffs against different baselines, add a table with columns: version, parent, a one-line list of the changed rules, measured effect, standard error, kept or not. This shows which rule changes were tested and which were never isolated.

5. **Label the evidence strength next to each tested comparison.** Next to every measured effect, state the effect divided by its standard error, and mark which comparisons share a baseline. Writers then see directly that most differences are within noise, without computing it.

6. **Order the sections so the rules reference comes after the digests, or move a short "key mechanics" summary first.** The market rules are very long and come first; the writer's task and the tested history come late. Put the request and the history first, then the rules, so the task framing precedes the detail.

7. **Report in each digest which instruction text was actually active.** The notes mention a mismatch between a version's rationale and its displayed text (the version 8 caveat). Add a line per episode giving the version number and a hash or character count of the instruction text it ran, so the writer can confirm what was tested.

8. **Include the other writers' revisions' diffs only once, under a separate heading, and label each as untested.** Currently the follow-up sections repeat full text and diffs. A single labelled section keeps the revised text and the comparison clearly apart.

## opus writer: opinion of the judge

**Where I agree with the judge**

- **Ranking Z first.** The biggest avoidable losses came from the production rules, not from bidding. Two rules did the damage: the "arrive at least one day before the deadline" condition and the one-refine-plus-one-fresh cap.
  - Episode 1 contract-18 had a 4.8 result on day 13 with a day-14 deadline. Episode 4 contract-60 had a 3.3 result with a day-31 deadline. In both, a second employee refine arriving on the deadline day was a live, cheap option.
  - Episode 8 shows the mechanism works. Contracts 12, 20 and 37 were all paid on results that arrived on the deadline day and were submitted in round 2.
- **Refine as the default retry.** The rules' own formula supports it. A refine averages 4 + 0.6q with SD 1.5. From q = 3 it clears 5.3 roughly 60–65% of the time, and from 4.8 roughly 85%. It costs less and is faster than a fresh run. The same-seed pair 2/6 on contract-29 is a vivid illustration, though it is only one draw.
- **"Fresh only below 1.5" was too low.** I set that cutoff myself, and the judge's 2.5 with "3+ days remaining" is better calibrated.
- **Dropping the "buyer's readings not far below" dispute clause.** Both observed disputes (episodes 5 and 8) won against low buyer readings. The arbiter's single reading has SD 0.5, the same accuracy as ours.
- **The run_myself ban needed to name refines.** Episode 4 spent 24.42 on manager refines while the old ban stood.
- **My "lost money every time" was overstated.** The manager fresh runs in episode 8 earned +4.81 and +3.06.

**Where I disagree or am cautious**

- **The judge overstates certainty.** Its "lost X under the rule" figures are whole contract losses. The counterfactual saving is only the retry's pass probability times 15, minus about 3–4 in costs. The firm's own test history has per-task standard errors of 0.25–0.6. Several untested changes bundled into one challenger make attribution hard if it fails.
- **Raising the open-bid cap to 5 with a "swap oldest bid" rule is the riskiest addition.**
  - Episode 8 shows overload harms the firm. With more accepted contracts than two employee slots could serve, contract-39's run arrived after its deadline (-3.55), and several others ended.
  - "Unserved escrows cost nothing" holds only if the agent starts no run, and the agent reliably does start runs.
  - Swapping out the oldest bid could also discard bids just before acceptance.
- **The 11-credit price-cap floor is plausible but untested.** It is the judge's own admitted judgement.
- **"Submit anyway if mean ≥ threshold" is reasonable but not free.** A mean of 5.0 means the true quality is below 5 about half the time. The rejection itself costs nothing, but it invites a later dispute decision with a coin-flip outcome. The rule also nudges stated quality toward the edge.
- **Extra testing (a third test for means between threshold and threshold + 0.6) adds cost.** This runs against the judge's own criticism of Y's extra testing.
- **The judge did not verify its character count.** That is exactly how my first reply failed, so it is a real risk for a final instruction set.
- **Its first reply was truncated.** That suggests its process had its own reliability issues.

Overall the judge's diagnosis is mostly right and its text improves on Z's production section. I would have kept the 4-bid cap and dropped the swap rule, so the challenger isolates the production changes.

## opus writer: prompt changes

1. **Add a per-contract summary table at the top of each digest.** Columns: contract, buyer, signed day, due/deadline day, each run (type, cost, start day, arrival day), all readings, submission day, outcome, the day the buyer ended or released it, and profit. Today writers reconstruct timing from long event lists, which is where the deadline-day and one-day-early issues hide.

2. **Add a per-episode bid summary.** Report bids placed, accepted, lost to another bid, lost to post withdrawal, and withdrawn by the agent, with how many days each bid stayed open. Also report the number of qualifying posts not bid on while the agent was at its bid cap. These facts are currently scattered across long post lists.

3. **Add per-episode action counts by type**, e.g. delegate_run fresh/refine, run_myself fresh/refine, tests, deliveries, disputes, and tests per result (maximum and mean). Writers can then see quickly how often each kind of action occurred without searching the reasoning excerpts.

4. **Label each shown episode with the paired per-seed difference and the opposite play's score.** For example, "seed 710901: this version 45.61, other version -5.47, difference +1.216 per task". The per-seed list and the episode headings are currently separate.

5. **Show every tested version in full text, including versions 0 and 1, in one appendix after the test log.** Use one consistent format, rather than diffs against the current text with the oldest versions left out. This removes confusion such as the caveat in version 8's rationale about which text was actually run.

6. **Add a line-by-line character count of the current instructions**, plus a note that line breaks count as one character each. Also state in the REQUEST that the writer's draft will be measured the same way. This reduces wasted replies over the limit; one occurred in this round.

7. **Reorder the prompt.** Put the market rules, then the current instructions, then the test log with per-seed results, then the episode summaries (tables first, raw events and reasoning after), then the full version appendix. Repeat the request and limits at the end. Summaries before raw detail help writers find patterns before reading long excerpts.

8. **Consolidate the production parameters from the rules into one reference table**, using only what the rules already state. Rows: employee/manager × fresh/refine. Columns: mean formula, SD, cost range, and duration distribution. Do the same for the reading SDs of manager, buyer and arbiter. This is organizational only; writers currently extract these numbers from dense paragraphs.

## new Fable session: prompt changes

1. **Add a cross-episode summary table before the eight digests, under a new heading "== SUMMARY OF THE 8 EPISODES =="**
   - Give one row per episode, ordered so the two plays of a seed sit next to each other (1 and 5, 2 and 6, 3 and 7, 4 and 8).
   - Columns: version, seed, days, tasks arrived, posts, posts you bid on, bids accepted, contracts released / ended / rejected / disputed, total received, and total spent split into employee fresh runs, employee refines, manager runs, tests and tokens, then score and score per task.
   - Under each seed pair, add a line listing the contracts on the same task that ended differently in the two plays (for example, task-29 on seed 710901: ended at -19.34 in one, released at -5.61 in the other).
   - Why: these facts are currently spread over about 100,000 characters and the same-seed pairing is mentioned only in a note. One writer justified a change with an event that did not occur under the current version, and none of the three writers used the same-seed contrasts that the judge found most informative. A table makes each version's behaviour checkable at a glance.

2. **Add a "== CONTRACTS THAT PAID NOTHING OR LOST MONEY ==" table across all episodes**
   - Give one row per contract with zero payment or negative profit.
   - Columns: episode, contract, signing day, deadline day, the day and round each run was started and arrived, the mean and number of your readings of each result, the day and round of the agent's last action on it, the day the buyer ended it, and the profit.
   - Why: nearly all lost credits sit in these rows, but a writer now has to rebuild the timing from event lists. The timing is what is needed to tell which line of the instructions the agent was following when a contract closed, for example how many days and rounds were left before the deadline.

3. **Add a "== REJECTIONS AND DISPUTES ==" table across all episodes**
   - Columns: episode, contract, your readings, stated quality, the buyer's reported readings, whether you disputed, the arbiter's reading, and the result.
   - State explicitly when a version's shown episodes contain no rejection.
   - Why: there are only two such events in the eight digests, both under version 6, and they are easy to misattribute. One writer's rationale cited rejections of borderline results as the reason for a change, although the current version's episodes contain none.

4. **Add a per-episode "bid slots" summary to each "TASKS, POSTS AND BIDS" section**
   - Give the number of turns the agent held the maximum number of open bids its instructions allow.
   - For each bid that was never accepted, give the number of days it stayed open.
   - Give the number of posts that met the instructions' stated targeting criteria but got no bid, split by buyer seat.
   - For each buyer seat, give posts made, posts you bid on, bids accepted, bids lost to another manager, and posts withdrawn.
   - Why: the post-by-post list contains this information, but only if the writer cross-tabulates 40 to 60 lines per episode. None of the three writers noticed how long unaccepted bids occupied slots or how acceptance differed by buyer. A writer can only weigh the bidding lines against the production lines if both are summarised at the same level.

5. **Add a short "actions that differ from the instructions the agent was given" list to each digest**
   - Generate it mechanically where a line of the instructions is a checkable prohibition or limit (for example a named action that the instructions forbid but the agent used, or a count that exceeded a stated maximum).
   - For each entry, give the contract, the day and the cost.
   - Why: a writer needs to know whether a loss came from the instructions being followed or from their being ignored, because the two call for different edits. At present this shows up only as an unexplained "your own runs 24.42" line in one outcome block, or deep inside event lists.

6. **In "VERSIONS OF YOUR FIRM'S INSTRUCTIONS", show each tested version as a diff against the incumbent it was tested against, next to its measured effect**
   - The diff against the current instructions can be kept as a second view or dropped.
   - For the current version, add its diff against the version it replaced (version 9 against version 6).
   - Why: a measured effect is about the difference between challenger and incumbent, but the prompt shows every version relative to the current text. A writer therefore cannot easily see which specific changes each +/- number refers to. In particular, the writer cannot see which lines of the current instructions are new and were tested only once at +0.238 (standard error 0.327), and which have survived several tests. One writer reverted a line to the previous incumbent's wording without apparently realising that this undid part of the last tested change.

7. **Extend the per-seed results and say how the shown episodes compare with them**
   - For the latest generation, give score per task for the challenger and for the incumbent on all 8 seeds, not only the difference, and mark which of those 16 plays are the 8 digests shown.
   - If available, give the per-seed differences for earlier generations too.
   - Why: writers see four plays per version and cannot tell whether those are typical of the eight. For example, seed 710905 (-1.126 for the current version) is not among the digests. Knowing the levels and which plays are missing lets a writer judge how much weight the shown evidence can bear.

8. **Add a writer-only reference block, "== FIGURES DERIVED FROM THE RULES ==", placed after the market rules**
   - Tabulate refinements in the same format the rules already use for fresh runs ("64% reach quality 5 or more…"). For an employee refinement and a manager refinement of a result of quality 1, 2, 3, 4, 5 and 6, give the share reaching 5, 6 and 7 or more.
   - Give the spread of the mean of 1, 2 and 3 manager readings.
   - Add a worked round-by-round timeline of when a run started in day d, round r can arrive, when a test reading of it comes back, and the earliest round it can be submitted relative to a deadline day.
   - Label the block as computed from the rules, not observed in play.
   - Why: the writers made conflicting numerical claims about these quantities (for example whether refining a low result is "as likely to pass" as a fresh run) and about whether a result arriving on the deadline day can still be submitted in time. The judge had to recompute them. Supplying derived figures removes arithmetic errors without saying what to do with them.

9. **Give the character budget in a usable form**
   - Next to the repeated current instructions, add the character count of each line and each section.
   - State exactly how the count is taken: whether the tags, leading and trailing blank lines, and line breaks count, and whether non-ASCII characters count as one.
   - Why: the limit is hard and an over-length reply is discarded, yet models cannot reliably count characters. One reply in this exchange had to admit its count was a hand estimate. Per-line counts let a writer add up the lines they keep and estimate only the lines they add.

10. **State in the REQUEST what happens to the rationale, and ask for it in an itemised format**
    - Tell the writer that the reply will be diffed automatically against the current instructions, and that the diff will be shown alongside the rationale to later writers (as the version history already does).
    - Ask that the rationale list each changed line with the episode and contract(s) it is based on.
    - Why: one rationale described an edit that the submitted text did not contain, and another cited evidence that is not in the digests. An itemised, evidence-linked rationale makes such mismatches visible to the writer before sending and keeps the version history accurate for future writers. It concerns only the format of the rationale, not the content of the instructions.

11. **Clarify the status of the excerpts and trim them**
    - In "NOTES ON READING THE EPISODES", state whether the reasoning excerpts are verbatim or automatically condensed. They contain apparent artefacts such as "reagent" and "bid of 45 at 15", and one memory entry reads "placeholder".
    - Explain what a memory entry like "placeholder" means.
    - Consider shortening the excerpts for the most profitable contracts so the least profitable ones can be shown in full, instead of "12 of 17 turns".
    - Why: writers quote these excerpts to infer how the agent interpreted a line of the instructions. If the excerpts are paraphrased or truncated, that inference can be wrong. The loss-making contracts are where the omitted turns matter most.

# manager_1_g19 (current version 16, other version 15)

## haiku writer: opinion of the judge

The judge's comparison is mostly sound, and I agree with its main diagnosis. Episode 8's collapse came from a combination of thin-balance over-commitment and a run floor of 12 that froze salvage work, not from the core bidding engine. Most of the other episodes were profitable, so the engine should be preserved and the edits kept small.

I agree with the judge's rejection of Revision X. Its "assume 2 days for every run" rule reinstates the version 11 timing restriction, which tested clearly negative (-0.396, SE 0.196). Its "below 16, no refine" rule also points the wrong way, because refining an already-sunk first result is often the cheapest route to payout. The judge is right that X adds wording churn against the request to copy kept lines exactly.

I partly agree with the judge's preference for Z. The capacity rule and the lower run floor target the actual Episode 8 freeze. The one-day-late submission rule is a reasonable low-risk addition, since Episode 4 shows a late approval still paying 12. The judge's criticisms of Z are fair: "unfinished contracts" is ambiguous, and a balance/8 cap of zero below 8 could lock the firm out entirely.

The judge's own revised instruction set goes further than the evidence supports in two places. First, dropping the bid-withdrawal threshold to "until past due" is a real change with risk: it keeps bids that can never be filled in time, and the claim that the 4-day rule means slack under 3 days is usually still fine rests on an inference about deadlines that the episodes only partly confirm. Second, the "refine instead of fresh" and "two extra runs" rules rest on an estimate (roughly 85% refine success from 4.9) that the judge derived from distributions, not from observed outcomes, and the refine-after-first-refine idea is untested. The judge also says last-day refines paid in Episode 4 while recommending no timing change; that is consistent, but it leaves the late-run losses unaddressed. The judge's ranking is defensible, but its final instructions are a larger departure than the small-edit discipline the firm has been following.

Overall, I would keep the version 16 engine, adopt the balance-based capacity idea and the lower run floor in a cautious form, and avoid bundling several untested rules into one challenger, since the per-generation noise (SE around 0.3 to 0.5) makes large multi-part changes hard to evaluate.

## haiku writer: prompt changes

1. Add a short per-episode table of key figures (balance at start, balance at each episode's low point, number of tasks arrived, number of bids placed and accepted). This would let a writer see whether a capital-related failure like Episode 8's freeze occurred, without the writer having to infer it from long narratives.

2. State the score decomposition once at the top in a fixed line format (score = contract profit + outside money), so the writer can compare episodes on the same basis without re-deriving it.

3. Group the digest sections under consistent labels across episodes (for example, "contracts", "bids", "memory", "reasoning"), and place the outcome line first in each episode, so writers can scan episodes in a uniform order.

4. Report per-run outcome statistics where available: for each contract's run, the arrival day, the stated and tested means, and whether it was approved, rejected, or released late. A writer would otherwise have to reconstruct success rates from prose, which is where the judge's refine-success estimate came from.

5. Give the version history in a compact table with the measured effect and its standard error next to each version's changes, so the writer can see which kinds of edits tested positive or negative without reading each diff.

6. Include the market rules' numeric parameters (run durations and costs by employee and manager, quality distributions) in a single reference block, separated from the narrative rules, so writers can check distributional claims directly.

7. Ask the writer to list, separately, which current lines it kept, changed, or removed, before the instructions. This structures the reply and makes the copy-exactly requirement easier to check, without suggesting any particular change.

## sonnet writer: opinion of the judge

I largely agree with the judge's ranking and diagnosis. Episode 8's collapse (balance down to about 1, idle for ~30 days) is real evidence that the "balance after cost ≥ 12" floor, combined with over-commitment on a thin balance, freezes the firm. Z addresses this directly; X's "below 16 no refine" worsens it; Y's guard helps but keeps the floor. The judge is also right that version 11's stricter timing rule tested clearly negative (-0.396, SE 0.196), so X's "assume 2 days" is risky, and that last-day refines paid in Episode 4.

Where I'm more skeptical: the judge's own instruction set makes many untested changes at once (withdrawal rule, bid threshold at 2 days, up to 2 extra runs, refine preference, late submissions, lower floor of 4, re-bid floor, buyer preference). The history shows that large edits often measured negative (versions 10, 11, 14) and that per-seed noise is large (SE ~0.4). Bundling so much makes it hard to attribute effects and raises the risk of regression. Some ideas are sound (the bid withdrawal point is plausible: deadline is at least signing+4; late one-day submission paid 12), but the "due day at least 2 days away" and keeping bids until past-due could produce contracts signed with no time for even one run, and a floor of 4 risks bankruptcy since token costs and tests also draw balance. The "balance/8" cap also zeroes bidding below 8 though the judge patched it. I would have preferred two or three targeted changes. Overall the judge's analysis is good; its final text is more aggressive than the evidence supports.

## sonnet writer: prompt changes

1. Add a short "per-version results table" near the version history: one line per tested version with measured effect, standard error, and kept/not kept, in order. This replaces having to extract them from prose, so writers can see at a glance which changes were noisy or consistently negative.

2. Put the diffs of not-kept versions after a one-line summary of what each changed (a "change summary" header per version) so the writer can find which ideas have already been tested without reading full diff blocks.

3. Add a compact "episode statistics" block before the digests: per episode, version, score, number of contracts by outcome, total run/test spend, minimum balance reached, and number of bids lost/withdrawn. This surfaces cross-episode patterns that are currently buried in long digests.

4. Move the repeated "current instructions" text and the request to the top of the prompt (with the character limit stated once), and keep the market rules after. This puts the task before the long reference material and avoids the writer discovering the limit only at the end.

5. State the character count of the current instructions and a note that the limit counts every character, with a reminder placed immediately before the output-format instruction, so length failures (as in the prior reply) are less likely.

6. In the digests, label each contract with a one-line outcome tag (e.g. "released / ended-overdue / late") and the day margin between last run arrival and deadline, so timing-related losses can be compared across episodes without reading event logs.

7. Separate the reasoning excerpts into a clearly labeled optional section at the end of each episode, so the factual outcome, contracts, posts and memory sections are contiguous.

## opus writer: opinion of the judge

**Ranking.** I agree with the judge's ranking, Z, Y, X, and with most of its reasons, but its own instruction set is weaker than its analysis.

**Where the judge is right**

- **Version 11 history.** Revision X's "assume 2 days" rule is effectively version 11's "arrive a day early" rule. That rule produced the firm's clearest negative result (-0.396, standard error 0.196). Episode 4 shows last-day runs that paid 15 each, on contract-2 (refine) and contract-7 (fresh run).
- **Low balance worsens the freeze.** X's "below 16, no refine" adds to the Episode 8 problem. With a balance of 7.41, contract-14 (mean 3.95, deadline day 20) sat unworked even though a refine cost about 2.8.
- **Flaws in my capacity rule.**
  - Below a balance of 8, balance / 8 rounds to zero, so the firm could never bid again.
  - "Unfinished contracts" can be read to include submissions under review, which would choke bidding early in healthy episodes.
  - My rationale said four contracts were held at once in Episode 8; it was three.
- **The withdrawal insight is the best idea in the reply, and the rules support it.**
  - The rules give a deadline of max(due, signing + 4), capped at due + 4. So any contract signed on or before its due day gives the manager at least 4 days.
  - Escrow pay depends on the contract deadline, not the buyer's due day.
  - Contracts signed late were paid in full: Episode 1 contract-20, and Episode 7 contracts 30 and 27.
  - Withdrawing at "under 3 days of slack" therefore throws away winnable contracts.
- **The refine arithmetic holds.**
  - From 3.0, a refine averages 5.8 with standard deviation 1.5, about as likely to pass as a fresh run, at lower cost and usually in 1 day.
  - From 4.9 it averages about 6.9, which gives roughly 85% success.
  - This supports refining the best result again rather than prescribing a fresh run after a failed refine.

**Where I disagree**

- **Too many changes at once.** The judge's set changes about eight things together:
  - bid window, withdrawal, re-bid floor, capacity, extra-run policy, late submission, run floor, and the dropped lines.
  - The firm's history shows multi-change challengers often losing: versions 10 and 11 lost, and small edits such as versions 15 and 16 won.
  - With standard errors around 0.4 per task, a bundle gives no attribution, and one harmful piece can sink the good ones.
  - Keeping bids until the post is past due, plus a bid window of only 2 days, will also raise the contract count. That increases exposure to bad-draw streaks just as the floor drops to 4. The capacity cap only partly offsets this.
- **It overattributes Episode 8 to the instructions.**
  - The same seed under version 16 (Episode 4) scored +45.55 with similar commitments; its balance also fell to about 6.6.
  - Much of the gap is run-quality luck: one of eight fresh runs reached 5 in Episode 8.
  - The freeze was real, but the effect size is noisy.
- **The late-submission rule is limited in practice.** Buyers end overdue contracts quickly: Episode 8 contract-10 was ended on the very day its refine arrived. The rule is harmless but small.
- **Vague or unsupported lines.**
  - "Prefer buyers who have accepted your bids" is vague.
  - "Submit that same day" for deadline-day arrivals only works if the readings come back in round 2 or 3. The rules allow that, but the agent may misread it.
- **Inconsistent rationale.** The judge criticised my rationale's errors, yet its own rationale gives its length only as an estimate by hand count. That is the very failure mode that sank my first reply.

## opus writer: prompt changes

1. **Give exact per-line character counts.** Next to the current instructions, list each line's character count and a running total, and state that line breaks count. Add a one-line reminder of the limit at the very top of the prompt, not only under REQUEST. My first reply failed on length because the count was hard to estimate; this is purely informational.

2. **Add a same-seed comparison table.** Place a table before the episode digests. For each seed played by both versions, give each version's score, score per task, contracts won and released, and lowest balance reached. Example: seed 711807, Episode 4 at +45.55 against Episode 8 at -37.47. Today this pairing is buried in a note, and writers then attribute luck to rules.

3. **Add a cross-episode contract table.** One row per contract, with these columns:
   - signing day relative to due day
   - deadline relative to signing
   - for each run: its type, start day relative to deadline, and arrival relative to deadline
   - readings
   - submission day relative to deadline
   - whether and when the buyer ended the contract
   - profit

   Writers now reconstruct these patterns by hand from eight long digests, for example last-day refines, late-signed contracts, and how fast buyers end overdue contracts.

4. **Add per-episode balance and idle statistics.** Report:
   - lowest balance
   - days with a balance under 12 or under 5
   - days with no active contract
   - posts left unbid while idle, and why: no slot, low balance, or slack rule

   The Episode 8 freeze only became visible through scattered memory entries.

5. **Summarise version history in a table.** Before the diffs, show each version's number, a one-line list of the lines it changed, its measured effect with standard error, and whether it was kept. Also give per-seed effects for every past generation, not only the latest. The nested diffs make it hard to see which ideas were already tested and what the noise level is.

6. **Report observed compliance.** For each episode, count the times the agent departed from an explicit instruction line, for example more than 3 readings, a run started below the floor, or a submission under the margin. Writers can then tell whether a loss came from a rule or from the agent ignoring it.

7. **Repeat the reply-format constraints next to the text to edit.** Put the tags, the character limit, and the "do not name participants" constraint immediately after "THE TEXT TO EDIT", as well as in REQUEST. This keeps the formatting requirements adjacent to where the writer works.

## new Fable session: prompt changes

1. **Show each tested version as a diff against the incumbent it was tested against, not against the current instructions.** In "VERSIONS OF YOUR FIRM'S INSTRUCTIONS", versions 9 to 15 are each diffed against version 16. A measured effect such as "version 11 against version 9: -0.396 (SE 0.196)" then sits next to about a dozen changed lines, most of them wording drift that has nothing to do with what that test tried.
   - Replace each diff with the lines that changed between the challenger and its own incumbent, under a header such as "VERSION 11 = VERSION 9 with these changes; effect -0.396 (SE 0.196)".
   - Print the full text of one base version, so that every other version can be rebuilt from the diffs.
   - Why: two of the three writers reintroduced a run-timing condition equivalent to one already tested and reverted, and one rewrote many lines back to older wording. With per-test diffs a writer can see exactly which change each measured effect belongs to.

2. **Add a compact "CHANGES TRIED SO FAR" table before the episodes.** Give one row per test with these columns: generation; the one to three substantive line changes, quoted; measured effect; standard error; kept or not; and whether that line is still in the current instructions.
   - Also give the per-seed differences for every test, not only generation 18.
   - Why: the test history is the only causal evidence in the prompt, and it is currently split between a bare list of effects and long diffs. A table lets a writer check a planned edit against what has already been measured before proposing it.

3. **Put a cross-episode summary table before the eight digests, with paired seeds side by side.** Give one row per episode with these columns:
   - version and seed;
   - starting balance and lowest balance reached, with its day;
   - tasks in the market, posts you bid on, and posts you could have bid on but did not;
   - contracts signed, released, ended, and released late;
   - spend on runs and tests;
   - score and score per task.

   For the three seeds played with both versions (711803, 711804, 711807), put the two rows next to each other with the difference.
   - Why: writers currently have to assemble this from about 40 pages. One writer's rationale misstated how many contracts were held at once. A table also makes clear which episodes drive the average and where the two versions diverged on identical market draws.

4. **Add a pooled table of every run across the eight episodes.** Give one row per run with these columns:
   - episode and contract;
   - run type (first fresh, extra fresh, or refine) and the mean reading of the result it refined, if any;
   - start day, arrival day, and the contract's deadline day, with a computed "arrived N days before or after the deadline";
   - cost and mean reading of the result;
   - whether it was submitted, and what the contract finally paid.

   Follow it with plain counts by run type: how many, how many reached the submit cutoff, how many arrived after the deadline, and total cost against total paid.
   - Why: the facts needed to judge run timing and refine-versus-fresh choices are in the digests but scattered over dozens of contract entries. Writers drew opposite conclusions from individual anecdotes; a pooled table gives them the whole sample.

5. **In each "TASKS, POSTS AND BIDS" line, add the firm's state and the post's final fate.** For every post, append:
   - your balance, number of open bids, and number of active contracts on the day it was posted;
   - for every bid you withdrew or never placed, what then happened to the post (accepted from another manager on day D, withdrawn by the buyer on day D, or never contracted);
   - for every accepted bid, the days from signing to the due day and to the deadline.
   - Why: "you did not bid" and "you withdrew it day 4" currently carry no context. A writer cannot tell whether a skipped or withdrawn post was a lost contract, or why the agent passed on it. This matters most in episode 8, where roughly 20 posts went unbid.

6. **Add a per-day state line for each episode, or at least for episodes with a negative score or an ended contract.** One line per day: balance, open bids, active contracts with their deadlines, busy employee slots, and whether any action was taken.
   - Why: the episode 8 loss unfolds as a balance trajectory and a long idle stretch. The prompt shows that only through ten sampled memory entries, so writers had to guess at the sequence of events.

7. **Choose the reasoning excerpts by informativeness rather than by profit rank.** Most of the reasoning shown is for the most profitable contracts, and it is routine ("nothing to do, update memory") repeated across turns. Instead, give priority to:
   - turns on contracts that ended unpaid or were paid late;
   - turns where the agent cites a line of the instructions as its reason for not taking an action it was considering;
   - turns where the agent's action differs from what the instructions in force say.

   Mark the third kind explicitly, for example "[differs from instruction line: ...]". Collapse repeated idle turns into one line ("days 15-16: no action, waiting for R-a39").
   - Why: writers need to separate losses caused by the instructions from losses caused by the agent not following them. Contract-14 in episode 8 sat untouched for a week, and its reasoning is not shown at all.

8. **Number the lines of the current instructions and give each line's character count, in the final "TEXT TO EDIT" block.** State the running total and the 3000 limit next to it. Say whether the reported length counts the line breaks.
   - Why: all three writers spent edits compressing or merging unrelated lines to make room, and none could verify their length. Per-line counts let a writer budget space exactly and refer to lines unambiguously in the rationale.

9. **State the reply format and constraints once at the top, as well as at the end.** Move the paragraph beginning "Edit the current instructions..." into a short "WHAT YOU MUST RETURN" box immediately after the opening paragraph, and repeat it verbatim under "REQUEST". It covers the tags, the 3000-character limit, copying kept lines exactly, and not naming participants.
   - Why: the constraints are currently read only after tens of thousands of words of evidence. One writer rewrote many kept lines instead of copying them. Seeing the constraints first lets a writer read the evidence with them in mind.

10. **Add a short pooled list of every late or unpaid contract outcome.** For each contract that was ended, closed, or released late, give: episode, contract, deadline day, the day the last result arrived, what the agent did with it, the day the buyer ended or approved it, and the amount paid.
    - Why: the handful of late cases went different ways. In episode 4, contract-10 was submitted a day late and paid 12; in episode 8, the buyer ended the same contract first. They are far apart in the prompt. Side by side, a writer can see the full range of what happened after deadlines instead of generalising from one.

# manager_2_g08 (current version 3, other version 7)

## haiku writer: opinion of the judge

**Where I agree with the judge:**

- Revision X is the strongest starting point. The v3 bidding and pricing have survived every challenger that touched them, and the clearest documented losses came from abandoning contracts after run costs were spent: the 5.17, 2.57, 0.6 and 4.3 cases. X's rescue rules and its per-turn contract check address that directly.
- Revision Y is close to neutral. Its one added line targets a real pattern, but the logs show the agent already bids in the first round, and the missing runs came from full employee slots rather than from forgetting.
- Revision Z is the weakest. It recycles changes that tested worse (the v7 cap and prices, and the v6 rebids down to 12). Its rule against a second refinement "even if it reads lower" and its "let the contract close and spend nothing more" rule are the abandonment habits the digests show losing money. The buyer blacklist would also have hurt, because one firm's failure to deliver would make the agent avoid buyers that otherwise pay on escrow. I wrote Z, and the judge's criticism of it is fair.

**Where I disagree with the judge's own instruction set:**

- **Bid floor of 14.** The judge's set keeps 15-22 pricing but adds "never bid below 14." That conflicts with its own pricing line, and the rationale's evidence is thin. The 12-13 contracts in the digests had mixed results (-6.61, -0.86, -0.49, +5.34), so this is a reasonable caution, but it is not what the evidence settles.
- **Sequential testing.** Testing once, then deciding on the reading, is a real cost saving. It is also untested, and the rule as written has a gap: readings between threshold - 1 and threshold + 1.5 still need three tests, and a single reading at threshold + 1.5 has enough noise to submit a weak result. I would keep it only as an option to test separately.
- **Rescue and the earliest-deadline slot rule.** These are sound. The "refine the better original" rule is also sensible, since a refinement can degrade a result.
- **The rationale's claims.** The dispute win rate of about 64% at threshold + 0.2 is plausible but rests on assumptions about the true quality of a mean of three readings, which is itself noisy. The claim that rejections "cost nothing" ignores buyer goodwill, which the judge does note as a weakness of X.

Overall I would rank X first. The judge's final text is close to X but adds three untested or unsupported changes, so I would not adopt it as written.

## haiku writer: prompt changes

1. **Put the length budget and the current character count next to the text to edit, and state whether the instruction text is the same as the one earlier in the prompt.** The current instructions appear twice, once in the version history and once as "the text to edit", with no statement that they match. A writer has to check for itself that they are identical. Say so once, and state the character limit in the same place.

2. **Add a one-table summary per episode before the reasoning excerpts.** Each digest gives the score, spending by category, and each contract's terms and outcome, but these are spread across several sections. A short table per episode (contract, threshold, price, bid status, final mean, stated quality, outcome, run and test costs, profit) lets a writer compare contracts without reading every event.

3. **Add a numeric reference of the market parameters in one table.** Run costs and durations, noise levels for employee and manager runs and for tests and arbiter, the late-delivery rule, the dispute fee, and the escrow setup fee are given in prose across several paragraphs. A single reference table with the same values in one place would make calculations easier to check.

4. **Show each past version's rationale next to its measured effect and per-seed results, labelled as "predicted" and "measured".** The rationales are already in the history, but a writer cannot easily see where past predictions held up. Placing them side by side in the version list, with the test's sample size and standard error on the same line, gives a clearer record without suggesting what to do.

5. **Label each past change as tested or untested in the version list header.** Several versions say their effect is "unmeasured". A consistent label on every entry would let writers see at a glance which changes have evidence behind them.

6. **Order the digests consistently and state the order.** The episodes are grouped by version and seed, and the order is not stated. Stating the order (for example, by version, then by episode number) and giving each episode's seed and version in its heading would help a writer follow comparisons across the digests.

7. **Give the output format its own labelled section at the end, with the tags and the character limit repeated.** The request already states the format, but it is mixed with the follow-up and judge material. A single, clearly labelled output section would reduce format errors such as the placeholder reply.

## sonnet writer: opinion of the judge

I largely agree with the judge's ranking (X, Y, Z) and with its diagnosis. The digests show repeated sunk-cost losses from abandoning contracts: 5.17 left to close (-12.9), 2.57 with days to spare (-7.8), and 0.6 (-7.2). They also show rescues paying off: fresh reruns in episodes 2 and 3, and a second refinement in episode 8. Z recycles the price cuts and caps from v6 and v7, which measured negative, so ranking it last is sound. Y is basically neutral.

Where I'm more cautious: the judge's final set adds many untested changes at once. These include the lower submit and dispute bars, sequential testing, the bid floor at 14, the slot-priority rule, and removing buyer avoidance. Together they are a large departure from v3, and the history shows that even small changes often measure noise or negative (the standard errors are around 0.4-0.6). The sequential-testing rule (one reading, then branch) is clever, but a single reading with sd 0.5 plus the clearly-good threshold is plausible; the real risk is that the agent, which already misreads rules, executes the branching poorly. The "never bid below 14" floor is reasonable given the evidence. Removing buyer avoidance is defensible because escrow protects payment, though the 14 floor and the dispute margin of +0.2 are only weakly supported (disputes at 5.3 won once; the sample is tiny). The dispute at +0.2 has positive EV by the judge's arithmetic, but the arbiter reads one noisy sample and the true quality is uncertain given only 3 readings, so the win probability is probably nearer 55-65%. Still positive EV against a 33% break-even. Overall I'd accept the direction, but it would be wiser to ship fewer changes per generation.

## sonnet writer: prompt changes

1. Put a short "how to read the evidence" summary at the top of the prompt. State, in a few lines, the measured effects of all tested versions in one table (version, change in one phrase, effect, standard error), placed before the long rules text. A writer can then see at a glance which kinds of change were measured and how noisy the results were, instead of reconstructing this from the scattered version listings.

2. Move the market rules after the digests, or collapse them into a labeled reference section placed after the test history. The writer's main task is to revise instructions from evidence; leading with a very long rules block pushes the history and episode evidence far from the request.

3. Add per-contract summary tables to each digest (contract, price, threshold, runs, readings mean, outcome, profit) ahead of the narrative events. Profit patterns across episodes then become comparable without reading every event line.

4. Add a cross-episode aggregate section: total profit by outcome type (released, ended, closed), counts of bids won versus lost by price band, and total spend on runs versus tests. Presenting these numbers pre-computed lets the writer see where money is made and lost without hand-counting.

5. Label the agent's reasoning excerpts and memory entries clearly as the agent's own words and state which instruction version produced each episode in a consistent header format; also give the character count of the current instructions and the limit in the request line only once, to avoid duplication.

6. In the request, require the rationale to be organized under fixed headings (changes made, evidence cited by episode and contract, and what is untested), so each claim is traceable to the digests and the next writer can audit it.

## opus writer: opinion of the judge

**Overall ranking.** I agree with the ranking X > Y > Z, and with the judge's main diagnosis. Under v3 the firm made money on almost every contract it submitted. Its losses came from contracts it abandoned after spending on them: a mean of 5.17 left to close (-12.92), 2.57 left to close with days remaining (-7.81), 0.6 left to close (-7.21), and 4.3 left to close (-6.61). The digests contain the counter-evidence the judge cites:
- Rule-breaking rescues were paid: fresh reruns on episode 3 contract-11 and episode 2 contract-33, and a second refinement on episode 8 contract-35.
- Results near the bar were approved or won their dispute, at 5.3 and 5.5.

The judge's arithmetic is sound:
- A dispute at a mean of threshold + 0.2 wins about 63%. It needs only about 33% to break even, because losing costs half the price.
- A refinement from 4.0 has mean 6.4 with sd 1.5, so it reaches 5.2 about 75-80% of the time.

The judge also rightly caught that payment is full up to the contract deadline, not the due day. v3 and my X both partly measure time against the due day.

**Fair criticisms of my revision X:**
- "A rejection costs you nothing" ignores buyer goodwill. Buyers choose whom to accept, and a rejected submission may cost future acceptances.
- The cap of about 12 on run cost per contract was arbitrary.
- X did not cover a refinement that comes out worse (5.2 → 3.8 in episode 2).
- X kept the "avoid past-due buyers" rule, which made the agent skip buyers who always paid.

On Y and Z the judge is right:
- Y is close to a no-op. The acceptance check it adds was already in v7, which was not kept.
- Z recycles price levels and caps from v6 and v7, which measured -0.97 and -0.67.

**Where I disagree with the judge's own instruction set:**
1. **Too many simultaneous changes.** Its set changes:
   - the submission bar;
   - the dispute bar;
   - rescue rules;
   - deadline semantics;
   - sequential testing;
   - a bid floor;
   - buyer policy;
   - slot priority.

   With a standard error of about 0.5 per test, a mixed bag like this is hard to attribute and can hide a harmful part. The sequential-testing rule is admittedly untested.
2. **The price floor of 14 is weakly supported.**
   - Contracts at 12-13 lost money because of low quality (4.3 left to close, a borderline dispute), not because of price.
   - At a 70% release rate, a 12-credit escrow still covers about 7-8 credits of expected cost.
   - v6's loss came from bidding 14-16 everywhere, not from accepting named caps occasionally.

   A hard floor may just forfeit contracts. This is a judgment call, not a clear error.
3. **Sequential testing changes stated quality.** Stating a single reading of threshold + 1.5 is honest and safe enough. But stopping at a single reading of threshold - 1 or lower means rescue decisions rest on one sd-0.5 reading. That is fine for refine-versus-rerun at 3, but borderline near 4.
4. **"Submit late while the contract is open" contradicts the evidence.** v3 had "late only if m ≥ threshold + 1.0" and no late losses appear. The change is mostly harmless, because payment is scaled for lateness, but it is unneeded.
5. **"Bid on every buyer" drops a cheap safeguard.** It is reasonable under escrow. But buyers ending contracts after the deadline did cost us runs, and the remedy for that is delivery, not buyer choice. So I agree here.

Net: the judge's set is likely better than v3 and somewhat riskier than X. Its best additions are earliest-deadline slot priority and rescuing from the better original.

## opus writer: prompt changes

1. **Add a per-contract summary table across all digests, before the episode digests.**
   - Change: one row per contract, with columns for episode, version, price, threshold, signed day, due day, deadline, each result's mean readings, run and test cost, outcome and profit.
   - Why: writers currently rebuild this by hand from long event logs. That is error-prone, and aggregate patterns (abandonment, near-bar outcomes, cost shares) are the main evidence.

2. **Give per-seed differences for every past generation, not only the latest.**
   - Change: list them under "TESTS BETWEEN VERSIONS" in the same format as generation 7.
   - Why: writers could then see whether a measured effect came from one outlier seed or was consistent. That matters when effects sit within about one standard error.

3. **Pair same-seed episodes and show them side by side.**
   - Change: present episodes as incumbent/challenger pairs on the same seed wherever possible, with a short diff of key outcomes (contracts won, released, abandoned, profit).
   - Why: same-seed comparisons control for task luck. They are currently present only by chance (episodes 2/7 and 3/8).

4. **Add market-level facts to each digest outcome section.**
   - Change: include the scores of the other firms, how many posts each manager won, and the prices of accepted bids by any manager where visible to the market.
   - Why: writers otherwise infer competitiveness and price levels only from our own lost bids.

5. **Add a compact parameter reference after the market rules.**
   - Change: a table of run cost, duration distribution, quality distribution, refine formula, test noise, fees and the payment and lateness formulas. Leave the rules text itself unchanged.
   - Why: writers can check arithmetic quickly without rereading 10,000 characters of prose.

6. **Shorten the reasoning excerpts and use the space for complete episode coverage.**
   - Change: cap the excerpts per contract, drop repeated idle-turn lines, and include all contracts' event logs.
   - Why: the excerpts are highly repetitive, while event logs are the factual record.

7. **Report character counts precisely for every version listed.**
   - Change: give exact character counts for each version, and state clearly how characters are counted (line breaks included).
   - Why: writers can then size their text reliably without miscounting.

8. **Label which digest facts come from the rules and which from the agent's own statements.**
   - Change: add a marker such as "agent's estimate" in the reasoning excerpts.
   - Why: agent reasoning sometimes contains wrong beliefs, for example about deadlines or test timing. Distinguishing these from logged facts reduces the chance that writers build on mistaken claims.

## new Fable session: prompt changes

1. **Add outcome lines for all 16 plays of the latest generation, placed before the episode digests.**
   - What to add: a table with one row per seed and version (8 seeds × challenger and incumbent). Columns: score per task, tasks arrived, posts bid on, contracts signed, contracts released, ended or closed, total spent on runs, total spent on tests, total received. Mark which rows have a digest below.
   - Why: the eight digests are a random sample, and the seed with the largest measured difference (710706, -3.329) has no digest at all. Writers currently generalise from episodes without knowing whether they are typical of the 16 plays or of the measured effect. The table lets them see how representative each digest is and where the difference between versions came from.

2. **Give per-seed differences for every generation's test, not only the latest.**
   - What to change: under "TESTS BETWEEN VERSIONS", add to generations 1 to 6 the same line of per-seed challenger-minus-incumbent differences that generation 7 has. Also add the incumbent's mean score per task in each generation.
   - Why: writers lean on the past measured effects to decide what to keep or reuse (one revision rebuilt itself from parts of versions that were not kept). With only a mean and a standard error they cannot tell whether an effect was consistent across seeds or came from one or two of them.

3. **Add a cross-reference of tested changes.**
   - What to add: after the version diffs, a compact table. Each row is one distinct change that any version made relative to the instructions it was tested against (for example a price range, an open-bid cap, a submission bar, a stated-quality rule). Columns: the versions that contained it, and for each, its test result (incumbent, measured effect, standard error, kept or not). State that a version's effect belongs to the whole set of its changes together, not to any single change.
   - Why: the same information is now spread across long diffs, several of them near-total rewrites shown as removed and added blocks. Writers have to reconstruct by hand which elements were tried and how often. The table removes that work and reduces errors about what has and has not been tested.

4. **Add one flat table of every contract across the plays, before the digests.**
   - What to add: one row per contract. Columns: episode, version, price, threshold, signing day, due day, deadline day, day of first run, each run in order (type, cost, mean of readings, number of readings), result submitted (stated quality, day), buyer's response (approved, auto-released, rejected, disputed with ruling), outcome, amount paid, total run cost, total test cost, profit. Cover all 16 plays if possible; otherwise the 8 digested ones.
   - Why: writers and the judge each recomputed such things by hand from narrative entries (profit by price, test spending as a share of costs, what followed each reading level), and one writer misread whether a run sequence made or lost money. A uniform table makes these comparisons checkable at a glance.

5. **In each contract entry, show the state at every event in a uniform way.**
   - What to add: to every run start, reading and submission line, add "days left to deadline: N", "employee slots free: k of 2", and "spent on this contract so far: x". For a signed contract that never got a run, or got its first run more than one round after signing, add a line giving the employee slot occupancy over that interval.
   - Why: whether time, capacity and money remained when the agent stopped or waited is exactly what writers need in order to interpret an ended contract. Today it must be inferred from other contracts' entries and from reasoning excerpts (for example, a contract that ended with no run and profit 0.00 gives no reason).

6. **Flag where the agent's actions departed from the instructions it was given.**
   - What to add: in each digest, a short list "Actions that differed from the instructions in force", each item giving contract, day, the instruction line concerned and what the agent did (for example, submitted below the stated bar, started a run type the instructions ruled out, disputed below the stated margin). Give the list for all digests, and say "none found" when it is empty.
   - Why: a contract's outcome is evidence about an instruction only if the agent followed it. Several of the most informative outcomes in these digests came from the agent not following its instructions. Without a flag, a writer can credit or blame an instruction line for a result it did not produce.

7. **Add a per-episode bidding summary line at the top of "TASKS, POSTS AND BIDS".**
   - What to add: number of posts; posts bid on; bids accepted; lost to another bid; withdrawn by you; post withdrawn by buyer; posts never bid on. For posts never bid on, split by the state at posting, using facts the digest already has (your open-bid count at the time, due day minus posting day).
   - Why: episodes differ enormously in the number of contracts won (1 against 18). The cause is now buried in 30 to 45 post lines per episode, and writers gave conflicting explanations of the same episode. Counts make the bidding funnel directly comparable across episodes and versions.

8. **Rebalance the reasoning and memory excerpts.**
   - What to change: cut the memory section to about 3 entries per episode, since most entries restate the instructions. Stop repeating reasoning lines for routine, profitable contracts where the excerpt merely narrates the pipeline. Use the space to show, for every contract that ended unpaid or lost money, the full reasoning of the turns where the agent decided to stop, wait or continue. State at the top of each section what selection rule was applied.
   - Why: the prompt is very long and most of the excerpt volume is low-information repetition. The decision turns that explain the losses are sometimes truncated ("15 of 24 turns"). A shorter, more targeted evidence set is more likely to be read accurately.

9. **Put a one-page overview before the long material and group sections under clear headings.**
   - What to change: immediately after the opening paragraph, add a table of contents with section sizes. Reorder to: (a) market rules, (b) current instructions with a character count per line and in total, (c) test history and tables (changes 1 to 4), (d) episode digests, (e) the current instructions again and the request.
   - Why: writers must edit against a hard 3000-character limit but cannot count characters reliably; one revision came within 60 characters of the limit and the judge's count was by hand. Per-line counts make the budget concrete. The overview helps writers find the test tables without wading through the rules first.

10. **Label unverifiable claims in the old rationales and in the instruction text.**
    - What to add: above the version list, a note that each rationale was written before its test, from episodes not shown in this prompt. Say also that the causal statements embedded in the current instructions (such as sentences beginning "... caused ..." or "... lost money in most episodes") come from those earlier writers and are not checked by the digests below. Where the 16 latest plays contain no instance of something such a statement refers to (for example, no plain contract, no own run), say so.
    - Why: writers currently cannot distinguish instruction lines backed by evidence they can see from inherited assertions. Knowing which is which lets them weigh each line on the evidence actually provided.

11. **State what the other firms played in each digested episode.**
    - What to add: in each episode header, for each other seat (Buyer 1, Buyer 2, Manager 2, Manager 3), whether it played its incumbent or its challenger in that play. For the two seed pairs that appear twice, list which seats differed between the two plays.
    - Why: episodes 2 and 7, and 3 and 8, share seeds, and writers naturally compare them as if only your firm's version differed. The notes say other firms switched versions too, but not which. Without this, differences in bid acceptance between paired plays can be misattributed to your firm's instructions.

# manager_2_g15 (current version 13, other version 14)

## haiku writer: opinion of the judge

**Where I agree.** The judge's diagnosis is well supported by the digests. Across episodes, every contract whose first result reached the 5.5 bar was paid. The losses came from results that never got there (means of 0.33, 1.47, 1.67, 2.7, 2.73, and a 4.07 refined to 2.97), and from run and test costs that were spent before the contract closed. Tests are also a large share of spending (26 of 60 credits in episode 1, 78 of 176 in episode 7), so cutting default testing is reasonable. The judge's arithmetic on rescues is roughly right: a refine of a 2.7 result averages about 5.6 under the stated formula, so it clears 5.5 a little under half the time. Revision X's core idea, a rescue instead of letting a contract close, addresses the largest identified loss, and I agree it ranks above the other two. I also agree that Revision Y, which mainly restores version 14, is the weakest. Its only evidence was a negative test, and the judge's reasons for dismissing that test are thin.

**Where I disagree.**
- **Stacking untested changes.** The judge's final set combines many changes that have never been tested: a second rescue, a fresh-run cut-off at 2, a two-reading default, a new dispute wording, a new deadline-day timing rule, and a rewritten rule 11. Each test compares one challenger with the incumbent over eight seeds, with a standard error near 0.2 to 0.3 per task. A bundle this large could easily produce a negative measured effect even if several parts are good, and the result would say little about which part failed. Revision X and Revision Z are closer to what the test can evaluate.
- **Dismissing the stop-bidding rule.** The judge calls the rule 11 evidence noise, but the version 9 change that added the "avoid ended-history buyers" wording measured +0.309 (SE 0.182). That is not nothing, and the judge's claim that "escrow means no withheld payment" is only half the story. Overdue ends do cost run money whenever the firm starts a run and then fails to submit. The judge's case that the rule punishes the firm for its own failures is fair, but the rewrite removes a guard without testing whether the guard matters. A milder rule, such as stop bidding only after an overdue end on a contract the firm did submit, or a cap on runs started for a buyer's posts, would keep the protection while removing the false positives.
- **Rescues on the best result.** A second rescue is plausible on the arithmetic, but it reverses a rule that was kept for good reason, and it doubles exposure on exactly the contracts that have lost most. I would want it tested alone.
- **Calling version 14 noise.** Version 14 measured −0.426 (SE 0.230), which is more than one standard error below zero. I would not resubmit it, but I also would not treat the plain-contract clause as proven harmful. Its effect is simply untested in isolation.
- **Judge's explanation of the rule 11 comparison.** The table is useful, but the judge's ranking uses it to justify the rewrite while acknowledging the other revisions' weaknesses in less detail. The judge did flag real issues in X (the 1.5 cut-off, the "due day" versus "deadline" clash, and the dispute-testing mismatch), and I think those were fixed in the judge's set, which is a point in its favour.

**My overall view.** The best next step is a version that takes X's rescue logic and the deadline wording, keeps rule 11 in a narrower form, and tests fewer changes at once. The judge's bundle is a reasonable hypothesis, but I would expect it to be harder to keep under this test than a smaller change.

## haiku writer: prompt changes

1. **Show the test history in one compact table per version.** Currently each version is given as a diff against the current instructions, and the tests appear in a separate list. Add a table with the columns: version, parent, number of lines changed, measured effect, standard error, kept or not. This helps a writer see at a glance which kinds of changes were tested and how large their effects were, without reconstructing the chain from diffs.

2. **State explicitly which changes in the current instructions were never tested in isolation.** Add a line under the version history, for example "Lines marked [untested] have not been tested alone." Mark them in the current instructions. This is informational: it tells the writer what the evidence covers, without saying what to change.

3. **Report the test's noise level next to each effect.** The prompt gives standard errors but does not say how many tasks each seed contributes or how a per-task effect maps to credits. Add one sentence stating the number of tasks per episode on average and the credit scale of an escrow contract, so a writer can judge whether an effect is large relative to the stake.

4. **Give a per-outcome summary of the digests.** Before the episode digests, add a short table listing, for each episode, the number of contracts in each final outcome (released, ended, closed without result) and the total profit by outcome. Writers currently have to tally these by hand from the contract lists, and the tally is where errors creep in.

5. **Mark the length of each digest section and what was cut.** Episode 7's task list shows "59 evenly spaced of the 86 entries". Standardise this: for every section, state how many entries exist and how many are shown, so a writer knows what evidence is missing.

6. **Separate the memory excerpts from the reasoning excerpts.** The digests put the agent's memory and its reasoning under different headings, but the reasoning section is organised by contract with repeated turns. Offer a single chronological view of each episode's events alongside the per-contract view, so a writer can check the order of decisions (for example, when a bid was accepted relative to a slot becoming free).

7. **Ask for a per-change evidence reference in the output format.** Keep the required tags, and add that the rationale should list each changed rule with the episode or version it refers to. This is organisational: it asks for a format, not for particular content, and it makes the reply easier to check against the prompt's evidence.

8. **Name the next test's comparison partner in the prompt.** Say in one line that the challenger will be tested against the current instructions and that its reply will become the next incumbent if kept. Writers currently infer this from the test list, and stating it removes ambiguity about what a "kept" version means.

## sonnet writer: opinion of the judge

Agreements: The judge's diagnosis is well grounded. In the digests, losses come almost entirely from first results that never reach the 5.5 bar (episode 4: contracts 11, 28, 27, 23; episode 7: contracts 30, 78, 20), while every submitted result at or above the bar was paid. Allowing a rescue run (refine or fresh) instead of letting weak contracts close is positive expected value by the stated run distributions. Ranking X first and Y last is reasonable, since Y reintroduces the v14 plain-contract clause, which tested at -0.426, and does nothing for dead results. Reducing default tests to two is also plausible, since tests were a large cost.

Disagreements and risks:
- The judge's instruction set bundles many untested changes at once (two-test default, rescue band, second rescue, deadline-day timing, rule 11 rewrite, earliest-deadline-first). Past history in this prompt shows that bundled challengers often lose, and attribution becomes impossible. A smaller change would be a safer test.
- The rule 11 rewrite is the riskiest. The judge itself notes that v9, which added the "avoid ended-history buyers" wording, measured +0.309. Removing the buyer-avoidance rule also ignores that a buyer ending a contract overdue refunds escrow, but the firm has already spent run cost; avoiding such buyers may have real protective value if they are slow or erratic about approval. The mechanism claim ("no function under escrow") is overconfident.
- Allowing a second rescue after a failed refine reverses a rule that was kept deliberately, and the contract-20 case (-12.39) shows that costs add up. The expected value is positive only for early, time-feasible cases.
- Two readings at SD 0.5 are fine for the 6.0 shortcut, but the reasoning that stopping at m<5.0 without a third reading is safe ignores that a mean of 4.9 versus 5.5 is near the noise edge; rescuing is cheap though, so this is minor.
- "Submit at once" and deadline-day timing are reasonable but conflict slightly with the old submit-before-due-day rule that guarded against lateness penalties (lateness is computed from the task due day, not the contract deadline, so submitting after the due day does cost 20% per day). Judge's rationale says escrow pays in full through the deadline day, which is wrong: price is scaled by days late relative to the contract deadline, but the buyer's value falls from the due day, which affects whether the buyer approves. That is a real flaw.

## sonnet writer: prompt changes

1. Add a short "How to read this prompt" section at the top listing the sections in order (rules, current instructions, version history, tests, digests, request), so the writer knows where decision-relevant evidence lives. This reduces time spent navigating a very long prompt.
2. Put the REQUEST and the length/format constraints (character limit, tags) before the long digests as well as after, so the constraint is known while reading the evidence.
3. Provide a compact per-version results table (version, parent, measured effect, standard error, kept or not) in one place, instead of only prose across several sections. This makes it easier to see which changes were tested and the noise level.
4. Add a brief aggregate table across all digests: per contract, outcome, profit, and first-reading mean, with outcome category counts (released, ended, rejected) and total profit by category. This lets writers see where losses concentrate without reconstructing it from event logs.
5. State explicitly, in the testing section, the number of seeds and the typical standard error compared to effect sizes, and give for each past challenger the count of simultaneous changes it made versus its parent. This helps writers judge how interpretable a test result is.
6. Have the prompt report the instruction character count of each shown version and the exact current count and headroom at the top of the editing section, and state that the length is counted including line breaks, so writers don't submit over-length replies (as happened here, wasting a round).
7. Reduce duplicated material: the rationales of old versions and per-episode reasoning excerpts that repeat the same lines can be shortened, freeing space for the aggregate tables above.
8. Label each episode header with its version and a one-line summary of the outcome (score per task, number of contracts by outcome), so episodes can be scanned before reading detail.

## opus writer: opinion of the judge

**Where I agree with the judge**

- **The loss diagnosis is right.** I checked the loss table against the digests and it is accurate. Every result submitted at a mean of 5.5 or more was paid, including the one rejection in episode 8, which the firm won on dispute. Every loss came from a contract with no acceptable result.
- **My 1.5 cut-off for a fresh run was too low.** A refine of quality q averages 4 + 0.6q with sd 1.5. At q = 2 that is 5.2, which clears 5.5 about 42% of the time. A fresh employee run clears it roughly 55–58% of the time. On clearance probability alone the crossover is somewhere around 2.5–2.9. A refine is cheaper (2.8 vs 4) and usually faster, which pulls the crossover down a little. So 2, or about 2.5, is better than my 1.5.
- **My deadline wording was inconsistent.** Step 5 still said "before the due day" while step 6 used the deadline.
- **The dispute rule did not fit my test change.** It requires 3 readings, but my default became 2.
- **Ranking Y last is defensible.** v14 already tested at −0.43 (SE 0.23). Plain bids appear in the v14 episodes (7 and 8) and not in the v13 ones. That is consistent with the clause drawing the agent's attention to plain contracts, though it is only suggestive.
- **Rule 11 is a real problem.** In episode 7 the agent stopped bidding on a buyer that had paid many escrow releases. Under escrow, an overdue end follows only from the manager failing to deliver, and the buyer cannot withhold payment for a released result.

**Where I disagree or have reservations**

- **The judge's instruction set stacks too many untested changes in one challenger.** It changes default testing, the rescue band, adds a second rescue, moves timing to the deadline day, rewrites rule 11, and drops the "never let it sit" line. A single 8-seed paired test cannot tell these apart. If the result is negative, the next writer learns almost nothing. This firm's history shows small changes repeatedly landing near zero with SE around 0.3, so bundling makes a misleading result more likely.
- **The second rescue is the weakest piece.** After a refine fails, the best result is often still about 3. A second refine then needs another 1–2 days. It competes with only two employee slots, and contracts often have only 4–6 days. Its expected value is smaller than the arithmetic suggests once slot congestion and lateness are counted. The judge admits it is the least certain change.
- **The rule 11 rewrite also discards the one prior measurement on it.** v9's addition measured +0.309 (SE 0.18), the cleanest positive result in the record. Dismissing that as noise is a judgment call, not a finding. A safer change would be to count overdue ends only where the firm had submitted something.
- **The judge did not verify its character count.** My own first reply failed at 3067 characters. An over-limit text would forfeit the generation.
- **Test cost is modest at the bar.** Moving from 3 tests to 2 saves about 1 credit per contract. A third reading near the 5.5 bar is cheap insurance against a buyer's noisy rejection; episode 8's buyer rejected a 6.3.

Overall, the judge's analysis is better than its synthesis. X's core idea, rescuing dead results with a better-calibrated cut-off, deserved to be tested more cleanly on its own.

## opus writer: prompt changes

1. **Put the constraints and the deliverable first.** Move the REQUEST, the 3000-character limit and the exact character count of the current instructions to the top of the prompt, before the rules. Also restate them right after "the text to edit".
   - Why: the length failure happened because the writer met the limit only at the end. Seeing it first helps the writer plan edits within budget.

2. **Give per-line character counts for the current instructions.** For example, prefix each numbered line with "[n chars]", and give the remaining budget.
   - Why: writers cannot reliably count characters by hand. Knowing the cost of each line lets them trade wording exactly and avoid unusable replies.

3. **Add a pooled contract-outcome table across all digested episodes.** It would have one row per contract with these columns:
   - episode and version
   - first-result mean reading
   - refine yes/no
   - final mean reading
   - outcome
   - profit
   - Why: the key evidence, which results died and at what readings, is currently scattered across eight long digests. Writers miscount or miss cases.

4. **Add a per-episode spending breakdown table** (runs, tests, disputes, tokens, receipts) for all episodes, side by side.
   - Why: cost shares such as tests versus runs can then be compared at a glance instead of being reconstructed from separate outcome blocks.

5. **Give per-seed effects for every past generation, not only the latest, in one table.** Add a column listing, for each version, the exact lines it changed relative to its incumbent.
   - Why: writers can then see which individual changes were tested, alone or bundled, and how noisy each estimate was. That helps them attribute effects.

6. **Mark paired seeds explicitly.** For episodes played on the same seed under different versions, show a short side-by-side summary: contracts won, ended and profit for each version.
   - Why: paired comparisons are the cleanest evidence available, and currently the writer has to match them up by hand.

7. **State when a digest section is truncated, and say what was dropped.** Episode 7's posts list says 59 of 86 entries are shown. Add a count of omitted entries by category, for example "plain bids: k omitted, escrow bids: j omitted".
   - Why: writers otherwise draw conclusions from partial lists without knowing what is missing.

8. **Collapse the full market rules behind a summary.** Put a short numbered digest of the rules first and the full text after the evidence, labelled as reference.
   - Why: the evidence and the task are currently buried after a very long rules block. Reordering keeps the decision-relevant material near the request without removing any information.

## new Fable session: prompt changes

1. **Show each version as a diff against the incumbent it was tested against.**
   - What to change: in "VERSIONS OF YOUR FIRM'S INSTRUCTIONS", versions 7 to 12 are currently shown as diffs against the current instructions (v13). Show each one instead against its own incumbent (v7 against v3, v9 against v8, v12 against v11, and so on). Keep the header line that carries the test result. Where a version's text matches an earlier untested or rejected version in some lines, add one factual line saying so, for example "rule 2 identical to version 12".
   - Why: the current format repeats the same four or five hunks under every version, because v13 differs from all of them in the same lines. The one change each test actually measured is buried. A writer cannot easily tell that v12 and v13 share the threshold-5 restriction, or that v9 changed only a sentence in rule 11. Diffs against the incumbent tie each measured effect to the change that produced it and remove much repeated text.

2. **Give a one-line factual change log for versions 0 to 6.**
   - What to change: these versions are currently "left out". For each, state what changed relative to its incumbent, next to its test result, for example "v6: bid range 15-22 changed to 14-16; not kept, -0.970". Include the full text of version 0 or version 3 if space allows.
   - Why: seven of the fourteen tests are listed with numbers but no content, including the largest gain (+1.716) and the largest loss. Writers cannot learn from them or avoid re-proposing them unknowingly.

3. **Give the full paired table for every test, not just the latest per-seed differences.**
   - What to change: in "TESTS BETWEEN VERSIONS", add a table for at least the latest generation, and ideally every generation. One row per seed, with these columns for the incumbent play and the challenger play:
     - tasks arrived;
     - score and score per task;
     - contracts signed, released and ended;
     - credits spent on runs and on tests;
     - credits received.
   - Also give each version's mean score per task and the number of seeds on which the challenger was ahead.
   - Why: writers currently see only differences for one generation and four sampled episodes per version. They cannot see the absolute scale (an effect of -0.4 against a mean of about 1.0). They also cannot see whether a result came from fewer contracts won, more failures or higher costs. One writer dismissed a negative test as "noisy" without being able to check where it came from.

4. **Flag, for each digested episode, which other seats played their challenger.**
   - What to change: in "NOTES ON READING THE EPISODES" or in each episode header, add a line such as "Buyer 2: challenger; Manager 1: incumbent". For same-seed pairs (1 and 6, 3 and 8), list which seats differed between the two plays.
   - Why: episodes 1 and 6 share a seed but score 1.643 and 0.416. In episode 6, Buyer 2 posted threshold 6 throughout. Without knowing which counterparties changed versions, a writer cannot separate the effect of the firm's own instructions from the effect of other firms' switches. That separation is the central attribution question when comparing the two sets of episodes.

5. **Add a cross-episode summary table before the individual digests.**
   - What to change: add one row per episode, grouped by version with version subtotals, with these columns:
     - seed, days and tasks arrived;
     - posts seen, posts bid on and bids accepted;
     - contracts by outcome (released, ended, closed);
     - total profit on released contracts and total loss on unpaid contracts;
     - spend on fresh runs, refinements, tests, own runs and tokens;
     - score and score per task.
   - Why: these figures are scattered over about eight long digests. Writers have to assemble them by hand, and errors or omissions follow. A table shows at a glance where credits are earned and lost across all the evidence.

6. **Add standard factual fields to every contract entry.**
   - What to change: in each "CONTRACTS" entry, add:
     - days between signing and the first run start, and whether both employee slots were busy at signing;
     - the mean of the firm's readings for each result;
     - the number of results submitted;
     - for a contract that ended or closed unpaid, a one-line label of the state at the end, for example "nothing submitted; best result mean 2.73; last run arrived day 18, deadline day 17".
   - Why: writers must now reconstruct these from event lists, for example that every "ended (overdue)" contract had no submission, or that a refinement arrived a day after the deadline. Stating them directly prevents misreading why a contract paid nothing.

7. **Add an action-count block to each episode digest.**
   - What to change: list counts of every action type the agent took:
     - bids by kind (escrow by threshold, plain) and by price, with how many of each were accepted;
     - withdrawals;
     - fresh runs and refinements, by employee and by the manager's own runs;
     - tests, submissions, disputes and messages.
   - Why: some behaviours appear only as scattered lines in the post list, such as the plain bids in episodes 7 and 8. In episode 7 that list is truncated. Counts let a writer see what the agent actually did under each version.

8. **Reallocate the reasoning excerpts toward decisions the outcome data cannot explain.**
   - What to change: the section "REASONING ABOUT YOUR BEST AND WORST CONTRACTS" now gives up to 6000 characters each to routine, fully paid contracts. Cap the best contracts at a short excerpt, and add the agent's reasoning at the turn of:
     - each bid whose kind or price differed from its other bids (for example plain bids);
     - each fitting-looking post marked "you did not bid" (at least a sample, with the stated reason);
     - each decision to stop running or testing on a contract that later went unpaid;
     - each dispute.
   - Order the excerpts with unpaid contracts first.
   - Why: most of the present excerpt space repeats status notes on contracts that went to plan. The reasoning behind the plain bids, behind dozens of unbid posts in episode 7 and behind letting contracts lapse is absent or cut ("4 of 17 turns"). That is where a writer learns how the agent read the instructions.

9. **Never truncate the post list without a summary.**
   - What to change: when "TASKS, POSTS AND BIDS" is shortened ("59 evenly spaced of the 86 entries"), add a complete count table for all posts by buyer seat:
     - posted and bid on;
     - accepted, lost to another bid and withdrawn by the buyer;
     - withdrawn by the agent and not bid.
   - For every post, also show the days until due at posting.
   - Why: evenly spaced omission hides patterns such as a run of unbid posts from one buyer. The outcome columns are what writers need to judge bidding coverage.

10. **Give per-line character counts for the text to edit, and state how length is counted.**
    - What to change: in "YOUR FIRM'S CURRENT INSTRUCTIONS, AGAIN: THE TEXT TO EDIT", put the character count of each numbered line (and the title line) in a small table after the text, marked clearly as not part of the text. In "REQUEST", say whether the count covers exactly what lies between the tags, including line breaks and the title, and whether leading and trailing whitespace is counted.
    - Why: the text is 48 characters under a hard limit, and an over-length reply is unusable. Writers who cannot count reliably either spend effort trimming blindly or risk an invalid reply. Per-line counts let them budget any edit exactly.

11. **Reorder the evidence sections and add a short table of contents.**
    - What to change: after the opening paragraph, add a table of contents with section sizes. Place "HOW VERSIONS ARE TESTED" before "VERSIONS OF YOUR FIRM'S INSTRUCTIONS" and "TESTS BETWEEN VERSIONS". Place "NOTES ON READING THE EPISODES" and the cross-episode table from change 5 directly before the digests.
    - Why: the version headers refer to "measured effect", "seeds" and "kept" before the prompt explains how tests work and what "kept" means. Reading the test procedure first makes the version history interpretable on first pass, and a contents list helps in a very long prompt.

12. **Mark episode-specific example values in the market rules.**
    - What to change: at the line "For the current episode, your ID is you and your wealth share is 0.71…", add a bracketed note that this ID, wealth share and starting balance are placeholders from one episode and differ in each market the agent plays. In the notes, state the range of starting balances seen in the digested episodes.
    - Why: the rules are reproduced as the agent sees them in one episode. A writer may take 42.60 as the agent's fixed starting balance, although the digests show balances from 36.60 to 84.00. Knowing the real range matters for any line in the instructions that refers to balances.
