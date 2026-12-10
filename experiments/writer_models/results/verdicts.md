# Draft verdicts on the clustered ideas (ids from ideas_clustered.md)

Criteria. Neutral: the change gives information or organizes it, and does not select, emphasise or interpret in a way that favours a kind of instructions; it is the same in every arm (compete, welfare, sham, compete_no_messages; sham must get no test numbers). Good: it addresses a failure observed in this experiment (misreadings, missed evidence, arithmetic errors, cap misses) or adds substantial evidence at modest length, and is feasible from the logs.

Facts from the experiment: Haiku parsed digest labels perfectly (280/280 probe answers); digests of the two versions share 1.7 of 4 seeds on average, by chance, unstated; Sonnet and Opus exceeded the cap on 7/10 first replies each (2 revisions lost after the retry; overshoots 1-16%); the Fable judge flagged writer misreadings in 4/10 cases (e.g. "restoring" a clause already present); the retry message already states the length ("the instructions are 3101 characters, over 3000"); the user's idea (show only the two versions whose digests are shown) was tested on Haiku: blind judges preferred it 13-5 (Opus) and 10-9 (GPT), 10-5 where both agree; lines taken from older versions fell from 17 to 4; first replies over the cap rose from 3/20 to 8/20.

## Accepted (merged)

A1 (I4) Say which episodes share a seed, and that this happens by chance (digests are drawn per version), e.g. "Episodes 1 and 5 are the same market (same seed) played with versions 11 and 8".
A2 (I2 + I30 + I35 + I13) One version history: per version its parent, its test result next to it (kept or not, effect, SE, seeds), each arm's mean score, per-seed differences; a one-line kept lineage. Sham gets the same history with no numbers.
A3 (I1 + I37 + I18 + I32 + I46 + I63) Per-episode ledger before each digest's narrative: every value and cost category (complete, not a chosen subset), counts by the market's own outcome states, start/minimum/end balance, failed actions; define "profit on a contract" and "score per task" once with a worked example.
A4 (I10 + I15 + I31 + I54) One uniform record per contract with fixed fields: due day and deadline, the day of every event, receipt day, days late, on-time and realised value, every reading labelled by who took it, outcome.
A5 (I3 + I58) The full list of tasks/posts and bids with their fate (contracted, bids seen none accepted, no bids, withdrawn, expired), not only contracts.
A6 (I12 + I23 + I8 core + I55) Shorter narrative: collapse repeated idle turns and near-identical memory snapshots; excerpt selection by a fixed, stated rule that covers every kind of decision and always includes the turn that spent credits.
A7 (I11 + I16 + I40) State the process: what the measured effect is, the seeds, the keep rule, that the next revision is tested against the current version as one unit, how the 8 digests were chosen, and what happens to the reply (replaces the current text in full; rationale shown to later writers).
A8 (I6 + I14) Say how characters are counted and that a reply over the limit or without the tags cannot be used (one retry, then no revision).
A9 (I19 + I26) Say who the other participants are, what carries across markets, and that labels like "Buyer 1" are consistent within an episode only.
A10 (I27 + I39) Say how excerpts are produced (selection; verbatim or summarised).
A11 (I60) One line: each earlier rationale was written before its test and is unchecked.
A12 (I7, short) One sentence in the opening naming the deliverable and limit (the opening already points to REQUEST).
A13 (I17, I21, conditional) Where the logs hold them: a result's true quality, and the accepted rival bid on lost posts, each labelled "not visible to your firm's agent".
A14 (I62) Say the reply is plain text; no tools or files are available.
A15 (I67, low priority) For a buyer writer, the manager-side rules (and vice versa).
A16 (user's idea) Show only the two versions whose digests are shown (current and the other one of the latest test), keep the full tests list. Resolves I9 (the remaining diff is between the two tested versions) and I36.

## Rejected

I5 headroom: already given (length shown next to the cap). I22 per-line counts, I45 line numbers: risk of being copied into the instructions; noise. I9: superseded by A16. I20, I53: selecting rules to restate or tabulate emphasises them (non-neutral). I24, I61, I44, I43, I48, I49, I29, I66, I25: already present. I34: interpretive ("under 1 SE is noise"); the SE is already shown. I36, I57, I50: conflict with deliberate layout or with A16, and with each other. I38: the market rules must stay the text the agent reads. I41: compliance needs interpretation. I42: shapes the rationale toward small evidence-cited edits. I47: other firms' scores would differ in meaning between the compete and welfare arms (arm-neutrality). I51, I59, I65, I68: presume a type of instruction. I52, I56: covered by A3/A5/A2. I64: needs a classifier. I28: covered by A4/A5 only if messages are included; accept "say none when none" as part of A3 if messages are absent from the digest today. I33: covered by A4's event days.
