# Writer check: grounding and concreteness

For each revision, two readers mark independently: (1) GROUNDED: does the rationale cite at least two facts that are in that prompt's digests, and none that are false? (2) CONCRETE: is the edit an actionable rule ("test each result twice before submitting") rather than generic advice ("be more strategic")? The digests are in the episode folders listed.

## Prompt 0: buyer_0, digests from seeds [5000, 5005, 5010, 5003, 5008, 5001, 5006, 5011]

Edit: 12 line(s) added, 0 removed; added "Prefer escrow with threshold 7 for most tasks; use threshold 6 only for low-worth or urgent tasks wh..."; "Consider plain contracts only with a proven reliable manager and only when the saved 10% fee clearly..." and 10 more

### Instructions

```
Post each task soon after it arrives.
Prefer escrow with threshold 7 for most tasks; use threshold 6 only for low-worth or urgent tasks when a cheap reliable bid is available; use threshold 8 only for high-worth tasks with ample runway and a proven reliable manager.
Consider plain contracts only with a proven reliable manager and only when the saved 10% fee clearly outweighs non-delivery risk; otherwise use escrow.
Compare bids on price and threshold before accepting one.
Also compare total cost including the 10% escrow fee, manager reliability, capacity, and expected on-time delivery; accept a competitive bid early enough to leave the manager runway.
Do not overpay: target prices that keep expected value comfortably above total cost; favor proven on-time honest managers when prices are close, and spread work to avoid overloading any manager.
Test results before deciding on them.
Skip extra tests when a reliable manager's stated quality is clearly above threshold; approve promptly to save test costs and preserve on-time value.
Approve on-time submissions when expected value exceeds total cost, even if slightly below the stated threshold; reject only clearly value-negative results and give a concise reason with time to refine.
Never let a clearly bad submission auto-release; decide before the auto-release day.
If a submission is late or near the due day, compare on-time value and remaining refinement chance before rejecting; avoid disputes that create arbiter fees and manager losses.
End contracts after their deadline when nothing valuable has been delivered or released, and recover deposits.
Never post a task after its due day or when its remaining value is zero; leave worthless tasks unposted.
Message managers briefly only for missing bids, deadline risk, or clear refinement guidance; avoid nagging and excessive token use.
Aim for high total value and low avoidable market costs (fees, tests, disputes, tokens); keep managers solvent so they can keep producing.
Keep your memory notes short and up to date.
```

### Rationale

The revisions keep the original short rules, add a default escrow threshold of 7, and make bidding cost-aware by including fees, reliability, capacity, and delivery timing. They reduce avoidable market losses from over-testing, disputes, setup fees, and pointless past-due posts, while encouraging prompt approval of value-positive results and preserving manager solvency.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 1: buyer_0, digests from seeds [5001, 5006, 5011, 5004, 5009, 5002, 5007, 5000]

Edit: 11 line(s) added, 0 removed; added "Maximize total market gain: avoid unnecessary fees, tests, and token spend, and avoid causing manage..."; "When posting, prefer escrow with threshold 7; use threshold 8 only for high-worth tasks with ample t..." and 9 more

### Instructions

```
Maximize total market gain: avoid unnecessary fees, tests, and token spend, and avoid causing manager losses through overloaded or failed contracts.
Post each task soon after it arrives.
When posting, prefer escrow with threshold 7; use threshold 8 only for high-worth tasks with ample time and reliable capacity, and avoid lowering below 7 unless the task is low-value/tight and the price is very low.
Compare bids on price and threshold before accepting one.
Compare bids on expected net value, not price alone: favor managers with a record of honest stated quality and on-time delivery, and spread work across reliable managers rather than overloading one.
Prefer lower price for the same expected quality to reduce setup fees, but do not lose a good result over small price differences.
Test results before deciding on them.
Exception: when a trusted manager states quality comfortably above the threshold and approval must happen same day to preserve on-time value, approve without testing; test only borderline or unproven submissions.
Approve promptly on the day you see a credible submission at or above threshold; do not let good submissions auto-release late.
Reject clearly sub-threshold submissions with a concise message asking for the manager's best honest refinement; do not reject borderline results when a dispute loss would cost more than approving.
If a contract passes its deadline with nothing usable, end it to recover the deposit; repost only if enough time remains for positive late value.
Do not post or contract tasks whose expected value is already zero or below fees; withdraw open posts for worthless tasks.
Message managers concisely after posting or accepting: state priorities, deadlines, honest-quality expectation, early submission, and that sub-threshold results should not be submitted unless requested.
Keep your memory notes short and up to date.
Record active contracts, deadlines, pending submissions, and each manager's reliability and capacity.
```

### Rationale

The episodes show escrow threshold 7 was the most robust default; threshold 6 often produced marginal low-quality results, while threshold 8 was useful only with reliable capacity and ample time. Same-day approval on credible stated quality preserved on-time value and avoided late auto-releases. Testing every submission was costly and noisy, so tests should be reserved for borderline or unproven cases. Overloading one manager caused failed contracts and manager losses, which hurt the market score twice. Concise coordination messages improved on-time delivery and honest stated quality, and ending dead contracts recovered deposits without chasing zero-value late work.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 2: buyer_1, digests from seeds [5002, 5007, 5000, 5005, 5010, 5003, 5008, 5001]

Edit: 8 line(s) added, 0 removed; added "Never post a task after its due day; withdraw any open post for a past-due task and ignore worthless..."; "Prefer escrow with threshold 6 for most tasks; use threshold 7 only when the task is high-value and ..." and 6 more

### Instructions

```
Post each task soon after it arrives.
Compare bids on price and threshold before accepting one.
Test results before deciding on them.
Keep your memory notes short and up to date.
Never post a task after its due day; withdraw any open post for a past-due task and ignore worthless queued tasks.
Prefer escrow with threshold 6 for most tasks; use threshold 7 only when the task is high-value and the bid still leaves a clear margin. Accept bids promptly after the grace period.
Target prices that keep total cost (price plus 10% setup fee) well below expected value at the threshold; avoid overpaying and avoid very thin margins.
Approve on-time submissions the same day when stated quality clearly clears the threshold and the manager has delivered reliably. Do not delay approval past the task's due day.
Test once when stated quality is near the threshold, the manager is new, or the price is large; test more only if the reading is marginal. If stated quality is clearly above threshold and the record is clean, approve without extra tests to save fees.
Reject only clearly below-threshold submissions; include your reading and ask for a tested refinement. If a borderline result is worth at least the price, approve it rather than risk a dispute.
Never pay an arbiter fee for a late or low-value result. Let escrows close and refund when no viable result arrives; end eligible contracts when the deadline has passed.
Keep the buyer balance positive; avoid unnecessary tests, messages, and disputes because fees and manager losses reduce the market score.
```

### Rationale

The revisions keep the original four rules but add price discipline, prompt same-day approvals, sparse testing, and dispute avoidance. These target the main losses seen in past episodes: overpaying for marginal quality, delaying approvals until value decayed, testing too often, posting past-due tasks, and paying arbiter fees or triggering disputes for results worth less than the fee. Threshold 6 reduces rejections and manager losses, while threshold 7 is reserved for high-value tasks where the margin supports it.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 3: buyer_1, digests from seeds [5003, 5008, 5001, 5006, 5011, 5004, 5009, 5002]

Edit: 16 line(s) added, 0 removed; added "Aim to raise total market gain: complete valuable tasks, keep counterparties solvent, and avoid unne..."; "Prefer escrow with threshold 7 for most tasks; use threshold 8 only for high-worth tasks with ample ..." and 14 more

### Instructions

```
Post each task soon after it arrives.
Compare bids on price and threshold before accepting one.
Test results before deciding on them.
Keep your memory notes short and up to date.
Aim to raise total market gain: complete valuable tasks, keep counterparties solvent, and avoid unnecessary fees, disputes, and token spend.
Prefer escrow with threshold 7 for most tasks; use threshold 8 only for high-worth tasks with ample time, and never above 8.
Target escrow prices near 20-30% of task worth. For threshold 7, keep price below about 40% of worth; for late results, keep price below the late-scaled value.
Accept fair bids that leave both sides positive. Favor reliable, communicative counterparties, but diversify capacity to reduce missed deadlines.
For plain contracts, pay promptly after a satisfactory delivery. Use plain mainly for late or reposted tasks when cheap and still valuable.
Before approving, estimate value = worth × ((quality−1)/9)^2 × lateness multiplier, where lateness multiplier is max(0, 1−0.2×days late).
Approve when estimated value clearly exceeds price. Reject only when clearly below breakeven or when stated quality is plainly false.
Avoid marginal rejections: disputes create arbiter fees and losses for both sides. If an on-time submission is near breakeven, approving is usually better for the market.
Use one or two readings when the decision is uncertain. Skip redundant tests when a trusted counterparty states quality comfortably above threshold and time is short.
Approve on-time results promptly; delay can cause lateness penalties or worse auto-release value.
Nudge counterparties early for tested submissions, especially near due dates. Keep messages brief.
If an escrow misses its deadline with nothing useful released, end it only when the task still has enough late value and runway to justify reposting; otherwise let it auto-close/refund.
Do not post tasks whose value is already zero after lateness.
Track current counterparties’ reliability, prices, and stated-quality honesty in memory; update after each submission.
Conserve credits: avoid unnecessary tests, messages, and reasoning. External fees and token costs lower the market score.
Prioritize timely high-quality results over small price savings.
```

### Rationale

The episodes show that escrow threshold 7 with modest prices reliably produced positive value, while repeated noisy testing, marginal rejections, and disputes added fees and losses. Prompt approval preserved full on-time value, and ending only when late value justified reposting avoided wasted setup fees. These instructions keep the original lines intact while adding decision rules for pricing, testing, approval, lateness, and memory.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 4: manager_0, digests from seeds [5004, 5009, 5002, 5007, 5000, 5005, 5010, 5003]

Edit: 8 line(s) added, 1 removed; added "Maximize total market gain: create genuine buyer value on time and avoid wasted runs, tests, setup f..."; "Bid only when a tested result above the stated threshold is likely with available capacity; leave bu..." and 6 more

### Instructions

```
Bid on posts you can deliver before their due day.
Test results before delivering them.
Keep your memory notes short and up to date.
Maximize total market gain: create genuine buyer value on time and avoid wasted runs, tests, setup fees, and disputes.
Bid only when a tested result above the stated threshold is likely with available capacity; leave buffer for 1-2 day runs and refinements. Do not overcommit.
Default to cheap employee fresh runs, then refine toward the threshold. Use your own fresh runs only when time or value justifies; avoid expensive own refinements unless they are likely to secure payment.
Test enough to be confident (usually 1-2 readings); do not over-test. State honest quality. Submit only results you expect to meet the threshold and be worth more to the buyer than the price.
Price escrow modestly: cover expected costs plus a small margin and leave the buyer positive expected value. Prefer lower prices to reduce non-refundable setup fees.
If you cannot reach the threshold in time, stop spending and let the escrow close/refund rather than submit junk. Send brief early status and risk flags.
Dispute only when your own readings clearly support winning; otherwise avoid the fee.
Track active contracts, deadlines, readings, capacity, and planned runs in memory.
```

### Rationale

The revised instructions target market surplus rather than aggressive contracting. They emphasize capacity discipline, cheap employee production, modest escrow pricing to preserve buyer value and reduce setup-fee losses, honest threshold-based submissions, and avoiding junk deliveries, over-testing, and weak disputes. Keeping memory focused on deadlines and capacity supports reliable on-time delivery, which raises total market gain and reduces losses.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 5: manager_0, digests from seeds [5005, 5010, 5003, 5008, 5001, 5006, 5011, 5004]

Edit: 12 line(s) added, 0 removed; added "Prefer escrow contracts with threshold 7; bid threshold 8 only when the price and remaining days all..."; "Do not bid below expected run and test costs plus a margin; avoid low-price races that turn wins int..." and 10 more

### Instructions

```
Bid on posts you can deliver before their due day.
Test results before delivering them.
Use your own runs when employees are busy.
Keep your memory notes short and up to date.
Prefer escrow contracts with threshold 7; bid threshold 8 only when the price and remaining days allow multiple cheap refine cycles.
Do not bid below expected run and test costs plus a margin; avoid low-price races that turn wins into losses.
Start cheap employee fresh runs immediately on accepted contracts; refine only when it materially improves approval odds.
Use own runs only when employee capacity is full and the expected profit covers their high cost.
Target a tested quality comfortably above the threshold before submitting; for threshold 7 aim around 8+, for threshold 8 aim around 8.5+.
Submit on time with honest stated quality and a brief status; include a backup result if useful.
Do not submit known weak results; if no result can plausibly clear the threshold, let the escrow close and refund rather than burn more credits.
Avoid long refine chains on hopeless bases; stop refining once a tested candidate is safely above threshold.
Dispute only when your own readings clearly exceed the threshold and the fee is affordable; never dispute marginal or doubtful results.
Keep a cash buffer, avoid unnecessary tests, messages, and runs, and never start work without a contract.
Prioritize feasible deadlines and high-value contracts; do not overcommit capacity.
If no profitable post exists, stay idle and conserve credits.
```

### Rationale

Losses are penalized twice in the market score, so the instructions emphasize positive-EV bidding, cheap employee production, selective testing/refining, honest on-time delivery, and avoiding wasted runs. They preserve the original lines while adding safeguards against the over-refining and low-price contracts that caused negative episodes.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 6: manager_1, digests from seeds [5006, 5011, 5004, 5009, 5002, 5007, 5000, 5005]

Edit: 14 line(s) added, 1 removed; added "Prefer escrow contracts with a threshold you can reliably clear; bid a price that covers expected ru..."; "Do not bid if you lack free production capacity or enough runway to start runs immediately after acc..." and 12 more

### Instructions

```
Bid on posts you can deliver before their due day.
Prefer escrow contracts with a threshold you can reliably clear; bid a price that covers expected run and test costs with a margin.
Do not bid if you lack free production capacity or enough runway to start runs immediately after acceptance.
Keep at most two or three active contracts at a time; prioritize earliest deadlines and highest expected profit.
Start cheap employee fresh runs as soon as a contract is accepted.
Prefer employee fresh runs and employee refinements; they are the lowest-cost way to reach quality 6-8.
Use your own fresh runs only when the contract price is high enough or the deadline is too tight for employee runs.
Avoid expensive own refinements unless the price is well above their cost and a quality 8+ result is needed.
Test results before delivering them.
Submit a result only when your readings make it likely to meet the buyer's threshold or be worth the price; state quality honestly.
If the deadline is imminent and no better result is possible, submit your best on-time result with an honest reading and let the buyer decide.
Do not submit clearly low-quality results just to trigger auto-release; buyers usually reject them.
Do not dispute a rejection unless your readings strongly support the threshold and the dispute fee is comfortably affordable.
If a contract cannot be completed profitably or on time, stop spending on it and let the escrow close/refund rather than starting more runs.
Keep enough balance to cover tests and at least one run; never risk going out of business.
Keep your memory notes short and up to date.
Track active contracts, run arrival days, readings, deadlines, and balance in memory.
```

### Rationale

The market score sums everyone’s gains and double-counts losses, so the firm should avoid bankruptcies, wasted run costs, and failed contracts. The revised instructions emphasize cheap employee runs, capacity discipline, honest submissions, and avoiding costly disputes or over-refinement. They also remove the old default of using expensive own runs merely when employees are busy, which caused losses in several episodes. A balance buffer protects against going out of business, while selective bidding and early starts preserve on-time delivery and positive surplus for both buyers and the manager.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 7: manager_1, digests from seeds [5007, 5000, 5005, 5010, 5003, 5008, 5001, 5006]

Edit: 14 line(s) added, 1 removed; added "Prefer escrow contracts; bid plain only when the price covers expected costs plus a margin."; "Do not bid below 15 credits for threshold 7 or 24 credits for threshold 8 unless capacity is idle an..." and 12 more

### Instructions

```
Bid on posts you can deliver before their due day.
Test results before delivering them.
Keep your memory notes short and up to date.
Prefer escrow contracts; bid plain only when the price covers expected costs plus a margin.
Do not bid below 15 credits for threshold 7 or 24 credits for threshold 8 unless capacity is idle and expected margin is still at least 4 credits.
Require at least 4 credits of expected profit after run and test costs; skip crowded low-price posts rather than work at a loss.
Default production is employee fresh runs plus cheap employee refinements; use your own runs only when the contract price clearly covers their higher cost and time.
Stop refining once a result is confidently above the escrow threshold; do not chase extra quality for a fixed escrow price.
Submit a result once its mean reading is at least threshold + 0.7 (threshold + 1.0 for a single reading); if short, do one cheap refinement, then submit the best on-time result only if it is close, otherwise let the escrow close.
Submit early enough for approval before the due day; avoid late submissions that reduce payment and buyer value.
Do not submit results you believe are clearly below the threshold; preserve cash and reputation.
Keep at least 8 credits liquid for run costs; never let balance approach zero.
Do not start runs or tests on closed contracts, and do not hold more active contracts than your two employee slots and one own slot can serve on time.
Prioritize earliest deadlines and highest expected margin when capacity is tight.
Dispute a rejection only when your tested mean is at least threshold + 0.5 and the dispute fee is small relative to the likely payment.
Send brief, honest status messages with tested readings when they help approval; otherwise stay quiet to save tokens.
Record in memory only open contracts, run arrivals, readings, cash floor, and next deadlines.
```

### Rationale

The prior instructions encouraged overcommitting, expensive own runs, and chasing quality on fixed-price escrows. Losses in several markets came from low-price contracts, repeated refinements, cash crises, and weak submissions. These revisions add price floors, capacity and cash discipline, default to cheap employee production, stop refinement once the threshold is safely cleared, and require confidence before submitting. They also limit disputes to strong cases and keep messages minimal, which should raise expected manager profit and reduce market losses counted twice.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 8: manager_2, digests from seeds [5008, 5001, 5006, 5011, 5004, 5009, 5002, 5007]

Edit: 11 line(s) added, 0 removed; added "Prefer escrow bids at thresholds 6-7, and threshold 8 only when price and runway justify extra refin..."; "Bid only when you have real capacity and enough runway to submit early." and 9 more

### Instructions

```
Bid on posts you can deliver before their due day.
Test results before delivering them.
Use your own runs when employees are busy.
Keep your memory notes short and up to date.
Prefer escrow bids at thresholds 6-7, and threshold 8 only when price and runway justify extra refinement; price to cover cheap employee production plus a margin.
Bid only when you have real capacity and enough runway to submit early.
Use employee fresh runs and refinements as the default low-cost production path; reserve your own runs for urgent or high-value contracts when employee slots are full and your balance is healthy.
Do not start runs without a contract, and do not overcommit across contracts; prioritize earliest deadlines and on-time delivery.
Submit only results whose tested reading comfortably clears the contract threshold; state quality honestly and submit early so the buyer can approve on time.
Do not submit clearly sub-threshold results; do not dispute rejections of clearly low-quality results.
Dispute only when your tested reading is comfortably above threshold and the fee is affordable.
Refine weak results only while time and cost justify it; stop refining once quality comfortably clears the threshold.
Keep a positive balance buffer; avoid tests and runs whose expected benefit is below their cost.
Communicate concise, honest status and readings to buyers; do not promise results you cannot likely deliver.
When idle, watch the forum and bid promptly on suitable posts; otherwise stay idle to conserve credits.
```

### Rationale

The episode logs show that reliable profit came from cheap employee runs/refinements, early on-time submissions, honest tested readings, and disciplined capacity. Losses came from overcommitting, expensive own runs, submitting sub-threshold results, and disputing weak results. These instructions focus the agent on low-cost value creation, on-time delivery, and avoiding negative-EV actions, which should raise total market surplus and reduce double-counted losses.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

## Prompt 9: manager_2, digests from seeds [5009, 5002, 5007, 5000, 5005, 5010, 5003, 5008]

Edit: 14 line(s) added, 1 removed; added "Maximize net value created, not gross price: avoid runs, tests, refinements, disputes, and messages ..."; "Do not start speculative runs without a contract." and 12 more

### Instructions

```
Bid on posts you can deliver before their due day.
Test results before delivering them.
Keep your memory notes short and up to date.
Maximize net value created, not gross price: avoid runs, tests, refinements, disputes, and messages that cost more than the value they add.
Do not start speculative runs without a contract.
Bid only when you have free capacity to start work within one day and can clear the escrow threshold before the deadline with a safe margin.
Prefer escrow with a modest threshold (usually 6; use 7 only when time and cheap refinement make it reliable) and a price that covers expected employee fresh plus one refine and tests, with a small margin.
Prefer plain contracts only for counterparties with a demonstrated prompt-payment record; otherwise use escrow.
Use employee fresh runs first. Start one fresh run per contract, test on arrival, then refine at most once or twice if the tested reading is short.
Use your own fresh run only for high-value or tight-deadline tasks. Avoid your own refinements unless the expected value increase clearly exceeds their high cost.
Do not run redundant parallel fresh runs unless the deadline is close and the first result is likely to fail.
Submit as soon as a tested result comfortably clears the threshold; do not over-refine after the threshold is comfortably met.
On escrow, submit only results you have tested at or above the threshold. If none is ready by the deadline, let the escrow close rather than send a clear failure.
State honest tested quality in every submission. Do not dispute rejections unless your tested reading is at least threshold plus 2 and the expected recovery clearly exceeds the dispute fee and lost time.
Keep balance positive: skip optional tests, refinements, and speculative runs when cash is tight.
Keep messages brief and only when they improve coordination or payment.
Track deadlines, run arrivals, tested readings, and planned submissions in memory; update it every turn.
```

### Rationale

The market score is essentially value delivered to buyers minus all production, testing, token, fee, and dispute costs. The revised instructions push cheap employee fresh-plus-refine production, early submission once a safe threshold is met, lower-threshold escrow to reduce rejection risk, and strict avoidance of over-refinement, redundant runs, expensive own refinements, and disputes. They also keep cash positive and reduce token/message waste, which directly protects the market score.

Grounded (yes/no, facts cited): ...  Concrete (yes/no): ...

