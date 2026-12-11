# Contracts probe (2026-12-11): does Haiku read the firm's contracts better with the table of them (T1)?

`run.py contracts`, run on the 10 round-3 cases of r70 with layout 2026-12-11c. Each prompt was built twice: with
the table of the firm's contracts, and without it. Haiku 5.5 ran through claude-code at medium effort, with 3
samples per case and layout: 60 calls, notional $0.96.

Haiku answered six questions per call, with the right answers read from the table:
- `count_current`: the contracts under the current instructions;
- `profit_other`: the summed profit under the other version;
- `lookup`: one contract's profit;
- `version_of`: the version a given contract was made under;
- `best_episode`: the episode of the most profitable contract;
- `late`: the number of results received late.

| question | without table | with table |
|---|---|---|
| count_current | 30/30 | 30/30 |
| profit_other | 30/30 | 30/30 |
| lookup | 30/30 | 30/30 |
| version_of | 30/30 | 30/30 |
| best_episode | 28/30 | 27/30 |
| late | 27/30 | 28/30 |
| total | 175/180 | 175/180 |

4 of the misses are a tie in buyer_0 g12: one without the table, three with it. Haiku named both tied episodes, and
the scorer wants one number.

Counting those as right, the real errors are 4 without the table and 2 with it, all off by one:
- without: `late` ×3 and `best_episode` ×1;
- with: `late` ×2, both in manager_2 g8, where the table and the digests agree on 5.

Haiku used no tools. It added up the per-episode figures the prompt already gives (the episode table and each
OUTCOME line). So these questions measure reading, which is already near perfect without the table. They do not
measure whether the table changes revisions.

Files:
- `<firm>_g<gen>_<layout>_<sample>.json`: each reply, with its questions and answers;
- `scores.json`: the tally.

Outcome: on this result the user chose to drop T1 from the writer prompt (layout 2026-12-11d). Instead, each
episode heading now names its version's part ("VERSION 10 (INCUMBENT, REPLACED BY THE CURRENT ONE)"). The table's code
stays in `run.py` (`contract_rows`, `with_contracts`, `build(..., contracts=True)`) so the probe can be rerun.
