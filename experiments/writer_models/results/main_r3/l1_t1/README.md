# L1 and T1: the evidence for the user's decision (2026-12-11)

The user approved the round-3 list except L1 (per-line lengths with labels and a running total) and T1 (a table
of the firm's own contracts), and asked for the case for each. Nothing here calls a model. `proto.py` renders both
on three round-3 cases from r70 (`*.txt`); `claims.py` compares writers' own length estimates with measured lengths.
Both are sketches (run from the worktree root; proto.py takes an output folder).

Length, first replies over the limit (rounds 1 / 2 / 3, 10 cases each):
- Haiku 0 / 1 / 2;
- Sonnet 7 / 5 / 4;
- Opus 7 / 6 / 8.

Round 3 added per-paragraph lengths; overshoot did not fall (12/30 to 14/30 in rounds 2 to 3). Lost after the retry:
3 / 0 / 3.

DeepSeek (pilot 8 rerun, old layout):
- 3 of 20 first replies over;
- it estimates by line ("Each line ~120-180 chars. 18 lines ~2700");
- its last estimate was off by a median of 249 characters (max 1,089), too low in 8 of 11.

Size:
- L1: 14-35 rows, 0.8-1.8k characters.
- T1: 6, 50 and 91 contracts, 0.75k-10.6k characters (at most 2.5% of the prompt).

Haiku reported finding "multi-step arithmetic across contracts error-prone" (`ideas_clustered.md`, last section).

Recommendations:
- L1-lite: per-line lengths in today's format, without labels or a running total. It fixes the one-block error
  ("21; 2110") and has no copying risk.
- T1: test first, with a Haiku reading probe with and without the table; leave it out if no run is wanted.
