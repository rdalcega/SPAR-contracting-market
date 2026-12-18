# Contracting market

A simulated market in which language-model agents trade work. **Buyers** own tasks and post them on a forum.
**Managers** bid on them, have results produced, test them and deliver them. Buyers pay on plain contracts, or
through an escrow with disputes settled by an arbiter. Every model reply an agent receives is charged to its
balance, and each agent is scored on its own outcome.

This repository has three parts:

- **`market/`** builds the market from the specification in `spec/` alone, without reading the reference
  implementation.
- **`learning/`** is a learning loop. A writer model revises each firm's instructions between generations of
  episodes, and paired tests decide which revisions to keep.
- **`cloud/`** runs the learning runs on a Google Cloud VM, with models served by Vertex AI.

## Layout

| Path | What it holds |
|---|---|
| `spec/` | The requirement: a snapshot of the reference market (SPAR-pilot-run, tag `handover/market_v19`). Start with `spec/README.md`. Do not edit it. |
| `SPEC_QUESTIONS.md` | Where the spec seemed wrong, incomplete or ambiguous: the reading this build takes, for the user to decide. |
| `market/` | The market: config, keyed randomness, episodes, rounds, turns, actions, views, prompts, the program sandbox and the model providers. |
| `learning/` | The learning loop, its pilots and checks, and the tools that read finished episodes ([`learning/README.md`](learning/README.md)). |
| `cloud/` | The VM, its supervisor and the operator's command line ([`cloud/README.md`](cloud/README.md), [`cloud/MONITOR.md`](cloud/MONITOR.md)). |
| `configs/` | Market configs (one file per model setup) and, in `configs/learning/`, learning-run specs. |
| `experiments/` | One-off studies with their scripts and results, such as the writer's prompt layout and the choice of writer model. |
| `tests/` | `tests/` for the market, `tests/blind/` for checks written from the spec alone, and `tests/learning/` and `tests/cloud/` for the other two parts. |
| `runs/` | Episode outputs. Git ignores this folder, apart from a few records committed on purpose. |

## Setup

You need [uv](https://docs.astral.sh/uv/) and CPython 3.15 (`.python-version`). The only runtime dependency is
PyYAML.

```sh
uv sync
```

Participants' programs run in a sandbox: `sandbox-exec` on macOS, and Landlock (ABI 3 or later) plus seccomp on
x86_64 Linux. If the host cannot isolate programs, the market refuses to run.

## Running the market

```sh
uv run python -m market CONFIG [--seeds 0,1,2] [--cost-cap USD] [--out DIR] [--parallel N] [--force]
```

A run plays one episode per seed, in parallel, under one shared dollar cap. Running the same command again resumes
any episode that did not finish, from its last completed day. `--force` starts the selected episodes afresh
(`spec/running.md`).

For a free run, put the offline mock model in every seat:

```yaml
# mock.yaml
name: mock_smoke
seeds: [0, 1]
models:
  buyers: {provider: mock}
  managers: {provider: mock}
```

```sh
uv run python -m market mock.yaml --out runs
```

Each episode writes three files to `<out>/<name>/seed_<s>/`:

- `config.json`: the resolved config.
- `log.jsonl`: the complete log, from which every text, view and score can be rebuilt.
- `summary.json`: the status, scores and core metrics.

Every parameter, with its default, is in `spec/config.md`. The one switch is `message_channels`, which decides who
may message whom: `off`, `managers`, `buyers`, `within_roles` or `all`.

### Model providers

| Provider | For | Credentials |
|---|---|---|
| `openrouter` | The default | `OPENROUTER_API_KEY` |
| `mock` | Free offline runs and tests | None |
| `ollama`, `openai_compatible` | Models served elsewhere or by yourself | Per `spec/models.md` |
| `vertex`, `vertex_claude` | Vertex AI (open models, and Claude in Anthropic's format) | Your `gcloud` login, or the VM's service account |
| `claude_code` | Claude Code on a subscription | `CLAUDE_CODE_OAUTH_TOKEN` |
| `codex` | Codex on a ChatGPT subscription | Your Codex login (`~/.codex`) |

The last three rows go beyond the spec. Keys come from the environment or from a git-ignored `.env`, never from
committed files.

**Cost.** Use the mock for every test and smoke run. Set `cost_cap_usd` (or pass `--cost-cap`) on every paid run,
and ask before starting one.

## Running the learning loop

```sh
uv run python -m learning.loop SPEC.yaml                                   # one run, or resume it
uv run python -m learning.launch --max-episodes N SPEC.yaml [SPEC.yaml ...] # several runs, one episode cap
```

The specs are in `configs/learning/`. To try the whole loop for free, launch the smoke runs: two arms, six
generations each, with the mock in every seat and as the writer.

```sh
uv run python -m learning.launch --max-episodes 4 configs/learning/smoke_mock.yaml
```

`learning/README.md` covers the rest:

- the arms (compete, sham and welfare) and the keep rule;
- what the writer sees, and what each firm may see;
- the pilots, the checkpoint check and the writer check.

To run on Google Cloud, follow `cloud/README.md`. Operators work from their own computer with
`uv run python -m cloud.ctl ...`.

## Tests

```sh
uv run pytest -q
```

The tests run on the mock and spend nothing. The whole suite takes about half an hour on a laptop; pass a folder or a
file to run part of it. Some tests are skipped unless their conditions are met:

- the real-log checks run when `LEARNING_REAL_LOGS` points at a folder of real episodes;
- the writer-comprehension battery needs `WRITER_COMPREHENSION_RUN`, pointing at the Haiku compete run r70, and the
  writer prompt layout of 2026-12-11e, so it does not run on the current layout;
- each sandbox's tests run only on its own platform, and tests that run programs need a host that can isolate them.

## Acceptance

The market is complete when the six acceptance checks of `spec/README.md` pass:

1. system prompts;
2. function definitions;
3. views;
4. turns;
5. free episodes on the mock in all five `message_channels` modes;
6. the test vectors in `spec/vectors/`.

The tests in `tests/` check each of them (`test_prompts.py`, `test_tools.py`, `test_views_examples.py`,
`test_turn_examples.py`, `test_free_episodes.py`, and `test_act_reading.py` with `test_round_order.py`). They sit
beside this build's own tests.
