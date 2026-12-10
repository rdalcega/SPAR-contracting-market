"""The experiment VM's supervisor: runs every learning run of a runs file, one process each (cloud/run.py), resumes
them after outages, follows Vertex's throttling, keeps status.json and copies the records to the bucket.

    python -m cloud.supervisor run CONFIG.yaml                     the systemd service (cloud/startup.sh)
    python -m cloud.supervisor start CONFIG.yaml RUNS.yaml         what to run: checks every spec, then hands it over
    python -m cloud.supervisor ctl CONFIG.yaml CMD [RUN|all] [N]   pause, resume, restart, set-parallel, sync

Paths are under the config's supervisor.home: repo/ holds the code and is every run's working folder (so a spec's
`out`, runs/learning, lands in repo/runs/learning); state/ holds the supervisor's own files (runs.yaml, supervisor.json,
status.json, specs/, parallel/, outcome/, control/, logs/).

What it does with each run (config `supervisor` block for the numbers):
- it starts every run of runs.yaml that is not done, one `cloud.run` process each, its log in state/logs/<run>.log;
- an outage pause (exit "outage") is resumed after resume_after_min (15, 30, 60), then every resume_every_min, each
  resume at least stagger_min from another run's. A pause on HTTP 429 also halves the run's episodes at once (not below
  parallel_floor); after ramp_after_min without a 429 pause they double again, at most that often, up to the spec's
  `parallel` (default 2 x seeds), live through the run's parallel file. An operator's set-parallel pins the number;
  `set-parallel RUN auto` unpins it. A failure that needs a person, episodes that keep failing, a spent cost cap or any
  other stop leave the run waiting for an operator (`ctl resume`);
- every change is noted in the run's ALERTS.txt and in state/logs/supervisor.log;
- status.json (state/ and the bucket's root) every status_every_s: a heartbeat, the host, and per run its state,
  generation, spend, latest keep decisions, episodes allowed at once, last stop, next resume and an ETA;
- the runs' output folders and state/ are copied to the bucket every sync_every_min and whenever a run finishes a
  generation;
- once every run is done: a last copy, then the VM powers off (vm.stop_when_done);
- on SIGTERM (the VM stopping) it pauses every run, waits up to stop_grace_s, and the runs resume when it starts again.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import uuid

import yaml

from .run import EXIT

OUTCOMES = {code: name for name, code in EXIT.items()}
WAITS_FOR_OPERATOR = {"needs_person": "needs_person", "not_ok": "needs_person", "cost_cap": "cost_cap",
                      "error": "stopped", "busy": "stopped", "killed": "stopped"}
RESUMABLE = ("held", "needs_person", "cost_cap", "stopped", "waiting", "done")  # done: a no-op unless extended


def load_config(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _write_json(path, data):
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1, sort_keys=True)
        f.flush()
        os.fsync(f.fileno())  # a hold or a command must survive the VM losing power, not only a crash
    os.replace(tmp, path)


def _hash(spec):
    return hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()


def _read_json(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def _iso(t):
    return None if t is None else time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t))


class Paths:
    def __init__(self, home):
        self.repo, self.state = os.path.join(home, "repo"), os.path.join(home, "state")
        self.runs_file = os.path.join(self.state, "runs.yaml")
        self.saved = os.path.join(self.state, "supervisor.json")
        self.status = os.path.join(self.state, "status.json")
        for name in ("specs", "parallel", "outcome", "control", "logs"):
            setattr(self, name, os.path.join(self.state, name))

    def make(self):
        for d in (self.state, self.specs, self.parallel, self.outcome, self.control, self.logs):
            os.makedirs(d, exist_ok=True)


def _spawn(command, cwd, log):
    with open(log, "a", encoding="utf-8") as f:
        return subprocess.Popen(command, cwd=cwd, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                start_new_session=True)


def _gcloud(args):
    """Run gcloud; (exit status, its ERROR lines, or else the last line of its error output)."""
    try:
        done = subprocess.run(["gcloud", *args], capture_output=True, text=True, stdin=subprocess.DEVNULL,
                              timeout=3600)
    except (OSError, subprocess.SubprocessError) as e:
        return 1, f"{type(e).__name__}: {e}"
    lines = done.stderr.strip().splitlines()
    errors = [line for line in lines if line.startswith("ERROR")]
    return done.returncode, "\n".join(errors) if errors else (lines or [""])[-1][:300]


def _still_growing(error):
    """Whether every error of a copy is a file that grew while it was uploaded: an episode still writing its log, copied
    by a later copy. gcloud storage rsync --continue-on-error copies the other files, exits 1 and prints one line per
    such file, "ERROR: Source file size changed post-initiation." (seen with gcloud 594, 2026-12-10); a failure with no
    ERROR line is not this. The copies before the VM stops are strict (sync(final=True))."""
    lines = [line for line in error.splitlines() if line.strip()]
    return bool(lines) and all("size changed" in line for line in lines)


def _kill(proc):
    """SIGKILL a run's whole process group (it starts its own session): its programs and any agent CLIs too."""
    try:
        os.killpg(proc.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def _poweroff():
    subprocess.run(["sudo", "-n", "/usr/bin/systemctl", "poweroff"], check=False)


class Supervisor:
    def __init__(self, cfg, *, clock=time.time, spawn=_spawn, gcloud=_gcloud, poweroff=_poweroff, kill=_kill,
                 background=True):
        self.cfg, self.s, self.bucket = cfg, cfg["supervisor"], cfg["bucket"]
        self.p = Paths(self.s["home"])
        self.p.make()
        self.clock, self.spawn, self.gcloud, self.poweroff = clock, spawn, gcloud, poweroff
        self.kill, self.background = kill, background
        self.procs, self.specs, self.runs_stamp, self.cache = {}, {}, None, {}
        self.jobs = {}  # "sync" / "status" -> thread copying to the bucket
        self.sync_info = {"last_ok": None, "last_error": None}
        saved = _read_json(self.p.saved, {})
        self.runs, self.done_powered_off = saved.get("runs", {}), saved.get("done_powered_off", False)
        self.runs_hash = saved.get("runs_hash")  # the runs file the power-off was for
        for path in self._control_files():  # a pause for a VM stop that came too late was for the last boot
            command = _read_json(path, {}) or {}
            if command.get("value") == "reboot":
                os.remove(path)
                self.note(None, f"dropped {command}: it was for the VM stop before this boot")
        for name, r in self.runs.items():  # their processes went with the last supervisor
            if r["state"] in ("running", "stopping"):
                self.orphaned(name)
            if r["state"] == "held" and r.pop("resume_on_boot", False):  # held by a VM stop, concluded or not
                r.update(state="waiting", next_start=self._stagger(self.clock()), since=self.clock())
                self.note(name, f"held for the VM stop: resumes at {_iso(r['next_start'])}")
        self.next_sync = self.next_status = 0

    # -- the runs file and each run's record

    def read_runs(self):
        try:
            stamp = os.stat(self.p.runs_file).st_mtime_ns
        except FileNotFoundError:
            return
        if stamp == self.runs_stamp:
            return
        self.runs_stamp, now = stamp, self.clock()
        with open(self.p.runs_file, "rb") as f:
            raw = f.read()
        data = yaml.safe_load(raw)
        new = {s["name"]: s for s in (data if isinstance(data, list) else [data])}
        for name in new:
            if name in self.runs:
                self.runs[name].pop("removed", None)  # back in the file
        for name in self.procs:  # a run still going stays visible, controllable and synced until it ends
            if name not in new:
                new[name] = self.specs[name]
                self.runs[name]["removed"] = True
                self.note(name, "not in the new runs file: it is not started again once it ends")
        self.specs = new  # a run left out keeps its record (held stays held if it is listed again)
        if hashlib.sha256(raw).hexdigest() != self.runs_hash:  # a new runs file: power off again once it is done
            self.runs_hash, self.done_powered_off = hashlib.sha256(raw).hexdigest(), False
        for name, spec in self.specs.items():
            most = spec.get("parallel") or 2 * spec.get("seeds_per_generation", 8)
            r = self.runs.setdefault(name, {"state": "waiting", "next_start": now, "since": now, "attempts": 0,
                                            "parallel": most, "pinned": False, "gens": []})
            r["max_parallel"] = most
            r["parallel"] = min(r["parallel"], most)
            if r["state"] == "done" and r.get("spec_hash") not in (None, _hash(spec)):  # extended
                r.update(state="waiting", next_start=now, since=now, attempts=0)
                self.note(name, "its spec changed since it finished: started again")
            self._write_parallel(name)
        self.save()

    def save(self):
        _write_json(self.p.saved, {"runs": self.runs, "done_powered_off": self.done_powered_off,
                                   "runs_hash": self.runs_hash})

    def note(self, name, text):
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(self.clock()))} supervisor: {text}"
        with open(os.path.join(self.p.logs, "supervisor.log"), "a", encoding="utf-8") as f:
            f.write(f"{name or '-'}: {line}\n")
        spec = self.specs.get(name)
        folder = spec and os.path.join(self.p.repo, spec["out"], name)
        if folder and os.path.isdir(folder):
            with open(os.path.join(folder, "ALERTS.txt"), "a", encoding="utf-8") as f:
                f.write(f"{line}\n")

    def _write_parallel(self, name):
        path = os.path.join(self.p.parallel, name)
        with open(f"{path}.tmp", "w", encoding="utf-8") as f:
            f.write(f"{self.runs[name]['parallel']}\n")
        os.replace(f"{path}.tmp", path)

    def _names(self, which):
        if which == "all":
            return [n for n in self.specs if n in self.runs]
        if which not in self.runs:
            raise KeyError(f"no run {which!r}")
        return [which]

    # -- starting, stopping and the end of a run's process

    def start(self, name):
        r, now = self.runs[name], self.clock()
        spec_path = os.path.join(self.p.specs, f"{name}.yaml")
        with open(spec_path, "w", encoding="utf-8") as f:
            yaml.safe_dump(self.specs[name], f, sort_keys=False)
        outcome = os.path.join(self.p.outcome, f"{name}.json")
        if os.path.exists(outcome):
            os.remove(outcome)
        self._write_parallel(name)
        command = [sys.executable, "-m", "cloud.run", spec_path, "--parallel-file",
                   os.path.join(self.p.parallel, name), "--outcome", outcome]
        if self.s.get("program_slots"):  # shared by every run: slot files in state/slots (.lock: never copied)
            command += ["--slots", str(self.s["program_slots"]), "--slots-dir", os.path.join(self.p.state, "slots")]
        self.procs[name] = self.spawn(command, self.p.repo, os.path.join(self.p.logs, f"{name}.log"))
        r.update(state="running", started_at=now, since=now, next_start=None, spec_hash=_hash(self.specs[name]))
        self.note(name, f"started ({r['parallel']} episodes at once)")

    def stop(self, name, after):
        proc, r = self.procs.get(name), self.runs[name]
        if proc is None:
            return
        proc.send_signal(signal.SIGTERM)
        r.update(state="stopping", after_stop=after, stop_sent=self.clock())
        self.note(name, f"asked to pause ({after})")

    def _stagger(self, t):
        gap = self.s["stagger_min"] * 60
        others = [r["next_start"] for r in self.runs.values() if r["state"] == "waiting" and r.get("next_start")]
        while near := [o for o in others if abs(t - o) < gap]:
            t = max(near) + gap
        return t

    def orphaned(self, name):
        """A run recorded as running with no process here (the supervisor restarted, or recording its end failed):
        what its process wrote decides, else it resumes, or stays held if an operator paused it."""
        r, now = self.runs[name], self.clock()
        found = _read_json(os.path.join(self.p.outcome, f"{name}.json"), {}) or {}
        if found.get("outcome"):
            self.conclude(name, EXIT.get(found["outcome"], 1))
        elif r.get("after_stop") == "held" and not r.pop("resume_on_boot", False):
            r.pop("after_stop")
            r.update(state="held", since=now, next_start=None)
            self.note(name, "its process ended with the supervisor; held, as an operator asked")
        else:
            r.pop("after_stop", None)
            r.pop("resume_on_boot", None)
            r.update(state="waiting", next_start=self._stagger(now), since=now)
            self.note(name, f"its process ended with the supervisor: resumes at {_iso(r['next_start'])}")

    def ended(self, name, code):
        del self.procs[name]
        self.conclude(name, code)

    def conclude(self, name, code):
        r, now = self.runs[name], self.clock()
        found = _read_json(os.path.join(self.p.outcome, f"{name}.json"), {}) or {}
        kind = found.get("outcome") or OUTCOMES.get(code, "killed" if code < 0 else "error")
        error = found.get("error") or (f"exit status {code}" if kind != "done" else None)
        r.update(last_outcome=kind, last_error=error, since=now)
        self._next_state(name, r, kind, error, now)
        if r["state"] != "held":  # it ended some other way (a cap, a person needed): no VM stop's pause to undo
            r.pop("resume_on_boot", None)
        if r.pop("removed", False):  # dropped from the runs file while it ran: never started again from here
            if r["state"] == "waiting":
                r.update(state="held", next_start=None)
            self.specs.pop(name, None)
            self.note(name, f"left the runs file: {r['state']} until it is listed again")

    def _next_state(self, name, r, kind, error, now):
        after = r.pop("after_stop", None)
        if after and kind in ("operator", "outage", "killed"):
            if after == "held":
                r["state"] = "held"
            else:  # restart, or the supervisor stopping: resume at once
                r.update(state="waiting", next_start=now)
            self.note(name, f"paused ({after})")
        elif kind == "done":
            spec = self.specs.get(name)
            if spec is not None and r.get("spec_hash") not in (None, _hash(spec)):
                r.update(state="waiting", next_start=now, attempts=0)
                self.note(name, "done, but its spec changed while it ran (more generations?): started again")
            else:
                r["state"] = "done"
                self.note(name, "done")
        elif kind in ("outage", "operator"):
            ran = now - r.get("started_at", now)
            r["attempts"] = 1 if ran >= self.s["resume_every_min"] * 60 else r.get("attempts", 0) + 1
            if "HTTP 429" in (error or "") and r.get("pinned"):
                r["last_429"] = now
                self.note(name, f"throttled by the provider (HTTP 429): kept at {r['parallel']} (set by an operator)")
            elif "HTTP 429" in (error or ""):
                before = r["parallel"]
                r["parallel"] = max(self.s["parallel_floor"], before // 2)
                r["last_429"] = now
                self._write_parallel(name)
                self.note(name, f"throttled by the provider (HTTP 429): episodes at once {before} -> {r['parallel']}")
            waits = self.s["resume_after_min"]
            wait = waits[r["attempts"] - 1] if r["attempts"] <= len(waits) else self.s["resume_every_min"]
            r.update(state="waiting", next_start=self._stagger(now + wait * 60))
            self.note(name, f"paused by an outage; resume attempt {r['attempts']} at {_iso(r['next_start'])}")
        else:
            r["state"] = WAITS_FOR_OPERATOR.get(kind, "stopped")
            self.note(name, f"stopped ({kind}); waits for an operator: {(error or '')[:300]}")

    # -- operators' commands (state/control/*.json)

    def _control_files(self):
        return [os.path.join(self.p.control, e) for e in sorted(os.listdir(self.p.control)) if e.endswith(".json")]

    def controls(self):
        for path in self._control_files():
            command = _read_json(path, {}) or {}
            try:
                self.command(command.get("cmd"), command.get("run", "all"), command.get("value"))
            except (KeyError, ValueError, TypeError) as e:
                self.note(None, f"command {command} refused: {e}")
            self.save()  # its effect is on disk before the command is gone
            os.remove(path)

    def command(self, cmd, which, value=None):
        now = self.clock()
        if cmd == "set-parallel" and value != "auto":
            int(value)  # a bad number is refused before any run changes
        if cmd == "sync":
            self.next_sync = 0
            return
        for name in self._names(which):
            r = self.runs[name]
            if cmd == "pause":  # value "reboot" (ctl vm-stop): held only until the VM starts again
                reboot = value == "reboot"
                if r["state"] == "running":
                    r["resume_on_boot"] = reboot
                    self.stop(name, "held")
                elif r["state"] == "waiting":
                    r.update(state="held", since=now, next_start=None, resume_on_boot=reboot)
                    self.note(name, "held by an operator")
                elif r["state"] == "stopping" and r.get("after_stop") != "held":  # a restart, say: held instead
                    r.update(after_stop="held", resume_on_boot=reboot)
                    self.note(name, "held by an operator once it has paused")
                elif r["state"] == "held" and not reboot:
                    r.pop("resume_on_boot", None)  # an operator's own pause: still held after a reboot
            elif cmd in ("resume", "restart"):
                if value == "reboot":  # undo a VM stop's pause only: runs an operator held stay held
                    if not r.get("resume_on_boot") or r["state"] not in ("held", "stopping"):
                        continue
                    if r["state"] == "stopping":
                        r.pop("resume_on_boot")
                        r["after_stop"] = "restart"
                        self.note(name, "the VM stop was called off: resumes once it has paused")
                        continue
                if r["state"] == "stopping":  # still pausing (say, for a pause just sent): go on once it has
                    if r.get("after_stop") != "restart":
                        r.pop("resume_on_boot", None)
                        r["after_stop"] = "restart"
                        self.note(name, f"{cmd} by an operator: starts again once it has paused")
                elif cmd == "restart" and r["state"] == "running":
                    self.stop(name, "restart")
                elif r["state"] in RESUMABLE:
                    r["next_start"] = None
                    r.update(state="waiting", next_start=self._stagger(now), since=now, attempts=0)
                    r.pop("resume_on_boot", None)
                    self.note(name, f"{cmd} by an operator: starts at {_iso(r['next_start'])}")
            elif cmd == "set-parallel":
                if value == "auto":
                    r.update(pinned=False, last_raise=now)  # the hour before the next raise starts now
                else:
                    r.update(parallel=min(max(1, int(value)), r["max_parallel"]), pinned=True, last_raise=now)
                    self._write_parallel(name)
                self.note(name, f"episodes at once set to {r['parallel']}" + (" (pinned)" if r["pinned"] else ""))
            else:
                raise ValueError(f"unknown command {cmd!r}")

    # -- throttling: raise the episodes at once again

    def ramp(self):
        now, wait = self.clock(), self.s["ramp_after_min"] * 60
        for name, r in self.runs.items():
            if r["state"] != "running" or r.get("pinned") or r["parallel"] >= r["max_parallel"]:
                continue
            calm_since = max(r.get("last_429") or 0, r.get("last_raise") or 0, r.get("started_at") or 0)
            if now - calm_since >= wait:  # an hour without a 429 pause, running, since the last change
                before = r["parallel"]
                r.update(parallel=min(r["max_parallel"], 2 * before), last_raise=now)
                self._write_parallel(name)
                self.note(name, f"no 429 pause for {self.s['ramp_after_min']} min: episodes at once "
                                f"{before} -> {r['parallel']}")

    # -- progress, status and the bucket

    def _read_cached(self, path, read):
        try:
            stamp = os.stat(path).st_mtime_ns
        except FileNotFoundError:
            return None
        hit = self.cache.get(path)
        if hit and hit[0] == stamp:
            return hit[1]
        value = read(path)
        self.cache[path] = (stamp, value)
        return value

    def progress(self, name):
        """What the run's own files say: generation and step, keep decisions, spend, alerts."""
        spec, r = self.specs[name], self.runs[name]
        folder = os.path.join(self.p.repo, spec["out"], name)

        def state(path):
            d = _read_json(path, {})
            decided = [e for e in d.get("log", []) if e.get("step") == "decided"]
            return {"generation": d.get("generation", 0), "step": d.get("step"),
                    "kept": decided and {f: v.get("kept") for f, v in decided[-1].get("decisions", {}).items()},
                    "kept_generation": decided[-1]["generation"] if decided else None}

        def alerts(path):
            with open(path, encoding="utf-8", errors="replace") as f:
                lines = f.read().splitlines()
            return {"alerts": len(lines), "last_alert": lines[-1][:500] if lines else None}

        info = {**(self._read_cached(os.path.join(folder, "state.json"), state) or {"generation": 0}),
                **(self._read_cached(os.path.join(folder, "ALERTS.txt"), alerts) or {"alerts": 0})}
        info["spend_usd"] = round((_read_json(os.path.join(folder, "spend.json"), {}) or {}).get("dollars", 0.0), 2)
        try:  # spend.json is written at every charge: a running run whose spend_at stops moving is stuck
            info["spend_at"] = _iso(os.stat(os.path.join(folder, "spend.json")).st_mtime)
        except OSError:
            info["spend_at"] = None
        gens = r.setdefault("gens", [])
        if not gens or gens[-1][0] != info["generation"]:
            gens.append([info["generation"], self.clock()])
            self.next_sync = 0  # a generation finished: copy the records now
        total = spec.get("generations", 1)
        info["eta"] = None
        if len(gens) >= 2 and r["state"] in ("running", "waiting") and gens[-1][0] > gens[0][0]:
            each = (gens[-1][1] - gens[0][1]) / (gens[-1][0] - gens[0][0])
            info["eta"] = _iso(gens[-1][1] + each * (total - info["generation"]))
        return info

    def status(self):
        now = self.clock()
        runs = {}
        for name in self.specs:
            r = self.runs[name]
            runs[name] = {**self.progress(name), "state": r["state"], "since": _iso(r.get("since")),
                          "pid": getattr(self.procs.get(name), "pid", None), "generations": self.specs[name].get(
                              "generations", 1), "cap_usd": self.specs[name].get("cost_cap_usd"),
                          "parallel": r["parallel"], "max_parallel": r["max_parallel"], "pinned": r.get("pinned"),
                          "next_start": _iso(r.get("next_start")), "resume_attempts": r.get("attempts", 0),
                          "last_429": _iso(r.get("last_429")), "last_outcome": r.get("last_outcome"),
                          "after_stop": r.get("after_stop"), "resume_on_boot": r.get("resume_on_boot", False),
                          "last_error": (r.get("last_error") or "")[:1000] or None}
        host = {"load": list(os.getloadavg()), "disk_free_gb": round(shutil.disk_usage(self.p.state).free / 2**30, 1)}
        try:
            with open("/proc/meminfo", encoding="ascii") as f:
                host["mem_available_gb"] = round(int(re.search(r"MemAvailable:\s+(\d+)", f.read())[1]) / 2**20, 1)
        except (OSError, TypeError):
            pass
        data = {"heartbeat": _iso(now), "heartbeat_epoch": now, "commit": self._commit(), "host": host,
                "sync": self.sync_info, "runs_file": os.path.exists(self.p.runs_file), "runs": runs,
                "all_done": bool(runs) and all(v["state"] == "done" for v in runs.values())}
        _write_json(self.p.status, data)
        return data

    def _commit(self):
        try:
            done = subprocess.run(["git", "-C", self.p.repo, "rev-parse", "HEAD"], capture_output=True, text=True,
                                  timeout=30)
            return done.stdout.strip() or None
        except (OSError, subprocess.SubprocessError):
            return None

    def _job(self, key, work):
        """Run `work` in the background (one per key at a time), or at once when background is off."""
        if not self.background:
            work()
        elif not (key in self.jobs and self.jobs[key].is_alive()):
            self.jobs[key] = threading.Thread(target=work, name=key, daemon=True)
            self.jobs[key].start()

    def _sync_work(self, final=False):
        folders = sorted({os.path.normpath(s["out"]) for s in list(self.specs.values())}) + ["state"]
        errors = []
        for rel in folders:  # one folder failing does not keep the others from the bucket
            src = os.path.join(self.p.repo, rel) if rel != "state" else self.p.state
            if not os.path.isdir(src):
                continue
            code, err = self.gcloud(["storage", "rsync", "--recursive", "--continue-on-error",
                                     r"--exclude=.*\.(lock|tmp)$", src, f"gs://{self.bucket}/{rel.lstrip('/')}"])
            if code and (final or not _still_growing(err)):
                lines = err.splitlines() or [""]
                errors.append(f"{rel}: {lines[0][:300]}" + (f" (and {len(lines) - 1} more)" if len(lines) > 1 else ""))
        if errors:
            self.sync_info["last_error"] = f"{_iso(self.clock())} " + "; ".join(errors)
            return False
        self.sync_info.update(last_ok=_iso(self.clock()), last_error=None)
        return True

    def sync(self, wait=False, final=False):
        if wait:
            job = self.jobs.get("sync")
            if job:
                job.join()
            return self._sync_work(final)
        else:
            self._job("sync", self._sync_work)

    def _copy_status(self):
        self.gcloud(["storage", "cp", self.p.status, f"gs://{self.bucket}/status.json"])

    # -- the loop

    def tick(self):
        now = self.clock()
        self.read_runs()
        self.controls()
        for name, proc in list(self.procs.items()):
            code = proc.poll()
            if code is not None:
                self.ended(name, code)
            elif self.runs[name]["state"] == "stopping" and now - self.runs[name]["stop_sent"] > self.s["stop_grace_s"]:
                self.kill(proc)
                self.note(name, "did not pause in time: killed")
        for name in list(self.runs):
            if self.runs[name]["state"] in ("running", "stopping") and name not in self.procs:
                self.orphaned(name)  # an end whose recording failed last tick
        for name, r in self.runs.items():
            if name in self.specs and r["state"] == "waiting" and name not in self.procs and r["next_start"] <= now:
                self.start(name)
        self.ramp()
        self.save()
        if now >= self.next_status:
            data = self.status()
            self._job("status", self._copy_status)
            self.next_status = now + self.s["status_every_s"]
            if data["all_done"] and not self.done_powered_off and not self.procs:
                if not self.sync(wait=True, final=True):  # the VM stays on until the last records are in the bucket
                    self.note(None, f"every run is done, but the last copy failed: {self.sync_info['last_error']}")
                    return
                self.status()
                self._copy_status()
                self.done_powered_off = True
                self.save()
                self.note(None, "every run is done")
                if self.cfg["vm"].get("stop_when_done"):
                    self.poweroff()
        if now >= self.next_sync:
            self.sync()
            self.next_sync = now + self.s["sync_every_min"] * 60

    def shutdown(self, sleep=time.sleep):
        """Pause every run and wait for them (stop_grace_s at most); they resume when the supervisor starts again."""
        for name in list(self.procs):
            if self.runs[name]["state"] != "stopping":  # a pause already asked for keeps its own ending (held...)
                self.stop(name, "shutdown")
        end = self.clock() + self.s["stop_grace_s"]
        while self.procs and self.clock() < end:
            for name, proc in list(self.procs.items()):
                code = proc.poll()
                if code is not None:
                    self.ended(name, code)
            sleep(1)
        for name, proc in list(self.procs.items()):
            self.kill(proc)
            self.ended(name, proc.wait())
        for r in self.runs.values():
            if r["state"] == "stopping":
                r.update(state="waiting", next_start=self.clock())
        self.save()
        self.status()
        self.sync(wait=True, final=True)
        self._copy_status()


def serve(cfg):
    sup = Supervisor(cfg)
    stopping = threading.Event()
    signal.signal(signal.SIGTERM, lambda *_: stopping.set())
    while not stopping.is_set():
        try:
            sup.tick()
        except Exception as e:  # noqa: BLE001 - one bad tick must not end the supervisor; it is logged
            sup.note(None, f"tick failed: {type(e).__name__}: {e}")
        stopping.wait(cfg["supervisor"]["tick_s"])
    sup.shutdown()


def hand_over(cfg, runs_path):
    """Check every spec of the runs file as the loop would (before anything is spent), then give it to the
    service."""
    from learning.loop import check_spec

    with open(runs_path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    specs = data if isinstance(data, list) else [data]
    names = [s["name"] for s in specs]
    if len(set(names)) != len(names):
        raise ValueError("two specs share a name")
    for spec in specs:
        for key in ("name", "out"):  # every path of the run (and the supervisor's records) is built from these
            if not isinstance(spec.get(key), str) or not spec[key].strip():
                raise ValueError(f"a spec needs {key!r}: {spec.get('name', spec)}")
        if "/" in spec["name"] or spec["name"].startswith("."):
            raise ValueError(f"a run's name must be a plain folder name, not {spec['name']!r}")
        check_spec(spec)
    p = Paths(cfg["supervisor"]["home"])
    p.make()
    live = [n for n, r in (_read_json(p.saved, {}) or {}).get("runs", {}).items()
            if r["state"] in ("running", "stopping", "waiting") and n not in names]
    if live:
        raise ValueError(f"the new runs file leaves out runs still going: {', '.join(sorted(live))}. Pause them "
                         f"first (ctl pause RUN), or keep them in the file")
    with open(f"{p.runs_file}.tmp", "w", encoding="utf-8") as f:
        yaml.safe_dump(specs, f, sort_keys=False)
    os.replace(f"{p.runs_file}.tmp", p.runs_file)
    return names


def queue(cfg, cmd, which="all", value=None):
    p = Paths(cfg["supervisor"]["home"])
    p.make()
    name = f"{time.time_ns()}-{uuid.uuid4().hex[:8]}.json"
    _write_json(os.path.join(p.control, name), {"cmd": cmd, "run": which, "value": value})


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m cloud.supervisor")
    sub = parser.add_subparsers(dest="what", required=True)
    sub.add_parser("run").add_argument("config")
    start = sub.add_parser("start")
    start.add_argument("config")
    start.add_argument("runs")
    ctl = sub.add_parser("ctl")
    ctl.add_argument("config")
    ctl.add_argument("cmd", choices=["pause", "resume", "restart", "set-parallel", "sync"])
    ctl.add_argument("run", nargs="?", default="all")
    ctl.add_argument("value", nargs="?")
    args = parser.parse_args(argv)
    cfg = load_config(args.config)
    if args.what == "run":
        serve(cfg)
    elif args.what == "start":
        print("handed over: " + ", ".join(hand_over(cfg, args.runs)))
    else:
        if args.cmd == "set-parallel" and args.value is None:
            parser.error("set-parallel needs a number or auto")
        queue(cfg, args.cmd, args.run, args.value)
        print(f"queued: {args.cmd} {args.run} {args.value or ''}".rstrip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
