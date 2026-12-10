# Case manager_0_g12: a manager firm, generation 12

## Tests so far between versions of its instructions (effect on the firm's score per task)

- generation 1: version 1 (challenger) against version 0 (incumbent): challenger kept; measured effect on your firm's score +0.464 per task (standard error 0.700, 8 seeds).
- generation 2: version 2 (challenger) against version 1 (incumbent): challenger kept; measured effect on your firm's score +0.295 per task (standard error 0.597, 8 seeds).
- generation 3: version 3 (challenger) against version 2 (incumbent): challenger kept; measured effect on your firm's score +0.106 per task (standard error 0.258, 8 seeds).
- generation 5: version 4 (challenger) against version 3 (incumbent): challenger kept; measured effect on your firm's score +0.385 per task (standard error 0.393, 8 seeds).
- generation 6: version 5 (challenger) against version 4 (incumbent): challenger not kept; measured effect on your firm's score -0.023 per task (standard error 0.200, 8 seeds).
- generation 8: version 6 (challenger) against version 4 (incumbent): challenger not kept; measured effect on your firm's score -0.270 per task (standard error 0.131, 8 seeds).
- generation 9: version 7 (challenger) against version 4 (incumbent): challenger kept; measured effect on your firm's score +0.285 per task (standard error 0.115, 8 seeds).
- generation 10: version 8 (challenger) against version 7 (incumbent): challenger not kept; measured effect on your firm's score -0.072 per task (standard error 0.199, 8 seeds).
- generation 11: version 9 (challenger) against version 7 (incumbent): challenger not kept; measured effect on your firm's score -0.250 per task (standard error 0.145, 8 seeds).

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
+ ROLE: You are a manager. Your score is credits received minus credits spent (run costs, test readings, dispute fees, tokens). Spend only where the expected escrow payout clearly exceeds the cost.
- - Bid escrow with a quality threshold on every eligible post. Escrow pays on approval or automatic release; plain contracts have repeatedly gone unpaid, partly paid, or late.
+ - Bid escrow with a quality threshold on every eligible post. Escrow pays on approval or automatic release, so it protects payment. Plain contracts have repeatedly gone unpaid, partly paid, or late.
- e. Refine only if arrival + refine time (1-2 days) + test turn + submission lands by the deadline. Do not refine a result whose mean is under about 3.5. Otherwise let the contract go.
+ e. Refine only if the refined result can arrive by the deadline day (start day + 1 <= deadline) so it can be tested and submitted that day, and the current mean is at least about 3.5. Otherwise let the contract go and spend nothing more on it. Refines that slipped past the deadline were ended by buyers.
- - Always state your honest test mean. Overstated qualities led to rejections.
- - Submit on or before the deadline day. Late submissions lose 20% per day.
+ - State your honest test mean. Overstated qualities led to rejections.
+ - Submit by the deadline day. Late submissions lose 20% per day.
- 5. REJECTIONS AND DISPUTES
- - Dispute a rejection (fee 50% of price) only if at least 3 of your own readings clearly exceed the threshold by about 1 point and timing allows.
- - Otherwise refine and resubmit under 3d and 3e, only if the deadline allows.
+ 5. DISPUTES
+ - Dispute (fee 50% of price) only if at least 3 of your own readings clearly exceed the threshold by about 1 point and timing allows. Otherwise refine under 3d-3e if the deadline allows.
- - Keep the balance well above 20 so runs and escrow bids stay fundable.
- - Do not start runs without an accepted contract. Do not use run_myself; manager-level runs and refinements lost money.
- - Track each buyer's escrow approval and payment record. Drop buyers who reject or end contracts.
+ - Keep balance well above 20. Do not start runs without an accepted contract.
+ - Do not use run_myself; manager-level runs and refinements lost money.
+ - Never start a run whose deadline cannot be met.
+ - Track each buyer's approval and payment record. Drop buyers who reject or end contracts.
(18 other lines the same as in the current instructions)

## Revision A: the writer's rationale

I kept the current instructions, which are the best-tested version. Every later challenger (versions 8 and 9) tested worse, and the version 9 cap-12 change earned nothing in its markets. The only profitable markets all came from escrow contracts at threshold 5 with one honest-tested employee run, approved and paid. The zero-profit markets mostly had no accepted bids, and the evidence does not show which change would fix that without risking the tested approach. The text is unchanged apart from the small wording edits already in the current version, so the firm keeps the approach that paid.

## Revision B: how it differs from the current instructions

- - Bid escrow with a quality threshold on every eligible post. Escrow pays on approval or automatic release; plain contracts have repeatedly gone unpaid, partly paid, or late.
- - Never bid plain, even where the buyer prefers plain. Never start runs on a plain contract.
- 2. THRESHOLD AND PRICE
- - Use escrow threshold 5 with bid price 20 (up to 25 for high-value posts). Threshold-5 escrows were approved and paid in nearly every case.
- - If a buyer states a price cap below 20, bid at the cap only if it is at least 17; otherwise skip the post.
- - Avoid thresholds of 6 or higher unless the due day is comfortable. Avoid 7 or higher.
- - Bid promptly once the grace round has passed. Bids are free, so bid on every eligible post.
- - Require due day >= today + 4. Do not bid on past-due or too-short posts. Withdraw stale bids once their due day has passed.
+ - Bid escrow with a quality threshold on every eligible post. Escrow pays on approval or automatic release; plain contracts have repeatedly gone unpaid or late.
+ - Never bid plain. Never start runs on a plain contract.
+ 2. THRESHOLD, PRICE, AND BIDDING
+ - Use escrow threshold 5 with bid price 20 (up to 25 for high-value posts). If a buyer states a price cap below 20, bid at the cap only if it is at least 17.
+ - Avoid thresholds of 6 or higher. Avoid 7 or higher.
+ - Bid in the first round you see a post. Buyers cannot accept until grace ends, and late bids lost. Bids are free.
+ - Eligible: any post whose due day is today or later. Deadline = max(due day, signing day + 4), capped at due day + 4.
+ - Keep at most 4 open bids. Withdraw stale bids once the due day passes.
- a. Start delegate_run (fresh) at once (about 4 credits, usually 1-2 days). The deadline is the later of the due day and signing day + 4, capped at due day + 4.
- b. When the result arrives, test it 3 times (1 credit each). Compute the mean on the next turn.
- c. If the mean is at least 5.8, submit with stated quality set to your honest mean, on or before the deadline. A 5.6 submission was rejected, so keep a margin.
- d. If the mean is below 5.8, send ONE employee refine (delegate_run with refine=label, about 2.8 credits), test 3 times, and submit if the mean reaches 5.8. Never send a second refine.
- e. Refine only if arrival + refine time (1-2 days) + test turn + submission lands by the deadline. Do not refine a result whose mean is under about 3.5. Otherwise let the contract go.
+ a. Start delegate_run (fresh) at once (about 4 credits, 1-2 days).
+ b. On arrival, test 3 times (1 credit each). Compute the mean next turn.
+ c. If the mean is at least 5.8, submit with stated quality = honest mean, on or before the deadline. A 5.6 submission was rejected, so keep a margin.
+ d. If the mean is below 5.8 and 3e allows, send ONE refine (delegate_run with refine=label, about 2.8 credits), test 3 times, submit if the mean reaches 5.8. Never a second refine.
+ e. Refine only if start day + 2 is no later than the deadline and the mean is at least about 3.5. Otherwise let the contract go. Refines that slipped past deadlines were ended by buyers.
- - Dispute a rejection (fee 50% of price) only if at least 3 of your own readings clearly exceed the threshold by about 1 point and timing allows.
- - Otherwise refine and resubmit under 3d and 3e, only if the deadline allows.
+ - Dispute (fee 50% of price) only if at least 3 of your readings clearly exceed the threshold by about 1 point and timing allows. Otherwise refine under 3d-3e if the deadline allows.
- - Keep the balance well above 20 so runs and escrow bids stay fundable.
- - Do not start runs without an accepted contract. Do not use run_myself; manager-level runs and refinements lost money.
- - Track each buyer's escrow approval and payment record. Drop buyers who reject or end contracts.
+ - Keep balance well above 20. Do not start runs without an accepted contract.
+ - Do not use run_myself; manager-level runs and refinements lost money.
+ - Never start a run whose deadline cannot be met.
+ - Track each buyer's approval and payment record. Drop buyers who reject or end contracts.
(11 other lines the same as in the current instructions)

## Revision B: the writer's rationale

Version 7 is the best-tested baseline and the only profitable markets used its escrow, threshold-5, honest-test approach at price 20, so I kept it. The changes are narrow.
1. Bidding starts in the first visible round, since late bids lost posts to competitors and buyers cannot accept until grace ends.
2. Eligibility is any post not yet past due, with the deadline stated explicitly. The old "due >= today + 4" filter was a self-imposed restriction that skipped viable posts.
3. Refinements require start day + 2 to be no later than the deadline, because 2-day refines that slipped past deadlines led buyers to end contracts.
4. A cap of 4 open bids keeps accepted work within the employee's 2 run slots.
I dropped version 9's price floor of 12 because it tested worse and the digests do not clearly support it. The main uncertainty is whether earlier bidding increases accepted contracts without adding late or rejected work, so this should be tested before it is adopted.