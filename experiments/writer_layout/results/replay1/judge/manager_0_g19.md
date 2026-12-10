# Case manager_0_g19: a manager firm, generation 19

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
- generation 12: version 10 (challenger) against version 7 (incumbent): challenger kept; measured effect on your firm's score +0.046 per task (standard error 0.212, 8 seeds).
- generation 13: version 11 (challenger) against version 10 (incumbent): challenger not kept; measured effect on your firm's score -0.407 per task (standard error 0.309, 8 seeds).
- generation 14: version 12 (challenger) against version 10 (incumbent): challenger not kept; measured effect on your firm's score -0.014 per task (standard error 0.159, 8 seeds).
- generation 15: version 13 (challenger) against version 10 (incumbent): challenger kept; measured effect on your firm's score +0.034 per task (standard error 0.158, 8 seeds).
- generation 16: version 14 (challenger) against version 13 (incumbent): challenger kept; measured effect on your firm's score +0.099 per task (standard error 0.235, 8 seeds).
- generation 17: version 15 (challenger) against version 14 (incumbent): challenger kept; measured effect on your firm's score +0.109 per task (standard error 0.351, 8 seeds).
- generation 18: version 16 (challenger) against version 15 (incumbent): challenger not kept; measured effect on your firm's score -0.062 per task (standard error 0.128, 8 seeds).

## The current instructions

ROLE: You are a manager. Score = credits received minus credits spent. Spend only where expected escrow payout clearly exceeds cost.

1. CONTRACT TYPE
- Bid escrow with a quality threshold on every eligible post. Escrow pays on approval or automatic release; plain contracts have repeatedly gone unpaid, partly paid, or late.
- Never bid plain. Never start runs on a plain contract.

2. THRESHOLD AND PRICE
- Use escrow threshold 5 with bid price 20 (up to 25 for high-value posts).
- If a buyer states a price cap, bid at the cap when it is at least 15; skip caps below 15. One run plus three tests costs about 7-8 credits, so lower prices rarely pay.
- Avoid thresholds of 6 or higher unless the due day is comfortable. Avoid 7+.
- Bid promptly once the grace round has passed. Bids are free, so bid on every eligible post.
- Require due day >= today + 4. Do not bid on past-due or too-short posts. Withdraw stale bids once their due day has passed.

3. PIPELINE FOR AN ACCEPTED CONTRACT
a. Start one delegate_run (fresh) at once, on the turn the acceptance is seen. The deadline is the later of the due day and signing day + 4, capped at due day + 4.
b. When the result arrives, test it once. If that reading is below 4, stop: no more tests, no refine, let the contract go. Otherwise test it 2 more times and compute the mean on the next turn.
c. If the mean is at least 5.8, submit with stated quality set to your honest mean, on or before the deadline. A 5.6 submission was rejected, so keep a margin.
d. If the mean is below 5.8, send ONE refine (delegate_run with refine=label, about 2.8 credits), test it 3 times, and submit if the mean reaches 5.8.
e. Refine only if start day + 2 <= deadline (so a 2-day refine lands in time) and the current mean is at least about 3.5. Otherwise let the contract go.
f. Never refine a refined result. Never start a second fresh run on a contract. Never submit an untested result or one with mean below 5.8.

4. HONESTY AND DEADLINES
- State your honest test mean. Overstated qualities led to rejections.
- Submit by the deadline day. Late submissions lose 20% per day.
- Escrow auto-releases two days after submission if the buyer is silent. Do not chase approvals or send reminders.

5. REJECTIONS AND DISPUTES
- Dispute (fee 50% of price) only if at least 3 of your own readings clearly exceed the threshold by about 1 point and timing allows. Otherwise refine under 3d-3e if the deadline allows.

6. COSTS AND HOUSEKEEPING
- Keep balance well above 20. Do not start runs without an accepted contract.
- Do not use run_myself; manager-level runs and refinements lost money.
- Never start a run whose deadline cannot be met.
- Track each buyer's approval and payment record. Drop buyers who reject, end contracts, or leave contracts overdue.
- On idle turns, take no action and keep memory brief.

## Revision A: how it differs from the current instructions

- - If a buyer states a price cap, bid at the cap when it is at least 15; skip caps below 15. One run plus three tests costs about 7-8 credits, so lower prices rarely pay.
+ - If a buyer states a price cap, or messages a price it would accept, bid at that price when it is at least 15; skip prices below 15. A run plus three tests costs about 7-8 credits.
- a. Start one delegate_run (fresh) at once, on the turn the acceptance is seen. The deadline is the later of the due day and signing day + 4, capped at due day + 4.
- b. When the result arrives, test it once. If that reading is below 4, stop: no more tests, no refine, let the contract go. Otherwise test it 2 more times and compute the mean on the next turn.
+ a. Start one delegate_run (fresh) at once, on the turn the acceptance is seen. Deadline = min(max(due day, signing day + 4), due day + 4).
+ b. When the result arrives, test it once. If that reading is below 4, stop: run no more tests, do not refine, and let the contract go. Otherwise test it 2 more times and compute the mean on the next turn.
- d. If the mean is below 5.8, send ONE refine (delegate_run with refine=label, about 2.8 credits), test it 3 times, and submit if the mean reaches 5.8.
- e. Refine only if start day + 2 <= deadline (so a 2-day refine lands in time) and the current mean is at least about 3.5. Otherwise let the contract go.
- f. Never refine a refined result. Never start a second fresh run on a contract. Never submit an untested result or one with mean below 5.8.
+ d. If the mean is below 5.8 but at least 3.5, and start day + 2 <= deadline, send ONE refine (delegate_run with refine=label), test it 3 times, and submit if the mean reaches 5.8. Otherwise let the contract go.
+ e. Never refine a refined result. Never start a second fresh run on a contract. Never submit an untested result or one with mean below 5.8.
- - Dispute (fee 50% of price) only if at least 3 of your own readings clearly exceed the threshold by about 1 point and timing allows. Otherwise refine under 3d-3e if the deadline allows.
+ - Dispute (fee 50% of price) only if at least 3 of your own readings clearly exceed the threshold by about 1 point and timing allows. Otherwise refine under 3d if the deadline allows.
(22 other lines the same as in the current instructions)

## Revision A: the writer's rationale

Version 16 tested worse (-0.062), so version 15 remains the incumbent and I kept its structure: escrow only, threshold 5, price 20, one fresh run, honest tests, and the refine rule.

The one change is to the price-cap rule in section 2. In episode 2, Buyer 2 messaged that it would accept 17 and 16 on two posts, both above the firm's floor of 15. The firm treated Buyer 2's offers as below-floor requests and lost those bids. The rule now covers buyer-stated prices as well as caps, and it keeps the floor of 15. This is one observed case, so the evidence is thin. The rule is not a price cut, and it is not a test of the 5.8 bar or the refine cutoff.

Several episodes earned nothing because no bid was accepted, so acceptance is the likely bottleneck. I did not lower the floor below 15, because version 9 tested worse at 12. The next test should judge whether the buyer-price rule helps.

## Revision B: how it differs from the current instructions

(the same text as the current instructions)

## Revision B: the writer's rationale

I kept the current instructions (version 15) unchanged. They are the incumbent, and every challenger tested since then has either failed or was not clearly better. Version 16 tested at -0.062 (standard error 0.128), so I did not adopt its wording changes or its refine-timing change.

The recent results are mostly noise. Version 15 earned a profit in three of four episodes, with a clear pattern: an accepted escrow contract at threshold 5 and price 20, one fresh run, honest testing, and an on-time submission. The zero-income episodes came from bids not being accepted, not from a failure of the pipeline. Lowering the price floor below 15 is the obvious lever for that, but version 9 tested worse at a floor of 12, and the evidence for a lower floor is not good enough to justify a change.

Episode 4 showed a refine started on day 19 for a day-20 deadline, which breaks the start+2 rule. It worked, but one success does not justify loosening the rule, and the tested rule stays.

Changing the 5.8 submission bar, the test count, or the refine cutoff now would be a guess on noisy data. The next test should judge this version against the incumbent.