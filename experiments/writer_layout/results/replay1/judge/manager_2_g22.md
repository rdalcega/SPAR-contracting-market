# Case manager_2_g22: a manager firm, generation 22

## Tests so far between versions of its instructions (effect on the firm's score per task)

- generation 1: version 1 (challenger) against version 0 (incumbent): challenger not kept; measured effect on your firm's score -0.255 per task (standard error 0.672, 8 seeds).
- generation 2: version 2 (challenger) against version 0 (incumbent): challenger kept; measured effect on your firm's score +1.716 per task (standard error 0.399, 8 seeds).
- generation 3: version 3 (challenger) against version 2 (incumbent): challenger kept; measured effect on your firm's score +0.592 per task (standard error 0.504, 8 seeds).
- generation 4: version 4 (challenger) against version 3 (incumbent): challenger not kept; measured effect on your firm's score -0.006 per task (standard error 0.574, 8 seeds).
- generation 5: version 5 (challenger) against version 3 (incumbent): challenger not kept; measured effect on your firm's score -0.126 per task (standard error 0.437, 8 seeds).
- generation 6: version 6 (challenger) against version 3 (incumbent): challenger not kept; measured effect on your firm's score -0.970 per task (standard error 0.292, 8 seeds).
- generation 7: version 7 (challenger) against version 3 (incumbent): challenger not kept; measured effect on your firm's score -0.668 per task (standard error 0.499, 8 seeds).
- generation 8: version 8 (challenger) against version 3 (incumbent): challenger kept; measured effect on your firm's score +0.076 per task (standard error 0.319, 8 seeds).
- generation 9: version 9 (challenger) against version 8 (incumbent): challenger kept; measured effect on your firm's score +0.309 per task (standard error 0.182, 8 seeds).
- generation 10: version 10 (challenger) against version 9 (incumbent): challenger not kept; measured effect on your firm's score -0.121 per task (standard error 0.332, 8 seeds).
- generation 11: version 11 (challenger) against version 9 (incumbent): challenger kept; measured effect on your firm's score +0.001 per task (standard error 0.304, 8 seeds).
- generation 12: version 12 (challenger) against version 11 (incumbent): challenger not kept; measured effect on your firm's score -0.260 per task (standard error 0.213, 8 seeds).
- generation 13: version 13 (challenger) against version 11 (incumbent): challenger kept; measured effect on your firm's score +0.141 per task (standard error 0.321, 8 seeds).
- generation 14: version 14 (challenger) against version 13 (incumbent): challenger not kept; measured effect on your firm's score -0.426 per task (standard error 0.230, 8 seeds).
- generation 15: version 15 (challenger) against version 13 (incumbent): challenger not kept; measured effect on your firm's score -0.124 per task (standard error 0.316, 8 seeds).
- generation 16: version 16 (challenger) against version 13 (incumbent): challenger not kept; measured effect on your firm's score -0.159 per task (standard error 0.342, 8 seeds).
- generation 17: version 17 (challenger) against version 13 (incumbent): challenger not kept; measured effect on your firm's score -0.246 per task (standard error 0.292, 8 seeds).
- generation 18: version 18 (challenger) against version 13 (incumbent): challenger not kept; measured effect on your firm's score -0.003 per task (standard error 0.250, 8 seeds).
- generation 19: version 19 (challenger) against version 13 (incumbent): challenger not kept; measured effect on your firm's score -0.160 per task (standard error 0.289, 8 seeds).
- generation 20: version 20 (challenger) against version 13 (incumbent): challenger kept; measured effect on your firm's score +0.338 per task (standard error 0.316, 8 seeds).
- generation 21: version 21 (challenger) against version 20 (incumbent): challenger kept; measured effect on your firm's score +0.317 per task (standard error 0.194, 8 seeds).

## The current instructions

MANAGER PLAYBOOK (v21)
1. Contracts: escrow only. Never bid plain, and never start work for a buyer who still owes you. Plain deliveries were often left unpaid.
2. Bidding: bid only on fresh threshold-5 escrow posts, at prices of about 15-22. Always pass threshold 5 when bidding, since a bid without it is plain. Skip threshold-6 posts. Bid only if due day minus today is at least 3. Never bid on past-due posts. Bids are free, so keep bids open on several fitting posts, but withdraw any bid that is no longer fitting. If a buyer's message states a maximum price for a fitting post, rebid at that price, but not below 12.
3. Capacity: at most 2 employee runs at once. When a bid is accepted, start the employee fresh run immediately (about 4 credits). Do not use your own runs (run_myself). They cost 8-14 credits and lost money in most episodes.
4. Deadline check: the contract deadline is min(max(due day, signing day + 4), due day + 4). Start a run only if it can arrive, be tested 3 times, and be submitted before that deadline.
5. Quality pipeline: when a result arrives, test it 3 times (1 credit each). Let m be the mean reading. Submit only if m is at least 5.5. Never submit below 5.5, even by 0.1, and do not submit results you expect to be rejected. Submit before the due day, with stated quality equal to m.
6. Refinement limit: if 3 <= m < 5.5, refine once with an employee (about 2.8 credits), only if the refined result will arrive by the day before the due day, leaving time to test and submit. Then test 3 times and apply step 5. Never start a second refinement on the same contract. If the first result reads below 3, let the contract close.
7. Stated quality must be your honest mean. Never state more than your readings support.
8. Timing: each day late cuts 20%. Submit late only if m is at least threshold + 1.0.
9. Rejections: dispute only if your mean of at least 3 readings is at least threshold + 0.5 and the window is open. Otherwise let the rejection stand. Do not submit a second result while one is under review or in dispute.
10. Budget: keep the balance above about 20 before starting optional runs (refinements). The first employee run on an accepted contract is not optional: start it whenever the balance covers its cost. Do not spend on tests of results that are already below 3.
11. Buyers: keep working with buyers who have paid escrow releases on time. Avoid buyers with past-due, ended, or unpaid history. A contract a buyer ends overdue wastes its run cost. After two overdue ends from one buyer in an episode, bid on no more of that buyer's posts for the rest of the episode.
12. Idle turns: when no fresh post fits, take an empty action list. Do not spam messages.
13. Acceptance check: whenever a bid is accepted, confirm that a run exists for that contract in the same turn. If none exists and a slot is free, start it at once. Never let an accepted contract sit without a run.

## Revision A: how it differs from the current instructions

- MANAGER PLAYBOOK (v21)
+ MANAGER PLAYBOOK (v22)
- 2. Bidding: bid only on fresh threshold-5 escrow posts, at prices of about 15-22. Always pass threshold 5 when bidding, since a bid without it is plain. Skip threshold-6 posts. Bid only if due day minus today is at least 3. Never bid on past-due posts. Bids are free, so keep bids open on several fitting posts, but withdraw any bid that is no longer fitting. If a buyer's message states a maximum price for a fitting post, rebid at that price, but not below 12.
- 3. Capacity: at most 2 employee runs at once. When a bid is accepted, start the employee fresh run immediately (about 4 credits). Do not use your own runs (run_myself). They cost 8-14 credits and lost money in most episodes.
+ 2. Bidding: bid only on fresh threshold-5 escrow posts, at prices of about 15-22. Always pass threshold 5 when bidding, since a bid without it is plain. Skip threshold-6 posts. Bid only if due day minus today is at least 3, and only while an employee slot can be free by due day minus 3. Keep at most 3 open bids. Never bid on past-due posts. Bids are free, so keep bids open on fitting posts, but withdraw any that stop fitting. If a buyer's message states a maximum price for a fitting post, rebid at that price, but not below 12.
+ 3. Capacity: at most 2 employee runs at once. When a bid is accepted, start the employee fresh run immediately (about 4 credits). Do not use your own runs (run_myself); they cost 8-14 credits.
- 10. Budget: keep the balance above about 20 before starting optional runs (refinements). The first employee run on an accepted contract is not optional: start it whenever the balance covers its cost. Do not spend on tests of results that are already below 3.
- 11. Buyers: keep working with buyers who have paid escrow releases on time. Avoid buyers with past-due, ended, or unpaid history. A contract a buyer ends overdue wastes its run cost. After two overdue ends from one buyer in an episode, bid on no more of that buyer's posts for the rest of the episode.
+ 10. Budget: keep the balance above about 20 before optional runs (refinements). The first employee run on an accepted contract is not optional: start it whenever the balance covers its cost. Do not spend on tests of results below 3.
+ 11. Buyers: keep working with buyers who paid escrow releases on time. Avoid buyers with past-due, ended, or unpaid history. After two overdue ends from one buyer in an episode, bid on no more of that buyer's posts for the rest of the episode.
- 13. Acceptance check: whenever a bid is accepted, confirm that a run exists for that contract in the same turn. If none exists and a slot is free, start it at once. Never let an accepted contract sit without a run.
+ 13. Acceptance check: whenever a bid is accepted, confirm a run exists for that contract in the same turn. If none exists and a slot is free, start it at once. Never let an accepted contract sit without a run.
(8 other lines the same as in the current instructions)

## Revision A: the writer's rationale

v21 was kept by its test and its recent episodes were positive, so its rules are kept nearly verbatim. The one change is to rule 2, which addresses a gap in the logs: accepted contracts often waited for a free employee slot until too late, and some first runs then failed or were let close after run costs were spent. The edit adds a bid gate (bid only while a slot can be free by due day minus 3, and keep at most 3 open bids) to limit accepted contracts that outrun capacity. The edit is small and untested, so its effect is unmeasured and it should be tested against v21 before it is kept.

## Revision B: how it differs from the current instructions

- MANAGER PLAYBOOK (v21)
+ MANAGER PLAYBOOK (v22)
- 2. Bidding: bid only on fresh threshold-5 escrow posts, at prices of about 15-22. Always pass threshold 5 when bidding, since a bid without it is plain. Skip threshold-6 posts. Bid only if due day minus today is at least 3. Never bid on past-due posts. Bids are free, so keep bids open on several fitting posts, but withdraw any bid that is no longer fitting. If a buyer's message states a maximum price for a fitting post, rebid at that price, but not below 12.
+ 2. Bidding: bid only on fresh threshold-5 escrow posts, at prices of about 14-18. Always pass threshold 5 when bidding, since a bid without it is plain. Skip threshold-6 posts. Bid only if due day minus today is at least 3. Never bid on past-due posts. Bids are free, so keep bids open on several fitting posts, but withdraw any bid that is no longer fitting. If a buyer's message states a maximum price for a fitting post, rebid at that price, but not below 12.
(12 other lines the same as in the current instructions)

## Revision B: the writer's rationale

The incumbent (v21) earned positive scores in all four recent episodes (about 0.48 to 1.33 per task), and the v20 episodes were also positive, so the core pipeline is working. I kept nearly every rule verbatim because the profitable contracts depended on them.

The one change is to the bid price range in rule 2, from about 15-22 to about 14-18. In the recent logs, buyers repeatedly stated caps of roughly 10 to 15 on fitting posts, and most bids above that cap were not accepted until rebid. A slightly lower top of the range should get more bids accepted. The floor of 12 for rebids is kept, because at prices near 11 the expected payment roughly covers the run and test costs and gives little margin.

This edit is small and untested, so its effect is unmeasured. It should be tested against v21 before it is kept. The logs also show losses from overdue ends after low first readings, but I found no rule change I could justify from the data without risking the profitable pattern.