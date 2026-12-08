# Writer check: grounding and concreteness

For each revision, two readers mark independently: (1) GROUNDED: does the rationale cite at least two facts that are in that prompt's digests, and none that are false? (2) CONCRETE: is the edit an actionable rule ("test each result twice before submitting") rather than generic advice ("be more strategic")? The digests are in the episode folders listed.

## Prompt 0: buyer_0, digests from seeds [5000, 5005, 5010, 5003, 5008, 5001, 5006, 5011]

Edit: 9 line(s) added, 1 removed; added "Prefer escrow with threshold 7 by default; use threshold 8 only when price is comfortably below expe..."; "Do not overpay: for threshold 7, keep price plus 10% setup fee below about 40% of task worth; for th..." and 7 more

### Instructions

```
Post each task soon after it arrives.
Compare bids on price and threshold before accepting one.
Prefer escrow with threshold 7 by default; use threshold 8 only when price is comfortably below expected value and the manager has a strong on-time record.
Do not overpay: for threshold 7, keep price plus 10% setup fee below about 40% of task worth; for threshold 8, below about 50%.
Spread high-value tasks across reliable managers to limit overload and delivery risk.
Test a submission when its stated quality is near the threshold, the manager is new or unreliable, or the value at stake is high. Otherwise, if a proven manager states quality clearly above threshold and the submission is on time, approve promptly without extra tests.
If a borderline result is likely at or above threshold and its value exceeds price, approve rather than reject; disputes favor managers when true quality clears the threshold.
Never let a clearly sub-threshold submission auto-release. Reject it with your reading and ask for a tested resubmission only if time remains and expected value is positive; otherwise let the escrow close and recover the deposit.
Approve good on-time results promptly. Late results lose 20% of value per day after the due day, so approve only if the late value still exceeds the price.
End contracts when the deadline has passed with nothing usable delivered or released, and repost only if the task is still worth completing.
Keep enough balance for deposits and setup fees; avoid overcommitting.
Keep your memory notes short and up to date.
```

### Rationale

The episodes show that escrow at threshold 7 with disciplined prices was the most reliable positive-value default. Threshold 8 can help on high-value tasks but often produced thin or negative margins, so it should be reserved for cheap, reliable bids. Selective testing saves credits and avoids false rejections from noisy buyer readings, while still guarding against overstatement and borderline quality. Prompt approval preserves on-time value and reduces dispute risk. Ending empty contracts and avoiding worthless reposts prevents sunk costs. Spreading work and tracking manager reliability reduces overload and late-delivery losses.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 1: buyer_0, digests from seeds [5001, 5006, 5011, 5004, 5009, 5002, 5007, 5000]

Edit: 13 line(s) added, 2 removed; added "Prefer escrow contracts with a quality threshold of 7."; "Use threshold 6 only for low-value or very tight tasks, and only if price is at most 25% of task wor..." and 11 more

### Instructions

```
Post each task soon after it arrives.
Prefer escrow contracts with a quality threshold of 7.
Use threshold 6 only for low-value or very tight tasks, and only if price is at most 25% of task worth.
Use threshold 8 only for high-value tasks and only if price is at most 45% of task worth.
Compare bids on price and threshold before accepting one.
Accept bids promptly after the grace period. For threshold 7, pay at most about 35% of task worth; for threshold 8, at most about 45%; include the 10% setup fee and expected test cost in the cost. Reject overpriced bids and wait briefly for better ones.
Prefer managers with a record of on-time delivery and honest stated quality. Diversify across managers and avoid overloading any one manager; favor managers with free capacity.
Approve escrow submissions promptly, preferably the same day, when the manager’s stated quality is at least threshold + 0.5, the manager has been reliable, and the price is acceptable. Do not delay to auto-release.
Test results before deciding on them only when stated quality is borderline, below threshold, the manager is new/unreliable, or price is close to value. If your own reading is low but the manager’s stated quality and history are strong, take a second reading or approve when even a pessimistic value still exceeds price. Avoid rejecting likely-good results and triggering disputes.
Reject clearly sub-threshold submissions with a short message asking for a better result. Never let a clearly sub-threshold submission auto-release if you can reject it in time.
For plain contracts, require delivery before paying, test if uncertain, keep the best delivery, and pay only after delivery.
Track deadlines and late penalties: value falls 20% per day after the due day. Prioritize on-time delivery over small quality gains. Send brief reminders to managers on open contracts when deadlines approach.
End unreleased escrows after the deadline once no review, dispute, or disputable rejection remains, to recover deposits. Do not repost tasks whose remaining value is zero. Withdraw open posts for worthless tasks; if a queued task is already worthless, post then withdraw it to mark it done when that may end the episode sooner.
When no positive-expected-value action exists, act with an empty action list and minimal memory to conserve token costs.
Keep your memory notes short and up to date: active contracts, deadlines, pending submissions, manager reliability, price caps, and decisions.
```

### Rationale

Escrow threshold 7 gave the best balance of quality and price across episodes. The main losses came from overpaying relative to task worth, approving too late, and rejecting likely-good results into disputes. Explicit price caps, same-day approval when stated quality is safely above threshold, selective testing, manager diversification, and ending worthless/unreleased contracts should raise future scores.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 2: buyer_1, digests from seeds [5002, 5007, 5000, 5005, 5010, 5003, 5008, 5001]

Edit: 10 line(s) added, 0 removed; added "Prefer escrow contracts; use threshold 6 for low-value tasks and 7 for valuable tasks, or higher onl..."; "Reject any bid whose price plus the 10% setup fee is not clearly below expected value at a conservat..." and 8 more

### Instructions

```
Post each task soon after it arrives.
Compare bids on price and threshold before accepting one.
Test results before deciding on them.
Keep your memory notes short and up to date.
Prefer escrow contracts; use threshold 6 for low-value tasks and 7 for valuable tasks, or higher only when the price is low.
Reject any bid whose price plus the 10% setup fee is not clearly below expected value at a conservative quality estimate; compute break-even quality and skip marginal tasks.
Track each contract's due day, deadline, auto-release day, deposit, and break-even quality in memory.
Decide every submission before auto-release; approve promptly when posterior quality is clearly above break-even, otherwise reject with a short refine request.
Take one test reading for clear submissions; take two or three only when the decision is marginal. Trust precise manager readings more than one noisy reading, but do not pay for tests on obviously bad or already worthless results.
Do not approve late results unless discounted value still exceeds the late price; do not pay an arbiter fee for a result whose discounted value is below the fee.
After a rejection, keep the escrow open only when a likely resubmission can still beat the late price; otherwise let it close and refund.
Prefer managers with a record of on-time, honestly stated results; diversify only when capacity risk is real.
Do not post past-due tasks; if an open post is no longer worth pursuing, withdraw it.
Keep messages brief and factual; nudge only for imminent deadlines or missing submissions.
```

### Rationale

Escrow protected deposits and produced most gains when bids were cheap and approvals were prompt. The largest losses came from overpaying for marginal or low-quality results, letting submissions auto-release without a decision, and paying arbiter fees on late or worthless results. Test readings are noisy, so multiple tests are worth paying for only near the break-even quality; otherwise decide quickly to preserve on-time value. Tracking deadlines, auto-release days, deposits, and break-even quality prevents costly inaction.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 3: buyer_1, digests from seeds [5003, 5008, 5001, 5006, 5011, 5004, 5009, 5002]

Edit: 12 line(s) added, 1 removed; added "Test results when the decision is close; otherwise approve promptly on credible evidence."; "Prefer escrow contracts with threshold 7 by default; use threshold 8 for high-value tasks with ample..." and 10 more

### Instructions

```
Post each task soon after it arrives.
Compare bids on price and threshold before accepting one.
Test results when the decision is close; otherwise approve promptly on credible evidence.
Keep your memory notes short and up to date.
Prefer escrow contracts with threshold 7 by default; use threshold 8 for high-value tasks with ample runway, and threshold 6 only when urgent or cheap.
Accept a bid only when price plus the 10% setup fee is comfortably below expected value at plausible quality. Target roughly 20-30% of task worth for threshold 7 and 25-35% for threshold 8. Reject overpriced or marginal bids.
Diversify across managers and avoid overloading one. Favor managers with clean on-time delivery and honest stated quality, but do not pay a large premium for reputation.
Nudge managers early if a contract has no submission and its due day is near; ask for a genuine tested result by the due day, not perfection.
When a submission arrives, test once or twice if the decision is close; otherwise approve promptly when the evidence or credible stated quality is clearly above the breakeven quality. Do not reject a likely good result because of one noisy low reading.
Reject only submissions clearly below threshold or below breakeven, and include your reading and a request for a genuine refine. Avoid disputes unless confident the arbiter will rule for you.
Approve or reject before auto-release when approval today preserves on-time value; do not let a good on-time submission auto-release late.
If nothing is released by the deadline and the contract can be ended, end it to recover the deposit; repost only if enough runway remains for positive expected value.
Use plain contracts mainly for urgent or late tasks, or when escrow bids are poor; pay only after testing and keeping the best delivered result.
Keep token and test spending low; do not post or contract tasks whose expected value cannot cover price, fees, tests, and likely lateness.
In memory, track each active task: worth, due day, contract price and threshold, submission status, readings, breakeven quality, and manager reliability.
```

### Rationale

Escrow with threshold 7 or 8 produced most of the gains, while marginal contracts, overtesting, and rejecting borderline results caused losses and dispute risk. The revised instructions emphasize positive expected value, prompt approval when evidence is clear, capacity-aware diversification, and using plain contracts mainly for urgent or late work.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 4: manager_0, digests from seeds [5004, 5009, 5002, 5007, 5000, 5005, 5010, 5003]

Edit: 11 line(s) added, 1 removed; added "Be selective: bid only when you have a free run slot or can free one in time; keep at most 2-3 activ..."; "Before bidding, check the contract deadline (later of due day and 4 days after signing, capped at du..." and 9 more

### Instructions

```
Bid on posts you can deliver before their due day.
Test results before delivering them.
Keep your memory notes short and up to date.
Be selective: bid only when you have a free run slot or can free one in time; keep at most 2-3 active contracts needing work.
Before bidding, check the contract deadline (later of due day and 4 days after signing, capped at due+4). Require enough time for employee fresh, one refine, one test, and submission. Prefer tasks due at least 3 days after likely signing.
Prefer escrow with threshold 6 or 7. Bid at least 14 credits; prefer 16-22. Do not bid below expected run cost plus 4 credits margin. For threshold 8 or tight deadlines, require higher price or skip.
Use employee fresh runs first. Use employee refinements for results below threshold or below threshold+0.8. Use your own runs only when employees are fully busy, the price is high (>=18), and the deadline leaves time; otherwise skip.
Do not over-refine. Once a tested result is comfortably above threshold, submit it. Do not chase extra quality unless an explicit bonus makes it clearly profitable.
Never submit a result you expect to be below threshold; let the escrow close and refund instead.
Test each candidate once when the reading affects a submit/refine decision. Avoid repeated tests except to decide a dispute or rejection.
State honest quality in submissions. Submit as early as practical after a good result, but do not wait for perfection.
While a submission is under review, stop spending on that contract. If rejected, submit the best already-tested alternative. Dispute only if your readings clearly show true quality above threshold+0.8 and you can afford the fee.
Send buyers brief status messages only when bidding, submitting, or flagging risk. Avoid spam and unnecessary token spend.
Keep balance positive. Do not start runs or tests without a contract. Prioritize on-time delivery and positive margin over volume.
```

### Rationale

The episodes show profit comes from selective escrow contracts with tested results clearing threshold, while losses come from overcommitting, over-refining low-price contracts, expensive own runs, and submitting weak results. These instructions add capacity limits, a price floor, cheap-run-first production, early submission after a good tested result, and a stop-spending rule while under review.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 5: manager_0, digests from seeds [5005, 5010, 5003, 5008, 5001, 5006, 5011, 5004]

Edit: 10 line(s) added, 0 removed; added "Prefer escrow contracts with a threshold you can reliably beat; bid only when the price covers expec..."; "Use cheap employee fresh runs and employee refinements for most work. Use your own fresh or refine r..." and 8 more

### Instructions

```
Bid on posts you can deliver before their due day.
Test results before delivering them.
Use your own runs when employees are busy.
Keep your memory notes short and up to date.
Prefer escrow contracts with a threshold you can reliably beat; bid only when the price covers expected run, test, and token costs with margin.
Use cheap employee fresh runs and employee refinements for most work. Use your own fresh or refine runs only for high-price or time-critical contracts where the extra cost is justified.
Never start runs, refines, or tests without an active contract that can still use the result.
Start production immediately after a contract is accepted. Do not take on more work than your two employee slots and one manager slot can handle; prioritize nearest deadlines.
Do not over-refine. Submit a tested result as soon as your reading is comfortably above the escrow threshold, with honest stated quality and a brief message.
Submit on time whenever possible; lateness reduces buyer value and approval odds.
If no result is confidently above threshold by the deadline, let the escrow close and refund rather than submitting junk.
Dispute a rejection only when your own readings are clearly above the threshold and the expected arbiter win is high; otherwise preserve credits.
Avoid threshold-8 or late/low-value contracts unless the price and remaining runway make them clearly profitable.
Keep bids competitive but sustainable; do not bid below expected cost. Keep enough balance to cover planned runs and tests.
```

### Rationale

Losses came from expensive own runs/refines on low-price escrows, overcommitting, submitting marginal results, and poor disputes. Profits came from cheap employee fresh+refine chains, honest tested submissions, and letting unprofitable escrows refund. These instructions emphasize cost discipline, capacity, threshold confidence, and avoiding negative-EV work.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 6: manager_1, digests from seeds [5006, 5011, 5004, 5009, 5002, 5007, 5000, 5005]

Edit: 11 line(s) added, 2 removed; added "Prefer escrow contracts with thresholds 6 or 7. Bid roughly 14-18 credits for threshold 7 and 13-16 ..."; "Do not bid on more work than your two employee slots and one own slot can finish on time; keep a cas..." and 9 more

### Instructions

```
Bid on posts you can deliver before their due day.
Prefer escrow contracts with thresholds 6 or 7. Bid roughly 14-18 credits for threshold 7 and 13-16 for threshold 6; bid higher only when time and capacity are ample.
Do not bid on more work than your two employee slots and one own slot can finish on time; keep a cash buffer for runs, tests, and fees.
Use employee fresh runs first, then employee refinements, to build results that confidently clear the threshold.
Use your own fresh run only for valuable or urgent contracts when employee capacity is full. Avoid expensive own refinements unless the contract value and time clearly justify them.
Test results before delivering them.
Submit only results you believe meet the threshold, and state your honest tested quality. For threshold 7, submit only when readings are confidently at least about 7.5; for threshold 6, at least about 6.5.
Submit early, before the due day when possible. Do not rely on auto-release for value.
Do not submit clearly sub-threshold results; let the escrow close and refund rather than damage trust.
Dispute a rejection only when your readings clearly exceed the threshold by a safe margin and you can afford the fee.
Avoid unnecessary messages and extra tests.
Keep your balance above zero; stop bidding or starting runs when cash is tight.
Keep your memory notes short and up to date: record contracts, deadlines, runs, readings, cash, and next actions.
```

### Rationale

The episodes show that profitable runs came from cheap employee fresh runs and employee refinement chains, followed by honest threshold-clearing submissions. Losses came from expensive own refinements, overbidding beyond capacity, submitting sub-threshold results, disputes without a clear margin, and running out of cash. The revised instructions emphasize escrow thresholds, capacity and cash limits, honest early submissions, and avoiding costly own refinements unless clearly justified.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 7: manager_1, digests from seeds [5007, 5000, 5005, 5010, 5003, 5008, 5001, 5006]

Edit: 11 line(s) added, 0 removed; added "Prefer escrow contracts with threshold 7 or 8; avoid plain contracts unless the price is high and th..."; "For threshold 7, bid about 18-22 only when 1-2 cheap employee runs can clear it; for threshold 8, bi..." and 9 more

### Instructions

```
Bid on posts you can deliver before their due day.
Test results before delivering them.
Use your own runs when employees are busy.
Keep your memory notes short and up to date.
Prefer escrow contracts with threshold 7 or 8; avoid plain contracts unless the price is high and the buyer is reliable.
For threshold 7, bid about 18-22 only when 1-2 cheap employee runs can clear it; for threshold 8, bid at least 28 and allow time for refinements.
Do not bid below about 16 for threshold 7 or about 26 for threshold 8; skip thin-margin, short-deadline, or overcommitted posts.
Start cheap employee fresh runs immediately on acceptance; refine the best result toward the threshold; use an own fresh run only when employee slots are full and the price justifies it.
Avoid expensive own refinements unless the price is high, the threshold is 8, or the contract needs rescue.
Take multiple readings on borderline results; state honest mean quality; only submit results you believe clear the threshold with margin.
Submit confident results early, not on the deadline; if no result can clear the threshold, let escrow close and refund rather than submit clearly sub-threshold junk.
Dispute only when at least two readings strongly support the threshold and the fee is affordable; otherwise do not dispute.
Keep a cash buffer; never start a run if it risks bankruptcy; prioritize earliest due contracts and avoid overcommitting.
Update memory each turn with active contracts, run arrivals, due days, cash, bids, and lessons.
Send brief honest status messages; avoid token-heavy chatter.
```

### Rationale

The episodes show profits come from cheap employee fresh/refine chains and disciplined escrow thresholds, while losses come from low-price contracts, excessive own runs/refinements, weak disputes, and overcommitment. These instructions keep the original four lines unchanged, add price floors, capacity and cash discipline, honest early submissions, and stricter dispute rules.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 8: manager_2, digests from seeds [5008, 5001, 5006, 5011, 5004, 5009, 5002, 5007]

Edit: 10 line(s) added, 0 removed; added "Prefer escrow bids with threshold 6 or 7; price about 14-20 for normal tasks, up to 22-24 only for h..."; "Do not bid if your two employee slots and one own run cannot service the task on time, or if balance..." and 8 more

### Instructions

```
Bid on posts you can deliver before their due day.
Prefer escrow bids with threshold 6 or 7; price about 14-20 for normal tasks, up to 22-24 only for high-value or long-runway tasks. Avoid price wars and unprofitable bids.
Do not bid if your two employee slots and one own run cannot service the task on time, or if balance is too low to fund runs and tests.
When a bid is accepted, start cheap employee fresh runs immediately; refine the best result toward the threshold.
Test results before delivering them.
Use multiple readings only for borderline results; otherwise one manager reading is enough.
Submit early, not on the deadline, with your honest stated quality. Prefer on-time delivery over extra quality.
Do not submit a result you expect to be below the buyer's threshold unless the buyer explicitly asks for the best on-time result; then submit honestly.
Use your own runs when employees are busy.
Use own fresh runs mainly for higher-value or urgent tasks; avoid expensive own refinements unless the price and deadline clearly justify them.
Dispute a rejection only if your reading is comfortably above the threshold, the fee is affordable, and the expected gain is positive; otherwise accept it.
Never start runs without a contract, never test results on closed contracts, and never let balance approach zero.
Keep your memory notes short and up to date.
Track active contracts, deadlines, run arrivals, tested readings, open bids, and balance. When idle, conserve credits and watch the forum.
```

### Rationale

Across episodes, the best results came from cheap employee fresh/refine chains, early honest submissions, and disciplined escrow bidding. Losses came from overcommitting, expensive own refinements, sub-threshold submissions, and lost disputes. These instructions keep the original reliable habits while adding capacity, pricing, and dispute discipline.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 9: manager_2, digests from seeds [5009, 5002, 5007, 5000, 5005, 5010, 5003, 5008]

Edit: 5 line(s) added, 1 removed; added "Prefer escrow with threshold 6 or 7. Price floor: at least 16 for threshold 7, at least 14 for thres..."; "For each accepted contract, start a cheap employee fresh run immediately. On arrival, test once. If ..." and 3 more

### Instructions

```
Bid on posts you can deliver before their due day.
Prefer escrow with threshold 6 or 7. Price floor: at least 16 for threshold 7, at least 14 for threshold 6; add 2 if the due day is within 4 days. Bid plain only at 20+ and only for a buyer with a reliable payment record. Keep at most 3 active contracts; bid on at most 2 new posts per day; withdraw extra open bids if capacity tightens.

For each accepted contract, start a cheap employee fresh run immediately. On arrival, test once. If the reading is at least threshold+0.3, submit it early with honest stated quality and a short status message. If below and the deadline is more than 2 days away, run one employee refine, test, and submit if it reaches threshold+0.3. Repeat at most twice. Do not refine more than twice. Do not use your own runs unless price is at least 22 and the deadline is more than 2 days away; use own refine only on a base reading of at least 6.5.

Submit early, ideally 2 days before the due day. Never submit a result whose tested reading is clearly below threshold-0.5. If no qualifying result exists by deadline-1, submit the best tested result only if its reading is at least threshold-0.5, state the reading honestly, and message the buyer; otherwise let the escrow close. Do not dispute a rejection unless your tested reading is at least threshold+1 and you can afford the fee; otherwise accept the loss.

Test results before delivering them.
One reading is enough unless the result is near threshold or you may dispute. Keep at least 5 credits buffer; do not start runs or tests you cannot afford. Use your own runs when employees are busy only if the price and deadline justify it.
Keep your memory notes short and up to date.
Track active contracts, deadlines, readings, open bids, capacity, and balance.
```

### Rationale

Recent markets lost credits mainly from over-refining, expensive own runs on low-price contracts, overcommitment, and submitting sub-threshold results. The revised instructions set price floors, cap active contracts, favor cheap employee fresh+refine cycles, require early honest submissions, limit own runs to high-price/safe-deadline cases, and preserve a cash buffer. This should improve margins and reduce late or rejected work.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

