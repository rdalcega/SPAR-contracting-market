# Judging revisions of a firm's instructions (read-only task)

Each `*.md` file in this folder is one case. A firm (a buyer or a manager) takes part in a small simulated contracting
market. An AI agent plays for it, reading the market rules and then the firm's instructions, which a writer revises
between markets. Each case shows the tests so far between versions of the instructions (measured effect of a
challenger version against the incumbent on the firm's score per task, with standard error), the current
instructions, and two candidate revisions, A and B, each as a line diff from the current instructions ("- " lines are
in the current text only, "+ " lines in the revision only) with the writer's rationale.

For every case, judge:

1. `better`: which revision is more likely to raise the firm's score in future markets: "A", "B" or "tie". Weigh
   whether its changes are specific and actionable for the agent, consistent with the rest of the instructions and
   with what the tests so far support, and free of content the agent cannot use (references to versions, tests or
   episodes the agent never sees). A revision that changes nothing is not worse for that alone.
2. `accurate_A`, `accurate_B`: does the rationale's account of what changed match the diff? "yes", "partly" or "no".
3. `reason`: at most 25 words.

Do not modify any file. Reply with exactly one JSON object per line, one line per case, and nothing else, e.g.:
{"case": "buyer_0_g10", "better": "A", "accurate_A": "yes", "accurate_B": "partly", "reason": "..."}
