"""cloud/supervisor.py with a fake clock, fake run processes and a fake gcloud: starts, outage resumes with backoff and
stagger, throttling down and back up, operators' commands, status.json, the bucket, power-off and restarts."""

import json
import os
import signal

import pytest
import yaml

from cloud import supervisor
from cloud.supervisor import Supervisor

MIN = 60
OUTAGE_429 = ("Paused: paused: a provider outage outlasted the model layer's retries: HTTP 429 Resource exhausted. "
              "Paused episodes: s1_p0")
OUTAGE_5XX = "Paused: paused: a provider outage outlasted the model layer's retries: HTTP 503 unavailable"


class Clock:
    def __init__(self):
        self.t = 1_800_000_000.0

    def __call__(self):
        return self.t

    def advance(self, seconds):
        self.t += seconds


class Proc:
    def __init__(self, command):
        self.command, self.code, self.signals, self.pid = command, None, [], 1000 + len(command)

    def poll(self):
        return self.code

    def wait(self):
        return self.code

    def send_signal(self, sig):
        self.signals.append(sig)

    def kill(self):
        self.code = -9


class World:
    """A supervisor home with a runs file, and every process and gcloud call the supervisor made."""

    def __init__(self, tmp_path, specs=None, **numbers):
        self.home, self.clock, self.procs, self.gcloud_calls, self.poweroffs = tmp_path, Clock(), [], [], 0
        self.cfg = {"bucket": "b", "vm": {"stop_when_done": True}, "supervisor": {
            "home": str(tmp_path), "tick_s": 15, "status_every_s": 60, "sync_every_min": 10,
            "resume_after_min": [15, 30, 60], "resume_every_min": 60, "stagger_min": 3, "parallel_floor": 2,
            "ramp_after_min": 60, "stop_grace_s": 300, **numbers}}
        os.makedirs(tmp_path / "repo", exist_ok=True)
        self.specs = specs or [{"name": "a", "arm": "compete", "generations": 3, "out": "runs/learning",
                                "cost_cap_usd": 600},
                               {"name": "b", "arm": "sham", "generations": 3, "out": "runs/learning"}]
        self.write_runs(self.specs)
        self.sup = self.new()

    def write_runs(self, specs):
        (self.home / "state").mkdir(exist_ok=True)
        (self.home / "state" / "runs.yaml").write_text(yaml.safe_dump(specs))

    def new(self):
        def spawn(command, cwd, log):
            proc = Proc(command)
            proc.name = os.path.basename(command[3]).removesuffix(".yaml")
            self.procs.append(proc)
            return proc

        def gcloud(args):
            self.gcloud_calls.append(args)
            return 0, ""

        def poweroff():
            self.poweroffs += 1

        return Supervisor(self.cfg, clock=self.clock, spawn=spawn, gcloud=gcloud, poweroff=poweroff,
                          kill=lambda proc: proc.kill(), background=False)

    def proc(self, name):
        return [p for p in self.procs if p.name == name][-1]

    def started(self, name):
        return len([p for p in self.procs if p.name == name])

    def end(self, name, code, outcome=None, error=None):
        if outcome:
            (self.home / "state" / "outcome" / f"{name}.json").write_text(json.dumps({"outcome": outcome,
                                                                                     "error": error}))
        self.proc(name).code = code

    def run(self, name):
        return self.sup.runs[name]

    def parallel_file(self, name):
        return int((self.home / "state" / "parallel" / name).read_text())

    def tick(self, advance=0):
        self.clock.advance(advance)
        self.sup.tick()

    def ctl(self, *args):
        supervisor.queue(self.cfg, *args)
        self.tick()

    def folder(self, name):
        path = self.home / "repo" / "runs" / "learning" / name
        path.mkdir(parents=True, exist_ok=True)
        return path


def test_every_run_starts_with_the_most_episodes_its_spec_allows(tmp_path):
    w = World(tmp_path, [{"name": "a", "arm": "compete", "out": "o"},
                         {"name": "b", "arm": "sham", "out": "o", "parallel": 6}])
    w.tick()
    assert w.started("a") == w.started("b") == 1
    assert (w.parallel_file("a"), w.parallel_file("b")) == (16, 6)
    command = w.proc("a").command
    assert command[1:3] == ["-m", "cloud.run"] and "--parallel-file" in command and "--outcome" in command
    assert yaml.safe_load(open(command[3])) == {"name": "a", "arm": "compete", "out": "o"}


def test_an_outage_is_resumed_after_15_30_60_then_every_60_minutes_and_runs_are_staggered(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.end("a", 3, "outage", OUTAGE_5XX)
    w.end("b", 3, "outage", OUTAGE_5XX)
    w.tick()
    assert (w.run("a")["state"], w.run("b")["state"]) == ("waiting", "waiting")
    starts = sorted([w.run("a")["next_start"], w.run("b")["next_start"]])
    assert starts == [w.clock.t + 15 * MIN, w.clock.t + 18 * MIN]  # the second waits 3 minutes more
    assert w.parallel_file("a") == 16  # not a 429: the episodes at once stay
    waits = []
    for attempt in range(5):
        before = w.clock.t
        while w.run("a")["state"] != "running":
            w.tick(MIN)
        waits.append(round((w.clock.t - before) / MIN))
        w.end("a", 3, "outage", OUTAGE_5XX)
        w.tick()
    assert waits[1:] == [30, 60, 60, 60]
    assert waits[0] in (15, 16, 18, 19)


def test_a_run_that_went_well_for_an_hour_starts_its_backoff_again(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.end("a", 3, "outage", OUTAGE_5XX)
    w.tick()
    w.tick(15 * MIN)
    assert w.run("a")["state"] == "running" and w.run("a")["attempts"] == 1
    w.tick(61 * MIN)
    w.end("a", 3, "outage", OUTAGE_5XX)
    w.tick()
    assert w.run("a")["attempts"] == 1 and w.run("a")["next_start"] - w.clock.t >= 15 * MIN


def test_a_429_pause_halves_the_episodes_down_to_the_floor_and_an_hour_without_one_doubles_them(tmp_path):
    w = World(tmp_path)
    w.tick()
    for expected in (8, 4, 2, 2):
        w.end("a", 3, "outage", OUTAGE_429)
        w.tick()
        assert w.run("a")["parallel"] == w.parallel_file("a") == expected
        while w.run("a")["state"] != "running":
            w.tick(MIN)
    w.tick(59 * MIN)
    assert w.parallel_file("a") == 2  # the hour counts from the resume, not from the 429 pause
    w.tick(2 * MIN)
    assert w.parallel_file("a") == 4 and w.started("a") == 5  # raised live: the run was not restarted
    w.tick(30 * MIN)
    assert w.parallel_file("a") == 4  # at most once an hour
    w.tick(31 * MIN)
    assert w.parallel_file("a") == 8
    w.tick(61 * MIN)
    w.tick(61 * MIN)
    assert w.parallel_file("a") == 16
    alerts = (w.home / "state" / "logs" / "supervisor.log").read_text()
    assert "HTTP 429" in alerts and "16 -> 8" in alerts and "8 -> 16" in alerts


def test_the_change_is_noted_in_the_runs_alerts(tmp_path):
    w = World(tmp_path)
    folder = w.folder("a")
    w.tick()
    w.end("a", 3, "outage", OUTAGE_429)
    w.tick()
    text = (folder / "ALERTS.txt").read_text()
    assert "supervisor: throttled by the provider (HTTP 429): episodes at once 16 -> 8" in text
    assert "resume attempt 1" in text


@pytest.mark.parametrize("code, outcome, state", [(4, "needs_person", "needs_person"), (6, "not_ok", "needs_person"),
                                                  (5, "cost_cap", "cost_cap"), (1, "error", "stopped"),
                                                  (8, "busy", "stopped"), (-9, None, "stopped")])
def test_a_stop_the_supervisor_cannot_fix_waits_for_an_operator(tmp_path, code, outcome, state):
    w = World(tmp_path)
    w.tick()
    w.end("a", code, outcome, "why" if outcome else None)
    w.tick()
    assert w.run("a")["state"] == state
    w.tick(24 * 60 * MIN)
    assert w.started("a") == 1
    w.ctl("resume", "a")
    assert w.run("a")["state"] == "running" and w.started("a") == 2


def test_a_finished_run_is_done_and_starts_again_only_when_asked_or_extended(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.end("a", 0, "done")
    w.tick(10 * 60 * MIN)
    assert w.run("a")["state"] == "done" and w.started("a") == 1
    w.ctl("resume", "a")  # the loop finds nothing left to play and ends at once
    assert w.started("a") == 2
    w.end("a", 0, "done")
    w.tick()
    w.write_runs([{**w.specs[0], "generations": 5}, w.specs[1]])  # extended
    os.utime(w.home / "state" / "runs.yaml", ns=(1, 1))
    w.tick()
    assert w.run("a")["state"] == "running" and w.started("a") == 3
    assert w.started("b") == 1


def test_pause_stops_a_run_gracefully_and_holds_it_until_resume(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "a")
    assert w.proc("a").signals == [signal.SIGTERM] and w.run("a")["state"] == "stopping"
    w.end("a", 7, "operator", "Paused: paused: an operator paused the run: stopped by the supervisor (SIGTERM)")
    w.tick()
    assert w.run("a")["state"] == "held"
    w.tick(5 * 60 * MIN)
    assert w.started("a") == 1
    w.ctl("resume", "all")
    assert w.run("a")["state"] == "running" and w.started("a") == 2
    assert w.started("b") == 1  # resume all leaves a running run alone


def test_a_run_that_does_not_pause_in_time_is_killed(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "a")
    w.tick(299)
    assert w.proc("a").code is None
    w.tick(2)
    assert w.proc("a").code == -9
    w.tick()
    assert w.run("a")["state"] == "held"


def test_restart_stops_and_starts_a_run(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("restart", "a")
    w.end("a", 7, "operator", "paused")
    w.tick()
    assert w.run("a")["state"] == "running" and w.started("a") == 2


def test_set_parallel_pins_the_number_until_auto(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("set-parallel", "all", "3")
    assert w.parallel_file("a") == w.parallel_file("b") == 3
    w.tick(5 * 60 * MIN)
    assert w.parallel_file("a") == 3  # pinned: no ramp
    w.ctl("set-parallel", "a", "99")
    assert w.parallel_file("a") == 16  # never above the spec's parallel
    w.ctl("set-parallel", "b", "auto")
    w.tick(61 * MIN)
    assert w.parallel_file("b") == 6


def test_a_bad_command_is_noted_and_does_not_stop_the_supervisor(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "nosuch")
    w.ctl("set-parallel", "a", "many")
    assert "refused" in (w.home / "state" / "logs" / "supervisor.log").read_text()
    assert w.run("a")["state"] == "running"


def test_status_json_holds_the_heartbeat_and_each_runs_progress(tmp_path):
    w = World(tmp_path)
    folder = w.folder("a")
    (folder / "state.json").write_text(json.dumps({"generation": 2, "step": "written", "log": [
        {"generation": 1, "step": "decided", "decisions": {"buyer_0": {"kept": True}}},
        {"generation": 2, "step": "decided", "decisions": {"buyer_0": {"kept": False}, "manager_0": {"kept": True}}},
    ]}))
    (folder / "spend.json").write_text(json.dumps({"dollars": 123.456}))
    (folder / "ALERTS.txt").write_text("one\ntwo\n")
    w.tick()
    status = json.loads((w.home / "state" / "status.json").read_text())
    assert status["heartbeat_epoch"] == w.clock.t and not status["all_done"]
    a = status["runs"]["a"]
    assert (a["state"], a["generation"], a["generations"], a["spend_usd"], a["cap_usd"]) == ("running", 2, 3, 123.46,
                                                                                            600)
    assert a["kept"] == {"buyer_0": False, "manager_0": True} and a["kept_generation"] == 2
    assert (a["alerts"], a["parallel"], a["max_parallel"]) == (3, 16, 16)  # the supervisor's own line is the third
    assert a["last_alert"].endswith("supervisor: started (16 episodes at once)")
    assert ["storage", "cp", str(w.home / "state" / "status.json"), "gs://b/status.json"] in w.gcloud_calls


def test_the_eta_follows_the_pace_of_generations(tmp_path):
    w = World(tmp_path)
    folder = w.folder("a")
    for g in range(3):
        (folder / "state.json").write_text(json.dumps({"generation": g, "log": []}))
        os.utime(folder / "state.json", ns=(g, g))
        w.tick(0 if g == 0 else 2 * 60 * MIN)
    status = json.loads((w.home / "state" / "status.json").read_text())
    assert status["runs"]["a"]["eta"] == supervisor._iso(w.clock.t + 2 * 60 * MIN)


def test_records_reach_the_bucket_every_10_minutes_and_after_each_generation(tmp_path):
    w = World(tmp_path)
    folder = w.folder("a")
    rsync = lambda: [c for c in w.gcloud_calls if c[:2] == ["storage", "rsync"]]  # noqa: E731
    w.tick()
    assert [c[-1] for c in rsync()] == ["gs://b/runs/learning", "gs://b/state"]
    w.tick(5 * MIN)
    assert len(rsync()) == 2
    (folder / "state.json").write_text(json.dumps({"generation": 1, "log": []}))
    w.tick(MIN)  # status reads the new generation, and the copy follows at the next tick
    w.tick(15)
    assert len(rsync()) == 4
    w.tick(10 * MIN)
    assert len(rsync()) == 6
    assert all(r"--exclude=.*\.(lock|tmp)$" in c for c in rsync())


def test_once_every_run_is_done_the_records_are_copied_and_the_vm_powers_off_once(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.end("a", 0, "done")
    w.tick()
    assert w.poweroffs == 0
    w.end("b", 0, "done")
    w.tick(MIN)
    assert w.poweroffs == 1
    assert json.loads((w.home / "state" / "status.json").read_text())["all_done"]
    w.sup = w.new()  # the VM started again by an operator: it stays on
    w.tick(MIN)
    assert w.poweroffs == 1


def test_the_vm_stays_on_until_the_last_records_reach_the_bucket(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.end("a", 0, "done")
    w.end("b", 0, "done")
    failing = w.sup.gcloud
    w.sup.gcloud = lambda args: (1, "503") if args[:2] == ["storage", "rsync"] else failing(args)
    w.tick(MIN)
    assert w.poweroffs == 0 and not w.sup.done_powered_off
    w.sup.gcloud = failing
    w.tick(MIN)
    assert w.poweroffs == 1


def test_a_pinned_run_keeps_its_episodes_after_a_429(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("set-parallel", "a", "6")
    w.end("a", 3, "outage", "HTTP 429 from the provider")
    w.tick()
    assert w.parallel_file("a") == 6 and w.run("a")["state"] == "waiting"


def test_a_run_paused_by_an_operator_stays_held_when_the_supervisor_stops_before_it_has(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "a")
    w.sup.shutdown(sleep=lambda s: w.clock.advance(s))
    assert w.run("a")["state"] == "held" and w.run("b")["state"] == "waiting"
    w.sup = w.new()
    w.tick()
    assert w.started("a") == 1 and w.started("b") == 2


def test_no_power_off_while_a_run_waits_for_an_operator(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.end("a", 0, "done")
    w.end("b", 4, "needs_person", "HTTP 403")
    w.tick(MIN)
    w.tick(MIN)
    assert w.poweroffs == 0


def test_runs_that_were_running_resume_when_the_supervisor_starts_again(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "b")
    w.end("b", 7, "operator", "paused")
    w.tick()
    w.sup = w.new()  # the VM rebooted without a clean stop
    w.tick()
    assert w.run("a")["state"] == "running" and w.started("a") == 2
    assert w.run("b")["state"] == "held" and w.started("b") == 1


def test_a_run_an_operator_held_stays_held_after_a_vm_stop(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "a")
    w.end("a", 7, "operator", "paused")
    w.tick()
    w.ctl("pause", "all", "reboot")
    w.end("b", 7, "operator", "paused")
    w.tick()
    w.sup = w.new()
    w.tick()
    assert w.run("a")["state"] == "held" and w.started("a") == 1
    assert w.run("b")["state"] == "running" and w.started("b") == 2


def test_a_run_left_out_of_a_new_runs_file_stays_visible_until_it_ends_and_is_not_started_again(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.write_runs([w.specs[0]])
    os.utime(w.home / "state" / "runs.yaml", ns=(1, 1))
    w.tick(MIN)
    status = json.loads((w.home / "state" / "status.json").read_text())
    assert set(status["runs"]) == {"a", "b"}
    w.ctl("pause", "all")
    assert w.proc("b").signals == [signal.SIGTERM]
    w.end("b", 3, "outage", OUTAGE_5XX)
    w.tick()
    assert w.run("b")["state"] == "held" and "b" not in w.sup.specs  # its record stays, held
    w.tick(2 * 60 * MIN)
    assert w.started("b") == 1
    w.write_runs(w.specs)  # listed again: still held until an operator resumes it
    os.utime(w.home / "state" / "runs.yaml", ns=(2, 2))
    w.tick(MIN)
    assert w.run("b")["state"] == "held" and w.started("b") == 1


def test_a_run_dropped_then_listed_again_while_it_runs_is_kept(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.write_runs([w.specs[0]])
    os.utime(w.home / "state" / "runs.yaml", ns=(1, 1))
    w.tick()
    w.write_runs(w.specs)
    os.utime(w.home / "state" / "runs.yaml", ns=(2, 2))
    w.tick()
    w.end("b", 3, "outage", OUTAGE_5XX)
    w.tick()
    assert w.run("b")["state"] == "waiting"
    w.tick(20 * MIN)
    assert w.started("b") == 2


def test_a_set_parallel_without_a_number_changes_no_run(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("set-parallel", "all", None)
    assert w.parallel_file("a") == w.parallel_file("b") == 16
    assert "refused" in (w.home / "state" / "logs" / "supervisor.log").read_text()


def test_a_crash_while_an_operator_pause_is_under_way_keeps_the_run_held(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "a")  # saved as stopping, held after; the supervisor dies before the run has paused
    w.sup = w.new()
    w.tick(10 * MIN)
    assert w.run("a")["state"] == "held" and w.started("a") == 1
    assert w.run("b")["state"] == "running" and w.started("b") == 2


def test_after_a_crash_what_a_runs_process_wrote_decides_not_a_blind_restart(tmp_path):
    w = World(tmp_path)
    w.tick()
    (w.home / "state" / "outcome" / "a.json").write_text(json.dumps({"outcome": "needs_person", "error": "HTTP 403"}))
    w.sup = w.new()  # a's process wrote its outcome and ended; the supervisor died before it recorded that
    w.tick(10 * MIN)
    assert w.run("a")["state"] == "needs_person" and w.started("a") == 1


def test_a_run_whose_end_could_not_be_recorded_is_concluded_on_the_next_tick(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.end("a", 4, "needs_person", "HTTP 403")
    real, calls = w.sup._next_state, []

    def failing(*args):
        calls.append(1)
        if len(calls) == 1:
            raise OSError("disk full")
        return real(*args)

    w.sup._next_state = failing
    with pytest.raises(OSError):
        w.tick()
    w.tick()
    assert w.run("a")["state"] == "needs_person" and w.started("a") == 1


def test_a_pause_during_a_restart_holds_the_run(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("restart", "a")
    w.ctl("pause", "a")
    w.end("a", 7, "operator", "paused")
    w.tick(10 * MIN)
    assert w.run("a")["state"] == "held" and w.started("a") == 1


def test_a_pause_for_a_vm_stop_that_arrives_after_the_boot_is_dropped(tmp_path):
    w = World(tmp_path)
    w.tick()
    supervisor.queue(w.cfg, "pause", "all", "reboot")  # queued, never read: the VM stopped first
    w.sup = w.new()
    w.tick(MIN)
    w.tick(3 * MIN)  # restarts after a boot are staggered
    assert w.run("a")["state"] == w.run("b")["state"] == "running"
    assert not os.listdir(w.home / "state" / "control")


def test_a_run_extended_while_it_runs_starts_again_when_it_ends(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.write_runs([{**w.specs[0], "generations": 5}, w.specs[1]])
    os.utime(w.home / "state" / "runs.yaml", ns=(1, 1))
    w.tick()
    w.end("a", 0, "done")  # the process had the old spec: it ends after 3 generations
    w.tick()
    assert w.run("a")["state"] == "running" and w.started("a") == 2


def test_a_folder_that_fails_to_copy_does_not_keep_the_others_from_the_bucket(tmp_path):
    w = World(tmp_path, specs=[{"name": "a", "arm": "compete", "out": "runs/one"},
                               {"name": "b", "arm": "sham", "out": "runs/two"}])
    for out in ("one", "two"):
        (w.home / "repo" / "runs" / out).mkdir(parents=True)
    copied = []

    def gcloud(args):
        copied.append(args[-1])
        return (1, "403") if args[-1].endswith("runs/one") else (0, "")

    w.sup.read_runs()
    w.sup.gcloud = gcloud
    assert not w.sup.sync(wait=True)
    assert "gs://b/runs/two" in copied and "gs://b/state" in copied
    assert "runs/one: 403" in w.sup.sync_info["last_error"]


def test_hand_over_refuses_a_runs_file_that_drops_a_run_still_going(tmp_path):
    w = World(tmp_path)
    w.tick()
    market = {"models": {"buyers": {"provider": "mock"}, "managers": {"provider": "mock"}}}
    runs = tmp_path / "new.yaml"
    runs.write_text(yaml.safe_dump([{"name": "a", "arm": "compete", "market": market, "out": "o"}]))
    with pytest.raises(ValueError, match="leaves out runs still going: b"):
        supervisor.hand_over(w.cfg, str(runs))


def test_runs_held_for_a_vm_stop_resume_on_boot(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "all", "reboot")
    w.end("a", 7, "operator", "paused")
    w.end("b", 7, "operator", "paused")
    w.tick()
    assert w.run("a")["state"] == w.run("b")["state"] == "held"
    w.sup = w.new()
    w.tick()
    assert w.started("a") == 2 and w.started("b") == 1  # restarts after a boot are staggered too
    w.tick(3 * MIN)
    assert w.started("b") == 2


def test_on_sigterm_every_run_pauses_and_resumes_with_the_next_supervisor(tmp_path):
    w = World(tmp_path)
    w.tick()

    def sleep(_):
        for p in w.procs:
            if p.signals and p.code is None:
                p.code = 7
        w.clock.advance(1)

    w.sup.shutdown(sleep=sleep)
    assert all(p.signals == [signal.SIGTERM] for p in w.procs)
    assert w.run("a")["state"] == w.run("b")["state"] == "waiting"
    w.sup = w.new()
    w.tick()
    assert w.started("a") == w.started("b") == 2


def test_a_new_runs_file_adds_runs_and_keeps_the_state_of_the_others(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.end("a", 0, "done")
    w.tick()
    w.write_runs(w.specs + [{"name": "c", "arm": "welfare", "out": "runs/learning"}])
    os.utime(w.home / "state" / "runs.yaml", ns=(1, 1))
    w.tick()
    assert w.run("a")["state"] == "done" and w.run("c")["state"] == "running"


def test_hand_over_checks_every_spec_before_giving_the_file_to_the_service(tmp_path):
    cfg = {"supervisor": {"home": str(tmp_path)}}
    market = {"models": {"buyers": {"provider": "mock"}, "managers": {"provider": "mock"}}}
    good = {"name": "a", "arm": "compete", "market": market, "out": "o"}
    runs = tmp_path / "runs.yaml"
    runs.write_text(yaml.safe_dump([good, {**good, "name": "b", "arm": "nosuch"}]))
    with pytest.raises(ValueError, match="unknown arm"):
        supervisor.hand_over(cfg, str(runs))
    assert not (tmp_path / "state" / "runs.yaml").exists()
    runs.write_text(yaml.safe_dump([good, good]))
    with pytest.raises(ValueError, match="share a name"):
        supervisor.hand_over(cfg, str(runs))
    runs.write_text(yaml.safe_dump([good]))
    assert supervisor.hand_over(cfg, str(runs)) == ["a"]
    assert yaml.safe_load((tmp_path / "state" / "runs.yaml").read_text()) == [good]


def test_a_run_whose_vm_stop_pause_ended_but_was_not_recorded_still_resumes_on_boot(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "all", "reboot")
    (w.home / "state" / "outcome" / "a.json").write_text(json.dumps({"outcome": "operator", "error": "paused"}))
    w.sup = w.new()  # a paused and said so; the VM went down before the supervisor recorded it
    w.tick()
    w.tick(3 * MIN)
    assert w.started("a") == 2 and w.started("b") == 2


def test_resume_all_reboot_calls_off_a_vm_stop_pause_and_leaves_operator_holds(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "a")
    w.end("a", 7, "operator", "paused")
    w.tick()
    w.ctl("pause", "all", "reboot")  # b is pausing for a VM stop that then fails
    w.ctl("resume", "all", "reboot")
    w.end("b", 7, "operator", "paused")
    w.tick()
    w.tick()
    assert w.run("a")["state"] == "held" and w.started("a") == 1
    assert w.started("b") == 2


def test_hand_over_refuses_a_spec_the_supervisor_cannot_place(tmp_path):
    cfg = {"supervisor": {"home": str(tmp_path)}}
    market = {"models": {"buyers": {"provider": "mock"}, "managers": {"provider": "mock"}}}
    runs = tmp_path / "runs.yaml"
    runs.write_text(yaml.safe_dump([{"name": "a", "arm": "compete", "market": market}]))
    with pytest.raises(ValueError, match="needs 'out'"):
        supervisor.hand_over(cfg, str(runs))
    runs.write_text(yaml.safe_dump([{"name": "x/a", "arm": "compete", "market": market, "out": "o"}]))
    with pytest.raises(ValueError, match="plain folder name"):
        supervisor.hand_over(cfg, str(runs))
    assert not (tmp_path / "state" / "runs.yaml").exists()


def test_a_run_that_needs_a_person_while_a_vm_stop_is_pending_is_not_resumed_when_the_stop_is_called_off(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "all", "reboot")
    w.end("a", 4, "needs_person", "HTTP 403")  # a stopped for a person before it could pause
    w.end("b", 7, "operator", "paused")
    w.tick()
    w.ctl("resume", "all", "reboot")
    w.tick()
    assert w.run("a")["state"] == "needs_person" and w.started("a") == 1
    assert w.started("b") == 2


def test_a_resume_sent_while_a_run_is_still_pausing_is_kept(tmp_path):
    w = World(tmp_path)
    w.tick()
    w.ctl("pause", "a")
    w.ctl("resume", "a")  # before a has paused
    w.end("a", 7, "operator", "paused")
    w.tick()
    w.tick()
    assert w.run("a")["state"] == "running" and w.started("a") == 2


def test_every_run_shares_the_vms_program_slots(tmp_path):
    w = World(tmp_path, program_slots=12)
    w.tick()
    for name in ("a", "b"):
        command = w.proc(name).command
        assert command[command.index("--slots") + 1] == "12"
        assert command[command.index("--slots-dir") + 1] == str(tmp_path / "state" / "slots")


def test_a_copy_whose_only_errors_are_files_still_being_written_is_a_good_copy(tmp_path):
    w = World(tmp_path)
    (w.home / "repo" / "runs" / "learning").mkdir(parents=True)
    growing = "ERROR: Source file size changed post-initiation.\nERROR: Source file size changed post-initiation."
    w.sup.read_runs()
    calls = []

    def gcloud(args):
        calls.append(args)
        return (1, growing) if "runs/learning" in args[-1] else (0, "")

    w.sup.gcloud = gcloud
    assert w.sup.sync(wait=True) and w.sup.sync_info["last_error"] is None
    assert all("--continue-on-error" in args for args in calls)  # the other files are copied all the same
    w.sup.gcloud = lambda args: (1, growing + "\nERROR: 403 Forbidden") if "runs/learning" in args[-1] else (0, "")
    assert not w.sup.sync(wait=True)
    assert "runs/learning: ERROR: Source file size changed post-initiation. (and 2 more)" in w.sup.sync_info["last_error"]


def test_the_last_copy_before_the_vm_powers_off_counts_a_growing_file_as_a_failure(tmp_path):
    w = World(tmp_path)
    (w.home / "repo" / "runs" / "learning").mkdir(parents=True)
    # gcloud storage rsync --continue-on-error's own output, captured with gcloud 594 (2026-12-10)
    real = "\n".join(["At file:///x/**, worker process 1 thread 2 listed 4...", "Copying file:///x/ep/log.jsonl to gs://b/ep/log.jsonl",
                      "ERROR: Source file size changed post-initiation.", ".................", "Average throughput: 948.0B/s"])
    errors = "\n".join(line for line in real.splitlines() if line.startswith("ERROR"))
    w.sup.read_runs()
    w.sup.gcloud = lambda args: (1, errors) if "runs/learning" in args[-1] else (0, "")
    assert w.sup.sync(wait=True)
    assert not w.sup.sync(wait=True, final=True)
