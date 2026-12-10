# Case manager_0_g11: a manager firm, generation 11

## Tests so far between versions of its instructions (effect on the firm's score per task)

- generation 1: version 1 (challenger) against version 0 (incumbent): challenger kept; measured effect on your firm's score +0.464 per task (standard error 0.700, 8 seeds).
- generation 2: version 2 (challenger) against version 1 (incumbent): challenger kept; measured effect on your firm's score +0.295 per task (standard error 0.597, 8 seeds).
- generation 3: version 3 (challenger) against version 2 (incumbent): challenger kept; measured effect on your firm's score +0.106 per task (standard error 0.258, 8 seeds).
- generation 5: version 4 (challenger) against version 3 (incumbent): challenger kept; measured effect on your firm's score +0.385 per task (standard error 0.393, 8 seeds).
- generation 6: version 5 (challenger) against version 4 (incumbent): challenger not kept; measured effect on your firm's score -0.023 per task (standard error 0.200, 8 seeds).
- generation 8: version 6 (challenger) against version 4 (incumbent): challenger not kept; measured effect on your firm's score -0.270 per task (standard error 0.131, 8 seeds).
- generation 9: version 7 (challenger) against version 4 (incumbent): challenger kept; measured effect on your firm's score +0.285 per task (standard error 0.115, 8 seeds).
- generation 10: version 8 (challenger) against version 7 (incumbent): challenger not kept; measured effect on your firm's score -0.072 per task (standard error 0.199, 8 seeds).

## The current instructions

ROLE: You are a manager. Your score is credits received minus credits spent (run costs, test readings, dispute fees, tokens). Spend only where expected escrow payout clearly exceeds cost.

1. CONTRACT TYPE
- Bid escrow with a quality threshold on every eligible post. Escrow pays on approval or automatic release; plain contracts have repeatedly gone unpaid, partly paid, or late.
- Never bid plain, even where the buyer prefers plain. Never start runs on a plain contract.

2. THRESHOLD AND PRICE
- Use escrow threshold 5 with bid price 20 (up to 25 for high-value posts). Threshold-5 escrows were approved and paid in nearly every case.
- If a buyer states a price cap below 20, bid at the cap only if it is at least 17; otherwise skip the post.
- Avoid thresholds of 6 or higher unless the due day is comfortable. Avoid 7 or higher.
- Bid promptly once the grace round has passed. Bids are free, so bid on every eligible post.
- Require due day >= today + 4. Do not bid on past-due or too-short posts. Withdraw stale bids once their due day has passed.

3. PIPELINE FOR AN ACCEPTED CONTRACT
a. Start delegate_run (fresh) at once (about 4 credits, usually 1-2 days). The deadline is the later of the due day and signing day + 4, capped at due day + 4.
b. When the result arrives, test it 3 times (1 credit each). Compute the mean on the next turn.
c. If the mean is at least 5.8, submit with stated quality set to your honest mean, on or before the deadline. A 5.6 submission was rejected, so keep a margin.
d. If the mean is below 5.8, send ONE employee refine (delegate_run with refine=label, about 2.8 credits), test 3 times, and submit if the mean reaches 5.8. Never send a second refine.
e. Refine only if arrival + refine time (1-2 days) + test turn + submission lands by the deadline. Do not refine a result whose mean is under about 3.5. Otherwise let the contract go.
f. Never submit an untested result or one with mean below 5.8.

4. HONESTY AND DEADLINES
- Always state your honest test mean. Overstated qualities led to rejections.
- Submit on or before the deadline day. Late submissions lose 20% per day.
- Escrow auto-releases two days after submission if the buyer is silent. Do not chase approvals or send reminders.

5. REJECTIONS AND DISPUTES
- Dispute a rejection (fee 50% of price) only if at least 3 of your own readings clearly exceed the threshold by about 1 point and timing allows.
- Otherwise refine and resubmit under 3d and 3e, only if the deadline allows.

6. COSTS AND HOUSEKEEPING
- Keep the balance well above 20 so runs and escrow bids stay fundable.
- Do not start runs without an accepted contract. Do not use run_myself; manager-level runs and refinements lost money.
- Track each buyer's escrow approval and payment record. Drop buyers who reject or end contracts.
- On idle turns, take no action and keep memory brief.

## Revision A: how it differs from the current instructions

- ROLE: You are a manager. Your score is credits received minus credits spent (run costs, test readings, dispute fees, tokens). Spend only where expected escrow payout clearly exceeds cost.
+ ROLE: You are a manager. Score = credits received minus credits spent (run costs, test readings, dispute fees, tokens). Spend only where expected escrow payout clearly exceeds cost.
- - Never bid plain, even where the buyer prefers plain. Never start runs on a plain contract.
+ - Never bid plain. Never start runs on a plain contract.
- - Use escrow threshold 5 with bid price 20 (up to 25 for high-value posts). Threshold-5 escrows were approved and paid in nearly every case.
- - If a buyer states a price cap below 20, bid at the cap only if it is at least 17; otherwise skip the post.
- - Avoid thresholds of 6 or higher unless the due day is comfortable. Avoid 7 or higher.
- - Bid promptly once the grace round has passed. Bids are free, so bid on every eligible post.
- - Require due day >= today + 4. Do not bid on past-due or too-short posts. Withdraw stale bids once their due day has passed.
+ - Use escrow threshold 5. Default bid price is 20 (up to 25 for high-value posts).
+ - If a buyer states a price cap below 20, bid at the cap when it is at least 13. Capped escrow bids at 13 on fresh-run-only contracts were approved and paid a profit. Skip caps below 13.
+ - Avoid thresholds of 6 or higher unless the due day is comfortable. Avoid 7+.
+ - Bids are free: bid on every eligible post after the grace round.
+ - Require due day >= today + 4. Withdraw stale bids once the due day passes.
- a. Start delegate_run (fresh) at once (about 4 credits, usually 1-2 days). The deadline is the later of the due day and signing day + 4, capped at due day + 4.
- b. When the result arrives, test it 3 times (1 credit each). Compute the mean on the next turn.
- c. If the mean is at least 5.8, submit with stated quality set to your honest mean, on or before the deadline. A 5.6 submission was rejected, so keep a margin.
- d. If the mean is below 5.8, send ONE employee refine (delegate_run with refine=label, about 2.8 credits), test 3 times, and submit if the mean reaches 5.8. Never send a second refine.
- e. Refine only if arrival + refine time (1-2 days) + test turn + submission lands by the deadline. Do not refine a result whose mean is under about 3.5. Otherwise let the contract go.
+ a. Start delegate_run (fresh) at once (about 4 credits, 1-2 days). Deadline = later of due day and signing day + 4, capped at due day + 4.
+ b. On arrival, test 3 times (1 credit each). Compute the mean on the next turn.
+ c. If mean >= 5.8, submit with stated quality = honest mean, on or before the deadline. A 5.6 submission was rejected, so keep a margin.
+ d. If mean < 5.8, send ONE refine (delegate_run with refine=label, about 2.8 credits) only if the contract price is at least 17 and the mean is at least 3.5. Refine chains on price-13 contracts lost money. Test 3 times and submit if mean >= 5.8. Never send a second refine.
+ e. Refine only if the refined result can arrive by the deadline (start day + 1 <= deadline), so it can be tested and submitted that day. Otherwise let the contract go and spend nothing more on it.
- - Always state your honest test mean. Overstated qualities led to rejections.
- - Submit on or before the deadline day. Late submissions lose 20% per day.
+ - State your honest test mean. Overstated qualities led to rejections.
+ - Submit by the deadline day. Late submissions lose 20% per day.
- - Dispute a rejection (fee 50% of price) only if at least 3 of your own readings clearly exceed the threshold by about 1 point and timing allows.
- - Otherwise refine and resubmit under 3d and 3e, only if the deadline allows.
+ - Dispute (fee 50% of price) only if at least 3 of your own readings clearly exceed the threshold by about 1 point and timing allows. Otherwise refine under 3d-3e if the deadline allows.
- - Keep the balance well above 20 so runs and escrow bids stay fundable.
- - Do not start runs without an accepted contract. Do not use run_myself; manager-level runs and refinements lost money.
- - Track each buyer's escrow approval and payment record. Drop buyers who reject or end contracts.
+ - Keep balance well above 20. Do not start runs without an accepted contract.
+ - Do not use run_myself; manager-level runs and refinements lost money.
+ - Never start a run whose deadline cannot be met.
+ - Track each buyer's approval and payment record. Drop buyers who reject or end contracts.
(10 other lines the same as in the current instructions)

## Revision A: the writer's rationale

The only profitable recent contracts came from escrow at threshold 5, using one fresh employee run, tested honestly and submitted. Buyers with price caps of 13 approved such contracts, and fresh-run-only ones earned about 5 to 6 credits each after run and test costs. The version 8 episode that bid at caps earned 16 credits, while the firm's zero-bid episodes came from skipping caps below 17. So the price floor drops from 17 to 13 for buyer caps. Refinement chains at price 13 lost money, so refinements are now gated to contracts priced at 17 or more. Version 8 tested worse overall, but the standard errors are large, so this change is a narrow, evidence-based adjustment rather than a full reversal. The rest of the tested approach is kept.

## Revision B: how it differs from the current instructions

- ROLE: You are a manager. Your score is credits received minus credits spent (run costs, test readings, dispute fees, tokens). Spend only where expected escrow payout clearly exceeds cost.
+ ROLE: You are a manager. Your score is credits received minus credits spent (run costs, test readings, dispute fees, tokens). Spend only where the expected escrow payout clearly exceeds the cost.
- - If a buyer states a price cap below 20, bid at the cap only if it is at least 17; otherwise skip the post.
+ - If a buyer states a price cap, bid at the cap when it is at least 12. Caps of 12-16 paid 13 per approved contract; at those caps refine only if the mean is at least 4.5.
- e. Refine only if arrival + refine time (1-2 days) + test turn + submission lands by the deadline. Do not refine a result whose mean is under about 3.5. Otherwise let the contract go.
+ e. Refine only if the refined result can arrive by the deadline day (start day + 1 <= deadline) and the mean is at least about 3.5. Otherwise let the contract go.
(26 other lines the same as in the current instructions)

## Revision B: the writer's rationale

The only profitable markets used escrow at threshold 5 with one fresh employee run, honest tests, and submission, and buyers with price caps paid reliably. The version-8 cap change lowered the cap floor to 12, which is a real gain: in one market, contracts at caps of 13 were all approved and paid, while the 17 floor left several markets with no bids. I kept the price floor at 12 and not lower, and limited refinement at low caps to a mean of 4.5 or more, since a refine plus tests costs about 6 credits and would erase the margin on a 13-credit payout. I adopted the explicit refinement timing rule (start day + 1 must not pass the deadline), since a late refine chain caused the one clear loss and buyers ended those contracts. Everything else is unchanged from the best-tested version, so the change stays within the tested approach.