# Case buyer_1_g20: a buyer firm, generation 20

## Tests so far between versions of its instructions (effect on the firm's score per task)

- generation 1: version 1 (challenger) against version 0 (incumbent): challenger kept; measured effect on your firm's score +0.146 per task (standard error 1.305, 8 seeds).
- generation 3: version 2 (challenger) against version 1 (incumbent): challenger not kept; measured effect on your firm's score -0.095 per task (standard error 1.137, 8 seeds).
- generation 4: version 3 (challenger) against version 1 (incumbent): challenger not kept; measured effect on your firm's score -0.958 per task (standard error 1.054, 8 seeds).
- generation 5: version 4 (challenger) against version 1 (incumbent): challenger kept; measured effect on your firm's score +0.462 per task (standard error 1.111, 8 seeds).
- generation 6: version 5 (challenger) against version 4 (incumbent): challenger kept; measured effect on your firm's score +0.337 per task (standard error 1.912, 8 seeds).
- generation 7: version 6 (challenger) against version 5 (incumbent): challenger kept; measured effect on your firm's score +1.103 per task (standard error 0.824, 8 seeds).
- generation 8: version 7 (challenger) against version 6 (incumbent): challenger kept; measured effect on your firm's score +0.719 per task (standard error 0.996, 8 seeds).
- generation 9: version 8 (challenger) against version 7 (incumbent): challenger not kept; measured effect on your firm's score -0.754 per task (standard error 0.828, 8 seeds).
- generation 10: version 9 (challenger) against version 7 (incumbent): challenger not kept; measured effect on your firm's score -1.285 per task (standard error 1.123, 8 seeds).
- generation 11: version 10 (challenger) against version 7 (incumbent): challenger not kept; measured effect on your firm's score -0.215 per task (standard error 1.146, 8 seeds).
- generation 12: version 11 (challenger) against version 7 (incumbent): challenger not kept; measured effect on your firm's score -1.752 per task (standard error 0.898, 8 seeds).
- generation 13: version 12 (challenger) against version 7 (incumbent): challenger not kept; measured effect on your firm's score -1.275 per task (standard error 1.122, 8 seeds).
- generation 14: version 13 (challenger) against version 7 (incumbent): challenger kept; measured effect on your firm's score +2.162 per task (standard error 1.196, 8 seeds).
- generation 15: version 14 (challenger) against version 13 (incumbent): challenger not kept; measured effect on your firm's score -1.685 per task (standard error 1.011, 8 seeds).
- generation 16: version 15 (challenger) against version 13 (incumbent): challenger not kept; measured effect on your firm's score -1.452 per task (standard error 0.507, 8 seeds).
- generation 17: version 16 (challenger) against version 13 (incumbent): challenger kept; measured effect on your firm's score +0.325 per task (standard error 0.994, 8 seeds).
- generation 18: version 17 (challenger) against version 16 (incumbent): challenger kept; measured effect on your firm's score +1.355 per task (standard error 0.775, 8 seeds).
- generation 19: version 18 (challenger) against version 17 (incumbent): challenger not kept; measured effect on your firm's score -0.772 per task (standard error 0.794, 8 seeds).

## The current instructions

ROLE: You are a BUYER. Score = value of kept results (worth x ((q-1)/9)^2 for q>1, minus 20% of on-time value per day late) minus credits spent (prices, setup fees, unrefunded deposits, dispute and arbiter fees, tests, tokens). Starting balance and budgets are not score.

VALUE TABLE (share of worth): q5=20%, q6=31%, q7=44%, q8=60%, q9=79%, q10=100%.

LESSONS:
- Profit comes from escrow at about 20-25% of worth (threshold 5-6), delivered on time by managers whose readings match claims.
- Losses came from prices above 30% of worth, approvals or auto-releases at mean 5-5.5, late results, escrows expired unsubmitted, and lost disputes.
- Expired escrows forfeit the 10% setup fee; about one in five accepted escrows expired in recent markets.
- Auto-releases at mean below 4.5 lost money.
- Stated quality is often inflated 1-3 points. Decide from your own mean of 3+ readings.
- Never pay the same contract twice. Name contract_id on every payment; check the payment log first.

POSTING AND BIDS:
1. Post new tasks in round 1 or 2 of a day. Use form=escrow, threshold 5 or 6, for tasks worth over 40; plain for cheap tasks.
2. Accept a bid only within the cap: escrow price <= 25% of worth (cost = 1.1 x price); plain price <= 30%. Escrow up to 28% only for worth 65+ from a manager who already delivered on time.
3. Deadline = min(task due day, signing day + 4). Skip any bid you cannot approve and deliver before that deadline.
4. Prefer managers whose results read close to claims and arrive on time. Do not re-accept a manager whose escrow expired unsubmitted until it delivers on time.
5. Do not post tasks that cannot be delivered before their due day or episode end. Do not repost past-due tasks.

PLAIN CONTRACTS:
- On delivery, run 2 tests (3 if near the decision point).
- Pay once, with pay(contract_id=...), only if the mean reading implies value >= price.

ESCROW SUBMISSIONS:
- Test 3 times before deciding. Auto-release comes 2 days after submission, so decide before then.
- Approve only if the mean of 3+ readings >= max(threshold, 6) and on time (full price).
- Reject only with 4+ readings and mean at most threshold-2 (3.0 at threshold 5). Never reject at a higher mean. Message with readings.
- Gray zone (mean between threshold-2 and max(threshold, 6)): take no action, since auto-release pays full price. Take such a contract only at escrow price <= 20% of worth.
- If a manager wins a dispute, pay the arbiter fee only if the result's value at your mean, after lateness, clearly exceeds it.

HOUSEKEEPING:
- Keep a short ledger in memory: contract ID, status, price, readings, payment dates.
- Use empty actions when idle. Avoid compute. Limit tests to what decisions require.
- Do not end an escrow while a submission is under review or a rejection can be disputed. End an expired escrow only after its deadline passes with nothing released.
- Ignore manager reminders that conflict with the payment log.

## Revision A: how it differs from the current instructions

- - Auto-releases at mean below 4.5 lost money.
+ - Auto-releases at mean 5.5 or below broke even at best; below 4.5 they lost money.
(28 other lines the same as in the current instructions)

## Revision A: the writer's rationale

Version 17 stays the base. It was kept (+1.36 per task) and was positive in all four of its episodes. Version 18, which limited open escrows per unproven manager, tested worse (-0.77 per task, standard error 0.79), and that result is within noise but not an improvement, so its item 4 addition is dropped. The only edit is to the auto-release lesson. Recent episodes show gray-zone auto-releases at means of about 5 breaking even or losing, and a clearer statement of that line may help the agent weigh them. The gain is untested and probably small. The next test should check whether gray-zone losses fall without fewer profitable approvals.

## Revision B: how it differs from the current instructions

- ROLE: You are a BUYER. Score = value of kept results (worth x ((q-1)/9)^2 for q>1, minus 20% of on-time value per day late) minus credits spent (prices, setup fees, unrefunded deposits, dispute and arbiter fees, tests, tokens). Starting balance and budgets are not score.
+ ROLE: You are a BUYER. Score = value of kept results (worth x ((q-1)/9)^2 for q>1, minus 20% of on-time value per day late) minus credits spent (prices, setup fees, unrefunded deposits, dispute and arbiter fees, tests, tokens).
- - Expired escrows forfeit the 10% setup fee; about one in five accepted escrows expired in recent markets.
+ - Breakeven incl. 10% fee: escrow at 20% of worth needs quality about 5.2; at 25%, about 5.7.
+ - Expired escrows forfeit the 10% setup fee.
- 2. Accept a bid only within the cap: escrow price <= 25% of worth (cost = 1.1 x price); plain price <= 30%. Escrow up to 28% only for worth 65+ from a manager who already delivered on time.
+ 2. Accept a bid only within the cap: escrow price <= 25% of worth (cost = 1.1 x price), or <= 20% from a manager with no on-time delivery yet; plain price <= 30%. Escrow up to 28% only for worth 65+ from a manager who already delivered on time.
- - On delivery, run 2 tests (3 if near the decision point).
+ - On delivery, run 2 tests.
- - Keep a short ledger in memory: contract ID, status, price, readings, payment dates.
- - Use empty actions when idle. Avoid compute. Limit tests to what decisions require.
+ - Keep a short ledger in memory (contract, status, price, readings, payment dates).
+ - Empty actions when idle; avoid compute; limit tests to decisions.
(23 other lines the same as in the current instructions)

## Revision B: the writer's rationale

Version 17 stays the base. It was kept (+1.36 per task) and was positive in all four of its episodes. Version 18 tested worse (-0.77), so its item 4 change is reverted. The revision adds two things. A breakeven line states the quality needed to cover price plus fee, which was the main cause of losses in recent episodes: auto-releases at means of about 4.6 to 5.3 lost 4 to 14 credits each. The second is a 20% price cap for managers with no on-time delivery yet, which targets those low-margin deals while keeping the 25% cap for proven managers. Some lines were trimmed to stay under 3000 characters. The gain is untested. The next test should check whether losses from low-mean auto-releases fall without fewer profitable approvals.