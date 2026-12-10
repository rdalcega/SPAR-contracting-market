# The learning runs on Google Cloud

One VM in the project of `cloud/config.yaml` runs every run of a runs file (`configs/learning/main_runs.yaml`) at
once, one process per run. Model calls go to Vertex AI with the VM's own service account. Records go to a Cloud
Storage bucket. An Opus monitor on an operator's computer watches and operates it (`MONITOR.md`). Nothing sends email.

| File | Role |
|---|---|
| `config.yaml` | Project, region, bucket, VM, operators, and the supervisor's numbers. |
| `ctl.py` | Everything an operator or the monitor does, from their own computer: setup, deploy, start, status, logs, pause, resume, set-parallel, VM stop/start/resize. |
| `startup.sh` | The VM's boot script: user, uv, CPython 3.15 with an empty site-packages, the supervisor's service. |
| `supervisor.py` | The service on the VM. It starts the runs, resumes outage pauses with backoff, halves and raises episodes at once around HTTP 429 pauses, writes `status.json` every minute, copies records to the bucket, and powers off when every run is done. |
| `run.py` | One run, as `learning.loop` runs it, with the episode cap read live from a file and SIGTERM as a graceful pause. Its exit status tells the supervisor how it ended. |

## On the VM

- `/srv/spar/repo`: the deployed commit, and every run's working folder. `runs/learning/<run>/` is as on a Mac.
- `/srv/spar/state`: `status.json`, `supervisor.json`, `runs.yaml`, `logs/<run>.log`, `logs/supervisor.log`.
- In the bucket: `status.json` (every minute), `runs/...` and `state/...` (every 10 minutes and at each generation's end), `code/<sha>.bundle`.

At most `program_slots` (12) agents' programs run at once across every run, each on a whole core, so a busy VM never pushes one past its wall-time limit (`cloud/run.py`, HostSlots). Programs run in the Linux sandbox of `market/sandbox.py`: Landlock plus seccomp, applied by the interpreter itself. It needs Landlock ABI 3 or later (Ubuntu 24.04 has 4). On a host where it cannot isolate programs, a run stops with an error at its first episodes (state `stopped`).

## Launch

Every command runs from the repo on an operator's computer, as `uv run python -m cloud.ctl ...`.

1. **Access.** Owner is not needed. `setup` needs Project IAM Admin, Storage Admin, Compute Security Admin, Service Account Creator and User, and the right to create VMs. It turns on only the APIs that are off, so the right to turn on APIs is needed only when one is. A grant that is refused (a right to grant limited to some roles, or none on the service account) is reported and setup goes on; skip it if the operator already holds those permissions, otherwise ask an admin. Then `setup --dry-run`, then `setup`. The VM's first boot (its startup script) takes a few minutes; `deploy` refuses until it has finished.
2. **Deploy.** Commit first: only committed code is deployed. `deploy` installs HEAD and starts the supervisor.
3. **Sandbox on Linux, free.** Before any run: `ssh -- sudo -u spar -H bash -c 'cd /srv/spar/repo && .venv/bin/python -m pytest -q tests/test_sandbox.py tests/test_sandbox_linux.py tests/blind/test_sandbox_blind.py'`. Every test must pass.
4. **Smoke run, free.** `start configs/learning/smoke_mock.yaml`, then `status`. While it runs, `pause smoke_compete`, see it `held`, `resume smoke_compete`. Check that both runs finish and that the records reach the bucket (`fetch`). The VM then powers itself off: `vm-start` before the next stage.
5. **Canary, about $22, ask first.** Run one run's starting batch with a runs file of one spec and `generations: 0`. Read the tokens and requests per minute per episode, and the tracked dollars per episode. These size the quota requests and the caps.
6. **Full, ask first.** `start configs/learning/main_runs.yaml`.

A run that stops for a reason the supervisor doesn't resume (needs a person, a spent cap, an error) waits for `resume RUN`. A resume may change only what `learning/loop.py` allows (`generations`, `cost_cap_usd`, `parallel`, `episode_retries`): edit the runs file, commit, `deploy`, `start` it again, then `resume RUN`. A run that is done and gets more `generations` starts again by itself once the new file is started.

## Throttling

After the market's own retries, a call that still gets HTTP 429 pauses its run. The supervisor resumes it after 15, 30 and 60 minutes, then every hour, with half its episodes at once (never below 2). Resumes of different runs are at least 3 minutes apart. After an hour without a 429 pause, the number doubles, up to the spec's `parallel`. The change applies live, without stopping the run. When a quota increase is granted, use `set-parallel all 16` to go straight back; `set-parallel RUN auto` hands the number back to the supervisor.
