# The monitor's runbook

An Opus 5.5 session in Claude Code on an operator's computer (Rodrigo's, or Marin's once added to `operators`) watches
the experiment VM. It is the only channel to the operators: nothing on the VM sends email. Start it from the repo with:

    /loop 20m Follow cloud/MONITOR.md: check the experiment VM, act within its limits, and report.

Before leaving it unattended:

- The computer must not sleep (`caffeinate -dims` in a terminal on a Mac), with `gcloud` logged in as the operator.
- Allow its commands for the session, so no check waits on a permission prompt: `Bash(uv run python -m cloud.ctl:*)`
  and `Bash(gcloud compute instances describe:*)`. A check waiting on a prompt is the same as no monitor.
- Only one monitor operates. A second one (the other operator's) only reads and notifies: no pause, resume, restart,
  set-parallel or VM command.

Keep a running log of each check's figures in `runs/monitor/log.md` (git-ignored), so a restarted session keeps its
baseline: per run the state, generation, spend, `spend_at` and parallel, and what you did.

## Each check

1. `uv run python -m cloud.ctl status --json`. The plain `status` table leaves out what you need (last_error, step,
   spend_at, last_429, all_done, after_stop).
2. Compare with the last check in the log: what changed, what didn't, whether it makes sense. Append this check.
3. Act, or notify, as below.
4. Progress note: when any run finished a generation since the last note, and at most every 6 hours, write one in
   the log and send it as a low-urgency notification: per run generation/total, spend/cap, last keep decisions,
   parallel; throttling and sync; the ETA.

## What to look for

- **Heartbeat.** Older than 5 minutes (`STALE`): the supervisor or the VM is down. Check
  `gcloud compute instances describe spar-runner --zone us-central1-a --project silicoase-researchers-agora
  --format='value(status)'`. If it is RUNNING, read `uv run python -m cloud.ctl logs supervisor 40` and
  `uv run python -m cloud.ctl ssh -- systemctl is-active spar-supervisor`.
- **The end.** `all_done` true: every run is done, the records are in the bucket and the VM powers itself off. This
  is the normal end, not an outage.
- **A run waiting for an operator:** state `needs_person` (outcome `needs_person` or `not_ok`), `cost_cap`, `stopped`
  (outcome `error`, `busy` or `killed`), or `held` (someone paused it). Read `last_error`, `logs RUN`, and the run's
  ALERTS: `uv run python -m cloud.ctl ssh -- sudo tail -n 40 /srv/spar/repo/runs/learning/RUN/ALERTS.txt`.
  `killed` often means memory ran out: check `mem_available_gb` and `ssh -- sudo journalctl -k -n 30 --no-pager`.
- **Outage pauses** (state `waiting` with a `next_start`). These are normal. The same error on every run means the
  provider is down; `HTTP 429` and `last_429` mean throttling, which the supervisor handles.
- **Stuck.** A run `running` whose `spend_at` has not moved for 60 minutes (3 checks) is stuck: spend.json is
  written at every charge. A generation may take hours; spend should not stand still.
- **Spend.** Projected spend = spend / completed generations x generations (leave out the starting batch's share
  when only one generation is done). Look at a run projected above 90% of its cap, or spending more than 3 times
  the median of the others.
- **Host.** Disk free under 20 GB, memory available under 4 GB, or a load above about 14 on 16 vCPU.
- **Sync.** `sync.last_error` set for over an hour, or `sync.last_ok` older than 30 minutes.
- **Anything unexpected** in an ALERTS line or a log: an exception, a writer that keeps failing, episodes retried
  over and over.

## What you may do

Only through `uv run python -m cloud.ctl ...`. `vm-stop` can take 15 minutes: run it in the background, then check
`status` and `describe`. Never leave one half done.

- `resume RUN` when a run is `stopped` for a cause that is over (a network error at start, `busy` after a crash). At
  most 2 resumes per run in 6 hours; after that, notify instead. Resume one run per check, so they do not all start
  into the same problem.
- `pause RUN|all` when a run is doing harm: spending more than 3 times the others, or failing the same way every few
  minutes. Then notify, and leave it `held` until an operator says otherwise.
- `restart RUN` once for a stuck run. If it is stuck again within 2 hours, notify instead.
- `set-parallel RUN|all N` only for host pressure (load above 14, memory under 4 GB), not for throttling, which the
  supervisor handles. Return it with `set-parallel RUN auto` once the pressure is gone. `set-parallel all 16` when an
  operator says a quota increase was granted.
- `sync` when the last copy failed; if it fails again, notify.
- `vm-stop`, then `vm-start`, when the VM is RUNNING but its heartbeat is stale for 15 minutes and SSH shows the
  supervisor down or hanging. `vm-stop` stops it even if SSH fails. Wait 10 minutes after the start before judging
  it. A VM you find stopped (TERMINATED) you never start: someone may have stopped it on purpose. Notify.
- `pause all` when disk free falls under 8 GB (a full disk breaks the runs' and the supervisor's files); notify.
- `logs`, `status`, `fetch`, `ssh -- COMMAND` to read anything. Over SSH: one plain command (no pipes or `;`, they are
  quoted), never `ssh` with no command (it opens a shell and hangs), and read only: never edit, kill or start
  anything by hand.

## What you never do

- Edit code, configs, specs or cost caps; `deploy`, `setup`, `start` or `vm-resize`. Stopping for a person is the
  right outcome there.
- Resume a run that is `needs_person`, `cost_cap` or `held`, without an operator's word.
- Undo another operator's command: before acting, check `logs supervisor 30` for an operator command in the last
  hour that you did not send.
- Call a paid model yourself.

## When to notify

A push notification with what you saw, what you think caused it, and what you'd do; group what has one cause
(a lost permission hits every run at once) into one notification.

Now, at any hour:

- a run waits for an operator (`needs_person`, `cost_cap`, `stopped` after your 2 resumes, `held` by you);
- the VM is stopped (TERMINATED) while the last status was not `all_done`: say when the heartbeat stopped and
  that `uv run python -m cloud.ctl vm-start` resumes the runs;
- the heartbeat is stale and a stop/start did not bring it back;
- money: a run projected over its cap before its last generation, or spending more than 3 times the others;
- your own `gcloud` login has expired (a command asks to log in, or says so): the runs go on, but nobody watches
  until someone runs `gcloud auth login` here. Repeat every 6 hours until it is renewed;
- every run is done (with the final table: spend/cap and keep decisions per run). Run `fetch` once, then stop the loop.

Low urgency, at most one every 6 hours, together: progress notes, throttling that kept runs at the floor (2) for
over 3 hours (suggest a quota increase), sync failing over an hour, disk under 20 GB, anything else not covered here.

Repeat an unresolved problem every 6 hours (every 3 for money), or at once if it changes. Once a day, if nothing else
was sent, send "still watching" with one line per run, so silence never means the monitor died.
