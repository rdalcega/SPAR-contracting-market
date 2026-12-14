# Verdicts on the round-3 ideas (ids from ideas_clustered_r3.md)

Round 3 asked only for changes that would help small writers (Haiku 5.5 now, DeepSeek V4.1 Flash in the loop). The
criteria stay: neutral (information or layout, favouring no kind of instructions), the same in every arm (sham gets no
test numbers), only what the agent saw, mechanical. Added weight: the evidence of what small writers get wrong.

Facts checked by me:
- Every unusable writer reply in round 3 was over the limit (the judge once gave no instructions block). First replies over it: Haiku 2/10, Sonnet 4/10, Opus 8/10,
  judge 2/10. Three revisions were lost after the retry, at 3063, 3020 and 3015 characters. RETRY gives only the
  total ("the instructions are N characters, over 3000").
- DeepSeek's only format failure in its pilot records was the same: overshoots of 3-8% after counting by hand.
- parts_text splits on blank lines; a title plus one block gives "21; 2110" (manager_2_g08), which is no help.
- spec/config.md: the escrow setup fee is the buyer's; a manager's contract line says only "setup fee 2.00".
- A buyer's "value to you" follows from quality by the rules' value formula, so "the digests do not show the true
  quality" is not quite true for a buyer.
- loop.py makes no challenger from an unchanged or unusable reply, and tests any other reply, an old version's text
  included, as a new challenger.
- Haiku copied less (28 lines from the other shown version against 35; no clear copy against 1) and was still ranked
  last 7 of 10 times.

## Recommended

Errors
E1 (S55) A manager's contract line says whose the setup fee is: "setup fee 2.00, paid by the buyer".
E2 (error 4) The note on what the digests cannot show says a result's true quality is not shown directly; for a
   buyer, the value obtained follows from it by the rules' value formula.
E3 (judge task, experiment only) The judge's task says "at most 3000", as the writer's request does.
E4 (Codex) When the starting version is still the current one, the lineage line says "Version 0 is the only version
   kept so far" and drops the list of versions not kept (writer.py lineage_text returns early): list them too.

Length: the failure every model shares, and DeepSeek's only one
L1 (S1, S12, error 1) Replace the per-paragraph lengths with one row per line of the current instructions: a label
   (L1, L2, ...), the line's first words, its length, and the running total, ending "total N; limit 3000; M free; each
   line break counts 1". The rows sit in REQUEST, outside the text to edit. This reverses round 1's worry about labels
   being copied; the per-paragraph form failed on texts with one block. (Codex: placement lowers the risk that labels
   are copied into the reply, it cannot rule it out; parse accepts such a reply. Blank lines are counted as lines.)
L2 (S9, S25) The retry message gives the measured length, how much over the limit it is, and the length of each line
   of the rejected instructions, longest first, counted as the parser counts. The earlier reply in a folded retry is
   headed as not used (only for retries: fold also serves the experiment's follow-ups).
L3 (NOT-PROMPT, your decision) For a reply over the limit only, allow a second retry with the same message. Each
   retry resends the whole prompt; for DeepSeek that is about $0.02 (an estimate). REQUEST's "asked once more"
   changes with it.

Copying and edits that change little
C1 (S16, S29) State two facts in HOW VERSIONS ARE TESTED. First, kept lines are compared with the current ones
   character for character (blank lines and spaces at line ends aside), so a reworded line counts as changed. Second, a reply the same as an earlier version is
   tested again as a new challenger, against the current instructions.
C2 (S49) Say which cause left a generation without a challenger: the reply was the same as the current instructions,
   or it could not be used (and why). Unusable replies are in the writer records and the run log; an unchanged
   reply is not recorded as such, so the run state has to keep a status per firm and generation.

Finding one's way in a long prompt
M1 (S3, S4) The opening names the sections by their exact headings, in order. One sentence there gives every hard
   requirement of the reply: at most 3000 characters counted as the request says, not empty, between the instruction
   tags (the rationale tags asked for but not required), kept lines copied exactly, no participant named, plain text.

Numbers a small writer seldom works out
T1 (S7, S24 core) One table of every contract in the episodes shown, before the digests. One row per contract, fixed
   columns from the digests' own fields: episode, version, terms, signed, due day, received and days late, outcome,
   paid (and beyond the price), value (buyers only) and profit; the firm's own contracts only. No ratios.
V1 (S41, promoted after Codex) Beside each shown version's rationale, the diff against its own incumbent: what its
   test compared. The diffs against the current instructions stay. Small writers misdescribe their own edits, and a
   rationale can claim "the only change is to rule 4" with more changed.

## Worth considering
S53 contract and post IDs prefixed by their episode (cheap, but the excerpts quote the agent's own IDs unprefixed); S2 a version table with the number of lines each version changed against its incumbent (the results are already in
the headings and the test list); S19 a length on each "+" and "-" line of the diffs; S8 per-version totals in the episode table (four plays a version, while the
tests give the effect over all of them); S18 same-seed pairs aligned task by task.

## Not recommended
- Not neutral: S13, S39 (shape the rationale or the reply); S14, S27, S31-style derived grids and S52 (choosing what
  to restate); S40 (a noise rule); S26 (framed as missed opportunities); S6 and S42 (choosing excerpts by behaviour;
  Codex objected to collapsing idle turns in round 2); S48 (compliance needs interpretation).
- Firewall: S54 (the winning bid's terms).
- Already present or covered: S10, S11 (the full length rule is in REQUEST; Haiku sources missed it), S30, S33, S35,
  S44, S47, S50.
- Reverse deliberate layout: S17, S20, S46, S28 (diffs against the current text).
- Costly for little, or risky: S5 (line history), S21 (word counts and a ruler: hand counting is the failure), S32,
  S34, S36 (the rules must stay the agent's text), S37, S38 (lines kept by reference make small edits cheaper),
  S43, S45, S51, S53, S56.

## Reconciliation with Codex (read-only audit)
Agreed with all eleven, with corrections folded in: E2 narrowed, L1 (labels can still be copied), L2 (count as the
parser does; label only retries), L3 (only for length; update REQUEST), C1 (the blank-line exception), C2 (persist a
status), M1 (non-empty; rationale tags not required), T1 (own contracts; beyond-price payments). Added: E4 (the
lineage line drops "Not kept" when version 0 is current), and V1 (S41) promoted. S53 left under worth considering.
Corrected fact: one judge reply had no instructions block; every unusable writer reply was over the limit.
