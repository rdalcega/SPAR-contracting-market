# Writer layout replay (2026-12-10)

Recorded writer turns of the Haiku compete run (r70), sent again to the same writer (Haiku 5.5 on claude_code): the
prompt they had (old), and this branch's prompt (new), which shows other versions as diffs from the current
instructions, repeats the current instructions before the request, states their length and lets the writer change,
add or remove any line. 30 cases: the 16 clear copies of r70 and 14 others (simulate.py). Notional cost about $1.40.

- `results/replay1`: old and new replies, `metrics.json` (analyze.py, with r70's own replies as "recorded"), and the
  blind judges: packets in `judge/`, verdicts in `judges.json` as [better, rationale A accurate, rationale B accurate],
  and `judge_key.json` for which of A and B is old.
- `results/replay2`: the new prompt sent again after diffs gained positions ("@ after ..."); the old replies are
  replay1's.

| Per reply | r70 recorded | Old, again | New | New, positions |
|---|---|---|---|---|
| Closer to another earlier version | 18/27 | 11/26 | 5/29 | 4/29 |
| ... in the 16 r70 copy cases | 16/16 | 9/15 | 2/16 | 2/16 |
| Clear copies (at most 2 lines away) | 16/27 | 4/26 | 2/29 | 1/29 |
| First reply over the cap | 7/30 | 11/30 | 4/30 | 3/30 |
| Usable after one retry | 27/30 | 26/30 | 29/30 | 29/30 |
| Unchanged instructions | 0 | 0 | 3 | 4 |
| Lines rewritten, removed (mean) | 7.7, 7.9 | 7.8, 7.7 | 4.6, 4.4 | 4.8, 4.7 |
| Past-market sentences kept word for word | | 25/51 | 43/53 | 38/50 |

Judges (Claude, GPT via Codex; 26 pairs; no digests): better old 13 / new 12 / tie 1, and old 14 / new 12; a
rationale fully matched its diff for new in 16 and 14 of 26, for old in 7 and 5. So the layout stops most copying and
makes rationales accurate; it does not make revisions judged better, and the writer keeps more sentences about past
markets. Whether it raises scores needs played generations.

Analysis page: https://claude.ai/artifact/Y6WMcSEx9cwhmf8RanBtoZ
