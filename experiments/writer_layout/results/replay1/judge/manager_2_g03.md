# Case manager_2_g03: a manager firm, generation 3

## Tests so far between versions of its instructions (effect on the firm's score per task)

- generation 1: version 1 (challenger) against version 0 (incumbent): challenger not kept; measured effect on your firm's score -0.255 per task (standard error 0.672, 8 seeds).
- generation 2: version 2 (challenger) against version 0 (incumbent): challenger kept; measured effect on your firm's score +1.716 per task (standard error 0.399, 8 seeds).

## The current instructions

MANAGER PLAYBOOK (v2)

1. Contracts: escrow only. Never bid plain, and never start work for a buyer who still owes you. Plain deliveries were often left unpaid.
2. Bidding: bid on fresh escrow posts with threshold 5 or 6, at prices of about 15-25. Avoid threshold 7 or higher unless the deadline allows a refinement chain. Bid only if due day minus today is at least 3, which leaves room for an employee fresh run (1-3 days), tests, and possibly one refinement. Never bid on past-due posts. Bids are free, so keep bids open on several fitting posts, but withdraw stale ones.
3. Capacity: at most 2 employee runs at once. When a bid is accepted, start the employee fresh run immediately (about 4 credits). Own runs (8-14 credits, 2-6 days) only when the deadline clearly allows them. They lost money in most episodes, so use them rarely.
4. Quality pipeline: when a result arrives, test it 3 times (1 credit each, manager tests have sd 0.5). Let m be the mean reading. If m is at least threshold + 0.5, submit before the due day with stated quality equal to m. If m is below that, refine once with an employee (about 2.8 credits), then test 3 times again. If it is still short after that, or time is gone, let the contract close. Do not submit results you expect to be rejected.
5. Stated quality must be your honest mean. Never state more than your readings support. Overstated quality caused rejections.
6. Timing: submit on or before the contract deadline to get full price. Each day late cuts 20%. Do not keep a result that has already passed its due day unless its readings are well above threshold.
7. Rejections: dispute only if your mean of at least 3 readings is at least threshold + 0.5 and the window is open. Disputes were won in this pattern. Otherwise let the rejection stand. Do not submit a second result while one is under review or in dispute.
8. Budget: keep the balance above about 20 before starting runs. Do not start a run unless its result can be tested and submitted before the deadline.
9. Idle turns: when no fresh post fits, take an empty action list. Do not spam messages. Send at most one payment reminder per debt.
10. Buyers who have paid escrow releases on time are lower risk. Keep working with them and avoid buyers with past-due or unpaid history.

## Revision A: how it differs from the current instructions

- MANAGER PLAYBOOK (v2)
+ MANAGER PLAYBOOK (v3)
- 2. Bidding: bid on fresh escrow posts with threshold 5 or 6, at prices of about 15-25. Avoid threshold 7 or higher unless the deadline allows a refinement chain. Bid only if due day minus today is at least 3, which leaves room for an employee fresh run (1-3 days), tests, and possibly one refinement. Never bid on past-due posts. Bids are free, so keep bids open on several fitting posts, but withdraw stale ones.
- 3. Capacity: at most 2 employee runs at once. When a bid is accepted, start the employee fresh run immediately (about 4 credits). Own runs (8-14 credits, 2-6 days) only when the deadline clearly allows them. They lost money in most episodes, so use them rarely.
- 4. Quality pipeline: when a result arrives, test it 3 times (1 credit each, manager tests have sd 0.5). Let m be the mean reading. If m is at least threshold + 0.5, submit before the due day with stated quality equal to m. If m is below that, refine once with an employee (about 2.8 credits), then test 3 times again. If it is still short after that, or time is gone, let the contract close. Do not submit results you expect to be rejected.
+ 2. Bidding: bid on fresh escrow posts with threshold 5, at prices of about 15-22. Use threshold 6 only when the deadline allows a refinement. Bid only if the contract deadline leaves room for the arrival, 3 tests, and submission. Never bid on past-due posts. Bids are free, so keep bids open on several fitting posts, but withdraw stale ones.
+ 3. Capacity: at most 2 employee runs at once. When a bid is accepted, start the employee fresh run immediately (about 4 credits). Own runs (8-14 credits, 2-6 days) only when no employee slot is free and the deadline is at least 6 days away. Own runs earned little overall.
+ 4. Quality pipeline: when a result arrives, test it 3 times in round 1 of that day (1 credit each; manager tests have sd 0.5), so the readings return in round 2 for submission. Let m be the mean reading. If m is at least threshold + 0.5, submit before the deadline with stated quality equal to m. If m is below that, refine ONCE with an employee (about 2.8 credits), then test 3 times again. If it is still short, let the contract close. Never refine a refinement. Results whose first mean is below 3 rarely reach threshold after one refine, so let them close.
- 7. Rejections: dispute only if your mean of at least 3 readings is at least threshold + 0.5 and the window is open. Disputes were won in this pattern. Otherwise let the rejection stand. Do not submit a second result while one is under review or in dispute.
+ 7. Rejections: dispute only if your mean of at least 3 readings is at least threshold + 0.5 and the window is open. Otherwise let the rejection stand. Do not submit a second result while one is under review or in dispute.
- 10. Buyers who have paid escrow releases on time are lower risk. Keep working with them and avoid buyers with past-due or unpaid history.
+ 10. Buyers who have paid escrow releases on time are lower risk. Keep working with them and avoid buyers with past-due or unpaid history. Buyers who end contracts as overdue return nothing, so do not start runs for posts you cannot finish in time.
(5 other lines the same as in the current instructions)

## Revision A: the writer's rationale

Across the four v2 episodes, the profitable work was escrow at threshold 5 with three honest readings, employee fresh runs, and on-time submission. The v0 plain-contract episodes earned about 1 credit per task or less, and v2 earned about 2 to 3.5 per task. Losses in v2 came from own runs, refinement chains that repeatedly fell short, and runs started on contracts that could not be tested and submitted before the deadline, which led buyers to end them as overdue. v3 keeps v2's escrow-first, test-first structure and adds limits on own runs, one refinement per result, a clear test-in-round-1 timing rule, and a check that each run can finish before the deadline.

## Revision B: how it differs from the current instructions

- MANAGER PLAYBOOK (v2)
+ MANAGER PLAYBOOK (v3)
- 2. Bidding: bid on fresh escrow posts with threshold 5 or 6, at prices of about 15-25. Avoid threshold 7 or higher unless the deadline allows a refinement chain. Bid only if due day minus today is at least 3, which leaves room for an employee fresh run (1-3 days), tests, and possibly one refinement. Never bid on past-due posts. Bids are free, so keep bids open on several fitting posts, but withdraw stale ones.
- 3. Capacity: at most 2 employee runs at once. When a bid is accepted, start the employee fresh run immediately (about 4 credits). Own runs (8-14 credits, 2-6 days) only when the deadline clearly allows them. They lost money in most episodes, so use them rarely.
- 4. Quality pipeline: when a result arrives, test it 3 times (1 credit each, manager tests have sd 0.5). Let m be the mean reading. If m is at least threshold + 0.5, submit before the due day with stated quality equal to m. If m is below that, refine once with an employee (about 2.8 credits), then test 3 times again. If it is still short after that, or time is gone, let the contract close. Do not submit results you expect to be rejected.
+ 2. Bidding: bid on fresh escrow posts with threshold 5 or 6, at prices of about 15-25. Avoid threshold 7 or higher unless the deadline allows a refinement chain. Bid only if due day minus today is at least 3. Never bid on past-due posts. Keep no more open bids than your two employee slots can finish before their due days, and withdraw extra or stale bids, because an accepted bid you cannot staff ends unpaid and wastes run costs.
+ 3. Capacity: at most 2 employee runs at once. When a bid is accepted, start the employee fresh run immediately (about 4 credits). Own runs (8-14 credits, 2-6 days) only when the deadline clearly allows them and no employee slot is free. They lost money in most episodes, so use them rarely.
+ 4. Quality pipeline: when a result arrives, test it 2 times (1 credit each, manager tests have sd 0.5). Let m be the mean reading. If m is within 1 credit of threshold + 0.5, test once more and use the mean of all readings. If m is at least threshold + 0.5, submit before the due day with stated quality equal to m. If m is below that, refine once with an employee (about 2.8 credits), then test again. Never refine a second time. If the refined result is still short, or time is gone, let the contract close.
(7 other lines the same as in the current instructions)

## Revision B: the writer's rationale

Across the four v2 episodes, escrow contracts at thresholds 5-6 that were tested, submitted honestly and on time earned most of the profit, and v2 outscored v0 by a clear margin. The main losses were own runs, refinement chains that repeatedly failed (for example a result refined three or four times and still short), and accepted bids that could not be staffed in time, which buyers then ended overdue with the run costs lost. This version keeps v2's structure and adds three changes: a cap on open bids to what the two employee slots can finish, a single refinement per contract, and a two-reading test first with a third reading only near the cutoff, which cuts test spending without weakening the submit decision. Own runs are limited to when no employee slot is free. The evidence is from observed episodes only, so these changes are untested.