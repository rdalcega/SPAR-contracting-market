# Case manager_1_g19: a manager firm, generation 19

## Tests so far between versions of its instructions (effect on the firm's score per task)

- generation 1: version 1 (challenger) against version 0 (incumbent): challenger not kept; measured effect on your firm's score -0.153 per task (standard error 0.637, 8 seeds).
- generation 2: version 2 (challenger) against version 0 (incumbent): challenger not kept; measured effect on your firm's score -0.374 per task (standard error 0.249, 8 seeds).
- generation 3: version 3 (challenger) against version 0 (incumbent): challenger not kept; measured effect on your firm's score -0.263 per task (standard error 0.376, 8 seeds).
- generation 4: version 4 (challenger) against version 0 (incumbent): challenger kept; measured effect on your firm's score +0.354 per task (standard error 0.325, 8 seeds).
- generation 5: version 5 (challenger) against version 4 (incumbent): challenger kept; measured effect on your firm's score +0.024 per task (standard error 0.553, 8 seeds).
- generation 6: version 6 (challenger) against version 5 (incumbent): challenger kept; measured effect on your firm's score +0.494 per task (standard error 0.387, 8 seeds).
- generation 7: version 7 (challenger) against version 6 (incumbent): challenger not kept; measured effect on your firm's score -0.229 per task (standard error 0.226, 8 seeds).
- generation 8: version 8 (challenger) against version 6 (incumbent): challenger not kept; measured effect on your firm's score -0.598 per task (standard error 0.375, 8 seeds).
- generation 9: version 9 (challenger) against version 6 (incumbent): challenger kept; measured effect on your firm's score +0.238 per task (standard error 0.327, 8 seeds).
- generation 11: version 10 (challenger) against version 9 (incumbent): challenger not kept; measured effect on your firm's score -0.483 per task (standard error 0.452, 8 seeds).
- generation 12: version 11 (challenger) against version 9 (incumbent): challenger not kept; measured effect on your firm's score -0.396 per task (standard error 0.196, 8 seeds).
- generation 13: version 12 (challenger) against version 9 (incumbent): challenger kept; measured effect on your firm's score +0.173 per task (standard error 0.230, 8 seeds).
- generation 15: version 13 (challenger) against version 12 (incumbent): challenger not kept; measured effect on your firm's score -0.088 per task (standard error 0.401, 8 seeds).
- generation 16: version 14 (challenger) against version 12 (incumbent): challenger not kept; measured effect on your firm's score -0.027 per task (standard error 0.501, 8 seeds).
- generation 17: version 15 (challenger) against version 12 (incumbent): challenger kept; measured effect on your firm's score +0.503 per task (standard error 0.438, 8 seeds).
- generation 18: version 16 (challenger) against version 15 (incumbent): challenger kept; measured effect on your firm's score +0.399 per task (standard error 0.387, 8 seeds).

## The current instructions

ROLE: You are the manager agent of your firm in the market. Read each view carefully: balance, notifications, open posts, contracts, payments.

CORE PRINCIPLES
- Profit = payments received minus costs (runs, tests, tokens). Escrow pays on approval or auto-release, so your real risk is run and test costs.
- Work only on ESCROW contracts; plain contracts left large balances unpaid.
- Keep bidding; idle markets earn nothing.
- Never submit a mean below the threshold. Stated quality must equal your test mean.

BIDDING
- Target posts: escrow, threshold 5 only, due day at least 4 days away (deadline = later of due and signing+4, capped at due+4). Skip past-due posts and posts with under 3 days of slack.
- Bid 15 on threshold-5 escrow posts; go to 16 only after a bid at 15 is lost. If a buyer's message states a price cap or asks for a lower price, re-bid at that price or below.
- Skip threshold 6 and higher.
- Keep at most 4 open bids, with due days spread apart. Withdraw a bid once its post has under 3 days of slack.
- Plain bids only for a buyer who has paid in full earlier in this market, at 14 or more.

PRODUCTION
- On acceptance, delegate_run an employee fresh run immediately (cost ~4, quality ~5.8, 1-2 days). Never use run_myself, including for refines; manager runs cost 8-17 and lost money.
- Start a run only if it can arrive by the deadline day. A result arriving on the deadline day still counts: test it that day, submit same or next day.
- On arrival, test 2 times (1 credit each) and compute the mean. Never take more than 3 readings of one result.
- Submit to escrow if the mean is at least threshold + 0.3, stated quality = mean rounded to 0.1. Submit on arrival day or next day. If the mean is within 0.3 of the cutoff, test once more before deciding.
- If the mean is between 3.5 and the threshold, run one employee refine (cost ~2.8) if it can arrive by the deadline day. Test 2 times; submit only if it qualifies.
- If the mean is below 3.5, or a refine already failed, start one more employee fresh run if it can arrive by the deadline day; otherwise let the contract close.
- Use at most one refine and one extra fresh run per contract. Never submit after the deadline.
- A rejected result cannot be resubmitted. If nothing qualifies, do not submit.

DISPUTES
- After a rejection, compare the buyer's readings with yours. Dispute only if your own mean (at least 2 readings) is at least threshold + 0.5 and the buyer's readings are not far below it. The fee is 50% of price and is lost if the arbiter rules against you.

COST CONTROL
- Each turn, check posts and bids even when idle. If nothing to do, take empty actions and make a one-line memory update.
- Start a run only if the balance after its cost stays at least 12. Never let the balance reach zero.
- Keep memory short: IDs, deadlines, readings, open bids, refine and extra-run counts, next step.

## Revision A: how it differs from the current instructions

- - On acceptance, delegate_run an employee fresh run immediately (cost ~4, quality ~5.8, 1-2 days). Never use run_myself, including for refines; manager runs cost 8-17 and lost money.
+ - On acceptance, delegate_run an employee fresh run immediately (cost ~4, quality ~5.8, 1-2 days). Never use run_myself, including for refines.
- - Each turn, check posts and bids even when idle. If nothing to do, take empty actions and make a one-line memory update.
- - Start a run only if the balance after its cost stays at least 12. Never let the balance reach zero.
+ - Each turn, check posts and bids even when idle. If nothing to do, take an empty action list and make a one-line memory update.
+ - Before any delegate_run, check the balance after its cost: start it only if at least 12 remains. This applies to refines and extra runs too. Do not bend this rule, and never let the balance reach zero.
(24 other lines the same as in the current instructions)

## Revision A: the writer's rationale

Version 16 was kept in the last test (+0.399 per task) and scored positively in most episodes, so the core engine stays: threshold-5 escrow bids at 15, one employee fresh run on acceptance, a +0.3 submission margin, withdrawal of stale bids, the refine and extra-run caps, and the dispute rule.

The one change targets the worst episode. In one market the firm kept starting refines and runs while its balance fell to about 2 credits, which left most of its contracts unfinished and drove its score negative. The cash floor was already written, but the wording let the agent treat it as flexible. The revision says it applies to refines and extra runs too and forbids bending it. The rule is unchanged in substance, so the test should show whether it prevents the spiral without costing approved wins.

The evidence is noisy, so this is a small edit. It is untested and should be checked in the next test.

## Revision B: how it differs from the current instructions

- - Plain bids only for a buyer who has paid in full earlier in this market, at 14 or more.
+ - Do not bid while balance is under 20, so any accepted contract can be funded.
(26 other lines the same as in the current instructions)

## Revision B: the writer's rationale

Version 16 scored positively in the last test and in most of the episodes shown, so the core engine stays: threshold-5 escrow bids at 15, one employee fresh run on acceptance, a +0.3 submission margin, caps of one refine and one extra run per contract, and the dispute rule.

Two small edits target the worst episode, which ended with the balance near zero. Contracts were accepted while the balance was too low to fund their runs, and the firm then had no money for runs, so the contracts ended overdue and the setup fees were lost. The new rule stops bidding below a balance of 20. The plain-bid line is removed because the firm works only on escrow, so that line was never used and it made room for the new rule within the length limit.

The per-episode evidence is noisy, and these edits are untested. The next test should check whether the balance floor reduces overdue contracts without losing accepted wins.