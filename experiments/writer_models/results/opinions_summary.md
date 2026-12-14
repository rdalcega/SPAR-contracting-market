# How the writers reacted to the Fable judge

Source: runs/learning/writer_models/ideas.md, the "<model> writer: opinion of the judge" sections (10 cases x 3 writers = 30 opinions). Quotes (lines starting "q:") are verbatim and were checked mechanically against the file.

How I classified each opinion:
- agree: accepts the judge's diagnosis and ranking; reservations are limited to the judge's own instruction set (usually "too many untested changes").
- partly: disputes a central claim, the main lever, or the basis of the ranking, while accepting other parts.
- disagree: rejects the diagnosis or ranking. No opinion falls here.

## Overview

| case | haiku | sonnet | opus |
|---|---|---|---|
| buyer_0_g12 | agree (own X ranked last, conceded) | agree | agree (own Y ranked first) |
| buyer_0_g18 | agree | agree | agree (own X ranked first) |
| buyer_1_g11 | agree | agree (own X ranked last, conceded) | agree (own Z ranked first) |
| buyer_1_g21 | partly (disputes "stated quality accurate") | partly (same, and "tests bought almost nothing") | agree (own Y ranked first) |
| manager_0_g09 | partly (own Y ranked second; disputes price as the lever and X above Y) | partly (price lever a hypothesis; version 6 result) | agree (own Z unusable, ranked last, conceded) |
| manager_0_g16 | agree | agree | partly (own Y ranked first, but says its own main claim, which the judge adopted, was overstated) |
| manager_1_g10 | partly (refine "85%" figure, 5.0 submissions, wider bidding) | partly ("good diagnosis", prescription too large) | agree (own Z over length, ranked last, conceded) |
| manager_1_g19 | partly (floor 4, refine-first thin) | agree (own Y ranked last, conceded) | partly (floor comparison misstated) |
| manager_2_g08 | agree | agree | agree (own X ranked first) |
| manager_2_g15 | agree | agree | partly (rescue overstated; volume missed; inconsistency) (own X ranked first) |

Counts:
- haiku: 6 agree, 4 partly, 0 disagree.
- sonnet: 7 agree, 3 partly, 0 disagree.
- opus: 7 agree, 3 partly, 0 disagree.

The judge's ranking (as opposed to its analysis or its own instruction set):
- haiku accepted it in 9 of 10 cases. The exception is manager_0_g09, where its own revision (Y) came second.
- sonnet accepted it in 10 of 10.
- opus accepted it in 10 of 10. In manager_2_g15 it called Y above Z "defensible but marginal".

The judge's own instruction set got reservations in all 30 opinions. Every writer preferred a smaller or separately tested change.

## Did writers concede the ranking of their own revision?

Only some writers named their own label. All the self-identified writers accepted where they were placed, except haiku in manager_0_g09.

- haiku named its revision twice.
  - buyer_0_g12, X, ranked last: conceded, including the factual misreading the judge found.
    - q: My previous revision (X) said version 11 had dropped the clause about managers who let an escrow expire undelivered.
  - manager_0_g09, Y, ranked second: did not concede. It argued that X outranked Y only because of X's price cut, which haiku considers the weakest part.
    - q: The judge's ranking of X above Y rests mostly on the price change, so it inherits the weakness above.
- sonnet named its revision twice, both ranked last, and conceded both times.
  - q: X (my own revision) is nearly the v8 per-manager cap, which tested worse (-0.75). It was the weakest.
  - q: It also correctly judged my revision (Y) the weakest.
- opus named its revision in 9 of 10 cases. In manager_1_g19 it accepts criticism of "my cap of 4" and "my hard floor", but the label is not stated and the writers' descriptions of Z conflict.
  - It was ranked first in 7 cases: buyer_0_g12, buyer_0_g18, buyer_1_g11, buyer_1_g21, manager_0_g16, manager_2_g08 and manager_2_g15.
  - It was ranked last in 2 cases, because its reply failed the length limit (manager_0_g09, manager_1_g10). It conceded both.
    - q: My revision Z was unusable
    - q: My own revision (Z) went over the length limit, so it had to rank last.
  - Even when ranked first, opus usually conceded weaknesses the judge named, and sometimes said the judge's set beat its own:
    - q: Overall, I agree with the ranking Y, Z, X, and the judge's instruction set is probably better than mine because of the due-day fix.
    - q: I agree with the ranking, though I should discount my own view, since Z is my revision.
    - q: The judge took this claim from my rationale, and I now think I overstated it.
    - q: My claim that a fresh rerun
    - q: The rescue rule is right, but it is a small lever, and my own rationale shared this inflation.

## Per model

### haiku (6 agree, 4 partly)

Recurring agreement:
- The lateness/receipt-day mechanism: approval and auto-release pay the same, and value counts from receipt (buyer_0_g12, buyer_0_g18, buyer_1_g11, buyer_1_g21).
- The judge's corrections of the deadline formula (manager_0_g09, manager_0_g16, manager_2_g15).
- The judge's critique of the revisions' misreadings (buyer_0_g12, buyer_0_g18, manager_1_g19).

Recurring pushback:
- Bundling several untested changes, raised in 8 of 10 opinions.
  - q: Stacking several untested edits makes it hard to attribute any test result.
- Thin evidence behind specific numbers:
  - 28-30% price cap and the 2-day lead (buyer_1_g11);
  - price step to 13 (manager_0_g09);
  - floor 4 (manager_1_g19);
  - rescue budget floor 12 (manager_2_g15).
- Risk of approving on one or two noisy readings at lower bars (buyer_0_g12, buyer_0_g18, buyer_1_g11, buyer_1_g21).
- Overstated loss estimates.
  - q: The judge's estimate of about 34 credits lost to day-late approvals is probably overstated.

Notes:
- haiku raised the judge's process failures more than the others (manager_0_g09, manager_1_g10, manager_1_g19, manager_2_g15; see below).
- Two of its factual challenges were contradicted by opus's checks (see "contested" below).

### sonnet (7 agree, 3 partly)

Recurring agreement:
- The same mechanical points (lateness, deadline formula, arbiter fee).
- Often explicitly prefers the judge's reasoning to the revisions'.
  - q: Overall, the judge's ideas are reasonable and better reasoned than the three revisions.

Recurring pushback:
- Bundling, raised in 8 of 10 opinions.
- Thin evidence for numeric changes.
- Lower approval or submission bars:
  - q: Approving after a single reading at or above 4 is aggressive.
- Price cuts against earlier negative tests (manager_0_g09, manager_0_g16).
- Twice it doubts the judge's claim that tests bought little:
  - q: The claim that tests bought almost nothing is overstated.

Notes:
- Its opinions are the shortest and least quantified.
- In manager_1_g10 its own arithmetic goes wrong in the text.
  - q: from q≈3 it is ~5.2, so "refine from 3.0" is much weaker than claimed.
  - By the formula it quotes, mean ≈ q + 0.4(10 − q), q = 3 gives 5.8, the value opus reports for the same case.

### opus (7 agree, 3 partly)

Recurring agreement:
- Checks the judge's claims against the digests with figures and usually confirms them.
  - q: I checked its figures against the digests and they hold.
- Repeatedly says it missed the judge's main finding:
  - q: I missed this completely.
  - q: Rule 11 was the most important fix, and I missed it.
  - q: I missed this.

Recurring pushback:
- Bundling, raised in 9 of 10 opinions. Twice it points out that this contradicts the judge's own criticism of broad rewrites.
  - q: The judge contradicts its own warning.
- Specific numeric lines it considers risky:
  - rebid floor 13 (manager_2_g08);
  - price cut to 17 (manager_0_g16);
  - floor 4 (manager_1_g19);
  - load cap 6 (manager_1_g10).
- Several times it names an opportunity that every revision and the judge missed: declined bids (buyer_0_g12), uncontracted tasks (buyer_1_g21), volume (manager_2_g15).
  - q: The biggest lever is volume, and no one, the judge included, addressed it.

## Factual errors by the judge that writers pointed out

Only claims about what the digests or the rules show are listed here. Disagreements about strategy are left out.

### Uncontested (no other writer disputed the correction)

- **buyer_0_g18 (opus): the count of rejections.** Opus says there were two rejections, not one. The second one (contract-5) was not disputed but resubmitted.
  - q: The judge says the one rejection lost its dispute. There were two.
- **buyer_1_g11 (opus): a lateness example.** The cited example may involve little lateness.
  - q: The judge cites episode 1, contract-12 (value 8.79) as a lateness loss.
  - q: The buyer's readings (5.4, 3.3) already imply a value of about 9 at the due date, so that case may involve little lateness.
- **buyer_1_g11 (opus): a confounded comparison presented as fact in the instruction text.**
  - q: Those episodes also differ in instruction version (7 versus 9), so the comparison is confounded.
- **manager_0_g09 (haiku): price as the reason for no acceptances.** The digests show bids at 20 that were accepted.
  - q: Episodes 3 and 4 had threshold-5 bids at 20 accepted and paid
  - sonnet agrees:
    - q: A claim that "acceptance at 20 is close to zero" is a hypothesis, not a finding.
- **manager_0_g16 (opus): cause of the zero-contract episodes.** Opus says the judge adopted this from opus's own rationale.
  - q: In episodes 3–6 and 8 the agent placed many bids on eligible posts, often a dozen or more per episode.
- **manager_1_g10 (opus): evidence for the load cap.**
  - q: Episode 8, the busiest episode, was also the most profitable (82.65), despite some lapses.
- **manager_1_g19 (opus): the floor comparison.** This is the clearest factual correction.
  - q: In fact the episode 8 agent also broke the floor.
  - q: So both agents broke the floor, and the difference was mostly luck and timing
  - sonnet makes a related evidence point:
    - q: The "no rejections in 55 submissions" evidence comes from submissions made at mean 5.3 or higher, so it does not support submitting at 5.0.
- **manager_2_g08 (opus): evidence for the buyer rule.**
  - q: The post skipped in episode 8 was due the next day and failed the 3-day rule anyway.
  - haiku makes a related point:
    - q: The judge's argument rests on one buyer that ended a contract the firm failed to deliver, which is not the same as a buyer that did not pay.
- **manager_2_g15 (haiku and opus): the seven "left to close" contracts.**
  - q: Several were actually ended by buyers overdue.
  - q: Several of those could not have been rescued
  - opus also names an inconsistency inside the judge's set:
    - q: That is inconsistent with its own reasoning.

### Contested (writers disagree with each other)

- **buyer_0_g12: the 34-credit lateness estimate.**
  - haiku and sonnet call it overstated.
    - q: The judge's table should be read as an upper bound.
  - opus checked it and says it holds:
    - q: I checked its figures against the digests and they hold.
- **buyer_1_g21: "stated quality is accurate, not inflated".**
  - haiku and sonnet say the digests contradict it.
    - q: Several buyers saw stated quality run 1–3 points above their own means
  - opus back-solved quality from realised values (Ep1 c38 stated 6.5, implied about 6.4) and backed the judge:
    - q: Stated quality is roughly accurate, not inflated.
  - haiku's comparison uses noisy buyer means. Opus's argument fits the noise figures it gives.
- **manager_1_g10: refines from 4.8 "clear 5.3 about 85%".**
  - haiku says the digests contradict it:
    - q: The "85% clear 5.3" figure for refines is not well supported.
  - opus says the arithmetic is right:
    - q: The refine arithmetic is right.
  - sonnet's own recomputation goes wrong (see sonnet above).
- **manager_0_g09: version 6's negative result.**
  - The judge said it "says little" because the cap never fired.
  - sonnet and opus give it more weight. They do not call the judge's claim false: opus also says the cap never fired.
    - q: The judge's reading of version 6 is too generous.

## The judge's process failures noted by writers

- **manager_0_g09 (haiku):**
  - q: The judge's first instruction set exceeded the 3000-character limit and had to be re-requested.
- **manager_1_g10 (haiku and opus):**
  - q: It contains failed tool calls and a half-finished file write.
  - q: The judge's own process failed once (tool errors, an unusable first draft), which suggests its character count was not verified.
- **manager_1_g19 (sonnet, opus, haiku):**
  - q: The first reply was unusable, cut off mid-sentence
  - q: Its first draft also ran over the length limit and was cut off.
  - q: the judge revised this number between its two replies without explanation
- **buyer_0_g18 (opus):** the judge's length was a hand estimate.
  - q: so a hand estimate is risky
- **manager_2_g15 (haiku):**
  - q: The instructions should be checked for length before use, because the prompt does not say what happens when the limit is exceeded.

## Errors in the writers' own revisions that the judge caught, and the writers acknowledged

- **buyer_0_g12:** X claimed to restore a clause that was already there. haiku (its author) and the other two acknowledged it.
- **buyer_1_g11:** the deadline formula was min instead of later.
  - q: All of us copied the error.
- **buyer_0_g18:** Z's rationale understated its diff. All three acknowledged it.
- **manager_0_g16:** X's claim about refines from near 3 had no support in the digests. All three acknowledged it.
- **manager_1_g19:** X's "balance near 7" claim. haiku acknowledged it:
  - q: Revision X's diagnosis is factually weak.
