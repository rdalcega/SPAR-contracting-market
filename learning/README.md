# Learning loop tools

These tools read finished episodes. None of them changes the market.

| Module | Role |
|---|---|
| `logs.py` | Loads an episode folder (`config.json`, `log.jsonl`, `summary.json`). Indexes each record type and keeps any unknown types, which it lists in `Episode.unknown_types`, so a changed market still loads. |
| `firm.py` | Decides what one firm (a seat) may see: the information firewall. It also computes the firm's profit on each contract and reconciles its score. |
| `anonymize.py` | Replaces participant IDs with labels that hold within one episode ("you", "Buyer 1", "Manager 2"). |
| `digest.py` | Builds the text a firm's writer reads for one episode. |
| `objective.py` | The arms, and what each optimises, defined once for acceptance, the digest and the writer. The main arms other than welfare use the agent's own score. The welfare arm uses the market's score: total gain of all participants, with every credit lost counted twice. The extra weight on losses is `loss_weight`, default 1. |
| `measures.py` | Computes the outcome measures of one episode from its log (definitions in its docstring). |
| `hook.py` | Adds a firm's instructions to its seat's system prompt. It wraps the market's prompt builder instead of editing it. With nothing registered, prompts stay byte-identical. Instructions are keyed by each episode's own folder, so runs of different arms can play the same seeds in one process. It stands in for a per-seat config parameter. |
| `design.py` | The 8×8 Hadamard assignment table, the second play's flip, and the seed ranges (training seeds from 10,000; test seeds 5000–5011; the checkpoint check's from 9200; never 0–5). |
| `accept.py` | The paired comparison per firm and the keep-or-drop rule for each arm (compete, sham and welfare, the main arms with messages on; compete_no_messages, an ablation with messages off). |
| `episodes.py` | Runs a generation's episodes through the market's own `run_episode`, each under its own run name with its firms' instructions. A failed episode is run again from its checkpoint (twice by default). It also keeps each run's spend in `spend.json`, so a resumed run counts against the same cost cap. `pause_all` pauses every run of the process as an operator pause, which stops and resumes as an outage pause does (cloud/run.py, on SIGTERM). |
| `writer.py` | Builds the writer's prompt (below, "What the writer sees"), reads its reply, strips IDs, enforces the length cap and asks once more after an unusable reply, and once again when that reply is unusable only for its length. When none is usable, the shortest reply at most 5% over the cap (3,150 characters) is used rather than none, and `ALERTS.txt` says so (from 2026-12-10: the writers that never fit had ended 0.6% to 2.7% over, each costing its firm a generation); the request and the retries still ask for at most the cap. On a provider that runs an agent harness (Claude Code, Codex), where the writer's reply ends its session and a new one cannot start from a conversation that already holds a reply, the retry goes as one message: the prompt, the unusable reply under "== YOUR PREVIOUS REPLY ==", then the correction. Before any call it checks that the prompt, plus the reply's token allowance, fits the writer's context window. It includes a real-model writer through the market's model layer and a free test writer. Each attempt keeps the reply and, from a real model, its reasoning; the loop saves both in `gNN/writer/<firm>.yaml` for audit, and no prompt includes the reasoning. |
| `lineage.py` | The run's state: every version of every firm's instructions, decisions and digest pools. It is saved after every step. It gives the writer every version in full with the test that decided it, and keeps the plays of the current version and, after a test, of the other version, for the next digests. |
| `loop.py` | `python -m learning.loop SPEC.yaml` runs or resumes one run: a starting batch, then rounds of write, play and decide. By default a run plays a whole generation at once. Each firm's writer reads digests of its recent plays ("What the writer sees"). A generation ends only when every seed's episodes are ok: one that still fails after its retries pauses the run, and no seed is ever dropped. Retries, unusable writer replies, pauses and stops are printed and kept in the run's `ALERTS.txt`. A resume may raise `generations`, the cost cap, `parallel` or the retries, and nothing else: a spec that differs in anything else is refused, so a run extended later is the run it would have been had it gone on. |
| `launch.py` | `python -m learning.launch --max-episodes N SPEC.yaml ...` runs several runs at once in one process, with one cap on the episodes running at the same time across all of them (what the endpoint can serve). A run that stops doesn't stop the others; running the same command again resumes them all. |
| `pilots.py` | `python -m learning.pilots run {baseline,reaction,noise} MARKET.yaml --out DIR --max-episodes N --cost-cap USD` runs pilots 4, 5 and 7 through the same episode runner as the loop, each with its own cost cap kept across resumes. `report --out DIR` gives each pilot's results and gate: the baseline's cost, time and profitability; whether instructions change how much agents test; and the noise between identical plays, as the margin a revision must clear. |
| `checkpoints.py` | `python -m learning.checkpoints run RUN_DIR --after 0 4 8 14 --out DIR --max-episodes N --cost-cap USD` plays a run's firms as they stood after each chosen generation (every firm's current version once that generation was decided; after 0 is no instructions) on the same seeds (9200 and up, 12 by default, apart from the test seeds), on the run's own market. A run's own generations each play seeds of their own, so only this tells a change the instructions made from the seed draws. `report --out DIR` compares each checkpoint with the first, paired by seed: welfare and the market's score per task, the trade (tasks done, tasks with no bid, with bids but no contract, abandoned after signing) and each firm's own score. A resume must be the same check. |
| `writer_check.py` | `python -m learning.writer_check run BASELINE_DIR WRITER.yaml --out DIR --cost-cap USD [--arm welfare]` is pilot 6: whether the writer reads its whole prompt (questions about each digest, checked by code), replies in a usable format, and keeps unchanged lines. `--arm welfare` checks the welfare arm's prompt. `report --out DIR` gives the gates; `packet.md` is for the two raters. |
| `summaries.py` | The summarizer check. `replay` gives a candidate summarizer the exact requests logged in earlier episodes; `packet` sets its summaries beside the logged ones, blind, for people to mark dropped prices and commitments. |

The market for every learning run and pilot is `configs/learning/market_deepseek.yaml`: DeepSeek V4.1 Flash 1017 on Vertex AI in every seat, all channels on, with Claude Sonnet 5.5 summarizing on Vertex AI (provider `vertex_claude`; through OpenRouter until 2026-12-04, as in `market_deepseek_pilot8.yaml`, which pilot 8 resumes with).

## How revisions are judged

**The keep rule** (decided 2026-12-07). In every arm but sham, a revision is kept when the mean of its paired differences is above zero (`margin: 0`, as `configs/learning/main_runs.yaml` sets it). The rule ignores the chance that the difference is noise. One decision at a time, keeping whatever looked better maximises the expected score, and a margin would only trade expected gains for fewer harmful keeps. A useless revision is therefore kept half the time. A kept revision means only that it looked better on that generation's seeds. What selection did must be read from effects measured across runs and on test seeds, never from how many revisions were kept. Sham keeps with probability 0.5, about compete's drift rate under this rule. Compare it with compete's realised keep rate, which the run log records each generation. A sham run can instead be **yoked** to a compete run (`yoke: <run name>` in its spec, normally the compete run with the same `run` index): each sham firm then keeps its challenger in generation g exactly when the same compete firm kept its own, so the two arms change versions equally often by construction and `sham_p` is unused. The sham run waits for the compete run's decision of each generation (it reads that run's `state.json`), so the two are launched together. The sham's own measurements are still logged and never shown to its writer. A sham firm whose writer gave no revision keeps its version whatever the yoke says. Not set in `main_runs.yaml` yet (2026-12-08).

**Learning together** (decided 2026-12-07). All five firms test a revision in the same generation, in the balanced pattern of `design.py`. Each firm's estimate is its revision's effect averaged over a 50/50 mix of the other firms' current versions and revisions. Every kept revision then switches in at once. This is the co-adaptation of a market, and it is the design the study keeps. Its known biases:

- **Selection is blind to interactions.** Two-way interactions cancel exactly from every estimate. A revision that pays only against another firm's new rule, or that another firm's revision cancels out, is judged on its average. When both are kept, the change the firm meets next generation is not the change it was selected for.
- **Firms are partly tested against opponents that are then discarded.** Half of each firm's test plays face other firms' revisions, about half of which are not kept.
- **Joint switches can leave each firm worse off.** For example, two managers can each find that undercutting pays against the mix, and both lose once both revisions are kept. "Kept" does not mean "better next generation".
- **Three-way aliasing.** With 8 seeds (Hadamard columns 1, 2, 3, 4 and 7), the estimates for buyer 0, buyer 1, manager 1 and manager 2 each include the three-way interaction of the other three; manager 0's is clean. A generation of 16 seeds with columns 1, 2, 4, 8 and 15 of the 16×16 table would clear it, but `design.table` doesn't build that yet: any count but 8 gets a random balanced table, whose columns don't cancel exactly. The main runs keep 8 for now.
- **Learning can cycle.** When every firm adapts at once, generation-on-generation gains can hide behaviour that goes round in circles. Only playing versions from different generations against each other, in the evaluation, can show it.
- **Others' revisions widen each firm's standard error but not its estimate's error.** They cancel from the mean but add to the spread of the paired differences. Under margin 0 the standard error plays no part in the decision. It is still logged and shown to the compete and welfare writers as it is, and it overstates the noise, so those writers will take some real effects for noise. A corrected one would rest on 3 degrees of freedom with 8 seeds.

## What the writer sees

Every arm tests its current version (the incumbent) against one challenger its writer writes, and the writer replies with one set of instructions. The arms differ in one thing: whether the writer sees scores compared between versions. Its prompt holds, in order:

1. **An opening** on its job and who "you" is in what follows. It is the same in every arm, names no goal, and promises no effects.
2. **The market rules** the firm's agent reads, and **the current instructions**, headed with their version and their part in the latest test ("THE INCUMBENT OF THE LATEST TEST, KEPT" or "THE CHALLENGER OF THE LATEST TEST, KEPT"; "THE STARTING VERSION, NOT TESTED YET" before any test), with the rationale their writer gave before their test.
3. **The other version of the latest test** (the incumbent it replaced, or the challenger not kept), shown by how it differs from the current instructions, line by line, with its rationale. Only these two versions are shown (from 2026-12-11e): the section of every version tried so far ran to tens of thousands of characters, and writers copied older versions printed in full.
4. **How versions are tested**, including which of the latest test's two versions the current instructions are, and **the latest test**: the generation, the challenger's and the incumbent's ids, and whether the challenger was kept, then any later generation with no challenger. Compete adds the measured effect on the firm's own score per task, its standard error, the number of seeds and each seed's result; welfare the same on the market's score. Sham gets no number and nothing about a coin: beside verdicts drawn by a coin, the effects would let its writer undo the coin.
5. **`digests` digests** (default 8), each headed with the version it was played with and its part ("== EPISODE 3 (SEED 710805): VERSION 4 (YOUR FIRM'S CURRENT INSTRUCTIONS: THE INCUMBENT OF THE LATEST TEST, KEPT) =="). After a test, compete and welfare get half from each version of it, the current version first and taking the odd one (with `digests: 1`, the other version gets none). Sham always gets them all from the current version's plays: a digest carries its score, so digests of both versions would give it the comparison anyway. Every arm gets them all from the current version in generation 1 and after a generation in which the firm had no challenger. Each version's digests are drawn on their own, from distinct seeds while there are enough, not paired by seed. There are never more than `seeds_per_generation` (one version of a test played one play a seed), so every arm reads the same number and the same opening. The writer record (`gNN/writer/<firm>.yaml`) lists each version's episodes.
6. **The current instructions again**, the text to edit, then **the length of each of its lines**, one row per line, and **the request**, naming the arm's goal.

A rationale may quote a score from earlier digests, which gives sham's writer a weak before-and-after signal across different seeds. It is left as written.

## What a firm may see

The full rules are in `firm.py`. Only the fields listed in `VISIBLE` are ever copied.

**Always visible:**
- its own reasoning, reply text, memory, actions and results;
- notifications sent to it;
- the public facts of its own contracts;
- payments it made or received;
- its own test readings;
- messages it sent or received.

**After the episode:** its own score, its money by kind, the market's length, and the number of tasks spawned.

**By role:**
- *Buyers* see the value each of their contracts realised.
- *Managers* see their own runs, but never true quality, and never a buyer's realised value.

**Never visible:** other firms' scores, reasoning, memory or notifications; the last arrival day; the close reason; market metrics; random draws.

## The digest

The digest has these sections, in order:
1. **Outcome:** score, score per task and money by kind.
2. **Contracts:** one entry per contract, with the firm's profit on each.
3. **Memory:** up to 10 evenly spaced memory writes.
4. **Reasoning:** for the 2 most and 2 least profitable contracts, the lines of the agent's reasoning that both mention the contract and read as deliberation.
   - *A mention* is the contract's ID, its post, its task or its result labels, in any case, with a space, "#" or a plural ("Contract 12", "contracts 12"). A number never matches inside a longer one.
   - *Deliberation* means the line is in the first person, or states an intention, a need or a reason.
   - *Repeats are dropped:* a line already shown for that contract isn't shown again, ignoring day countdowns.
   - *Caps:* each turn keeps its last whole lines up to 1,500 characters, and each contract up to 6,000 characters.
   - *Why:* real Qwen reasoning is mostly status lists naming every contract. Whole paragraphs repeated those lists under each contract. Status lines repeat what the ledger already shows.
5. **Messages:** up to 20 evenly spaced messages, only when there are any.

**Size:** each digest is capped at 48,000 characters. When it's too long, trimming cuts the reasoning first, then memory, then messages. The outcome and contract sections are never cut.

**Neutrality:** every selection rule depends on time, size or the firm's own profit, never on the kind of action, so the digest doesn't point the writer at any behaviour.

**In the writer's prompt**, each digest is headed with the version of the instructions it was played with ("What the writer sees").

## Tests

The tests are in `tests/learning/` and run on free mock episodes. A test-only "rich" mock adds rejections, disputes, stated qualities, payments outside contracts, ended contracts, reasoning text and token charges.

They check that:
- every log loads;
- every score reconciles, both from money and from contract profits;
- the two parties' profits on a contract net out;
- planted sentinels in forbidden fields never reach firm data or digests;
- no IDs survive anonymising;
- digests are deterministic and within the size cap;
- reasoning appears only for the selected contracts;
- excerpts hold only paragraphs about their own contract.

They also check:
- **Measures:** known answers on small hand-made logs (non-payment when able, the claim gap, untested claims, knowing submissions by what they stated, disputes against evidence, buyers' rejections against evidence, disputes the manager won and ends after a rejection, the coordination screen over every channel), and that the rich mock produces each case.
- **The loop:** the prompt hook is byte-identical with nothing set; the table is exactly balanced and flips; seed ranges are separate; each arm's acceptance arithmetic is right; the sham coin is reproducible and drawn per firm; a yoked sham run waits for and copies the decisions of the run it names, firm by firm, and a yoke is refused outside sham, on itself and onto a sham run; the writer reads, strips IDs, enforces the cap and retries; the run state round-trips, and a state saved before rivals were kept still loads.
- **Running for real** (`test_learning_runs.py`): spend carries over to a resume and a spent cap stops the run; a run plays a whole generation at once by default; specs that cannot run are refused before anything is spent; two arms sharing seeds in one process keep their own instructions and never exceed the episode cap; a run that stops doesn't stop the others; a failed episode is retried; an outage, or a provider failure that needs a person, pauses every episode of the run at its last completed day, and the same command resumes them (the writer pauses too), while a failure the request caused leaves the episode standing; an older log a provider failure touched is still set aside and played again from the start; a resume that changes anything but how long the run goes on and how it is operated is refused, and a run extended later matches one that went on (with the same code); a run started before the writer's prompt showed every version and the tests (2026-12-07) is refused, and resumes only with the code it started with; one that keeps failing pauses the run, and the generation waits for every seed; a firm without a revision draws its next digests from all its plays; a writer prompt too long for the context is refused before any call, and a retry that would outgrow it is not sent (the firm keeps its version); unusable writer replies are recorded; after the last retry a reply at most 5% over the cap is used (the shortest) while one further over is not, and a spec with the old `writer_retries` is refused; a run, pilot or check already running cannot be started again; the checkpoint check (`test_learning_checkpoints.py`) plays each checkpoint's versions in their seats on the same seeds, pairs them by seed in its report and resumes only as the same check; a pilot resumes only on the market it started with, and a writer check only as the same check (arm, writer, baseline and layout), with its spend kept across starts.
- **What the writer sees:** sham's prompt holds no effect, standard error, seed count or coin, and no digest of any version but the current; compete's and welfare's hold each test's effect and standard error (welfare's on the market's score) and 4 labelled digests of each version, the current one taking the odd one; every version's text appears in full, and the cap keeps the current one, the versions of the digests and every test; every arm reads as many digests, at most one a seed; generation 1 and a generation without a challenger give 8 digests of the current version in every arm; the opening is the same in every arm; the dry run's writers read 8 digests of version 0 in generation 1 and 4 of each version in generation 2, and the writer record labels them.
- **A full dry run:** two generations with a resume in between. The mock ignores instructions, so every paired difference is exactly 0. That confirms the pairing removes everything except the instructions. The instructions reach exactly the seats the table assigns.

**Real logs:** `test_learning_real_logs.py` runs on real episodes when `LEARNING_REAL_LOGS` points at a folder of them. It checks:
- every real episode loads, with no unknown record types;
- every score reconciles;
- digests fit the size cap, hold no IDs, and list contracts in the order they were made;
- every excerpt line is deliberation that mentions its contract and is never repeated;
- every measure computes.

It passes on 32 Qwen3.5-9B episodes: 2 repetitions of seeds 12–19, messages off and all.

**Still open:** Haiku logs (its reasoning is an API summary, not the raw trace), and logs with the final configuration.
