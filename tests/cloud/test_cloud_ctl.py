"""cloud/ctl.py without a cloud: setup creates only what is missing, the status table, and the commands it sends."""

import subprocess
import time

from cloud import ctl

CFG = ctl.load()


class Recorder:
    """A fake gcloud: describe commands succeed when `existing` says so; every command is recorded."""

    def __init__(self, existing, enabled=(), refuse=None):
        self.existing, self.enabled, self.refuse, self.calls = existing, enabled, refuse, []

    def __call__(self, command, **kwargs):
        self.calls.append(command)
        if "services" in command and "list" in command:
            return subprocess.CompletedProcess(command, 0, "\n".join(self.enabled), "")
        if self.refuse and all(w in command for w in self.refuse):
            return subprocess.CompletedProcess(command, 1, "", "ERROR: (gcloud) PERMISSION_DENIED")
        failed = "describe" in command and not self.existing
        return subprocess.CompletedProcess(command, 1 if failed else 0, "", "")

    def made(self, *words):
        return [c for c in self.calls if all(w in c for w in words)]


def test_setup_creates_what_is_missing():
    fake = Recorder(existing=False)
    ctl.setup(ctl.Gcloud(CFG, runner=fake))
    vm = fake.made("instances", "create")[0]
    assert f"--machine-type={CFG['vm']['machine_type']}" in vm and "--scopes=cloud-platform" in vm
    assert any(a.startswith("--metadata-from-file=startup-script=") and a.endswith("cloud/startup.sh") for a in vm)
    assert f"--service-account={ctl.sa_email(CFG)}" in vm and "--metadata=enable-oslogin=TRUE" in vm
    assert fake.made("buckets", "create") and fake.made("service-accounts", "create")
    assert fake.made("firewall-rules", "create", f"--source-ranges={ctl.IAP_RANGE}")
    for role in ctl.SA_PROJECT_ROLES:
        assert fake.made("projects", "add-iam-policy-binding", f"--role={role}")
    for member in CFG["operators"]:
        for role in ("roles/storage.objectViewer", "roles/iap.tunnelResourceAccessor", "roles/compute.osAdminLogin",
                     "roles/iam.serviceAccountUser"):
            assert fake.made(f"--member={member}", f"--role={role}"), role
    assert all(c[-1] == f"--project={CFG['project']}" for c in fake.calls)


def test_setup_run_again_creates_nothing():
    fake = Recorder(existing=True)
    ctl.setup(ctl.Gcloud(CFG, runner=fake))
    assert not [c for c in fake.calls if "create" in c]


def test_setup_turns_on_only_the_apis_that_are_off():
    fake = Recorder(existing=True, enabled=ctl.APIS)
    ctl.setup(ctl.Gcloud(CFG, runner=fake))
    assert not fake.made("services", "enable")
    fake = Recorder(existing=True, enabled=ctl.APIS[1:])
    ctl.setup(ctl.Gcloud(CFG, runner=fake))
    assert [c[:4] for c in fake.made("services", "enable")] == [["gcloud", "services", "enable", ctl.APIS[0]]]


def test_setup_goes_on_when_the_grant_on_the_service_account_is_refused(capsys):
    fake = Recorder(existing=True, enabled=ctl.APIS, refuse=("service-accounts", "add-iam-policy-binding"))
    ctl.setup(ctl.Gcloud(CFG, runner=fake))
    out = capsys.readouterr().out
    assert "could not grant roles/iam.serviceAccountUser" in out and "PERMISSION_DENIED" in out
    assert "setup done" in out


def test_setup_goes_on_when_a_role_on_the_project_is_not_one_the_operator_may_grant(capsys):
    fake = Recorder(existing=True, enabled=ctl.APIS, refuse=("projects", "--role=roles/compute.viewer"))
    ctl.setup(ctl.Gcloud(CFG, runner=fake))
    out = capsys.readouterr().out
    assert "could not grant roles/compute.viewer on project" in out and "setup done" in out
    assert fake.made("compute", "instances", "add-iam-policy-binding", "--role=roles/compute.osAdminLogin")


def test_a_dry_run_changes_nothing(capsys):
    fake = Recorder(existing=False)
    ctl.setup(ctl.Gcloud(CFG, dry_run=True, runner=fake))
    assert all("describe" in c or c[1:3] == ["services", "list"] for c in fake.calls)
    assert "would run: gcloud compute instances create" in capsys.readouterr().out


def test_the_status_table_flags_a_stale_heartbeat():
    now = time.time()
    status = {"heartbeat": "t", "heartbeat_epoch": now - 600, "commit": "abc", "host": {}, "sync": {},
              "runs": {"main_compete_r0": {"state": "waiting", "generation": 2, "generations": 8, "spend_usd": 123.4,
                                           "cap_usd": 600, "parallel": 8, "max_parallel": 16, "pinned": False,
                                           "next_start": "2026-12-10T10:00:00Z", "last_outcome": "outage",
                                           "last_alert": "throttled"}}}
    text = ctl.render(status, now)
    assert "STALE" in text and "10.0 min ago" in text
    assert "main_compete_r0  waiting  2/8  $123/$600  8/16  2026-12-10T10:00:00Z  outage" in text
    assert "main_compete_r0: throttled" in text
    assert "STALE" not in ctl.render({**status, "heartbeat_epoch": now - 30}, now)


def test_commands_on_the_vm_run_as_spar_in_the_repo():
    command = ctl.as_spar("echo 'a b'")
    assert command.startswith("sudo -u spar -H bash -c ") and "cd /srv/spar/repo && echo" in command


def test_ssh_goes_through_iap_to_the_configured_vm():
    fake = Recorder(existing=True)
    ctl.Gcloud(CFG, runner=fake).ssh("uptime", capture=True)
    assert fake.calls[0][:3] == ["gcloud", "compute", "ssh"] and "--tunnel-through-iap" in fake.calls[0]
    assert CFG["vm"]["name"] in fake.calls[0] and ["--command", "uptime"] == fake.calls[0][-3:-1]


def test_vm_stop_stops_a_vm_it_cannot_reach_over_ssh():
    calls = []

    def runner(command, **kw):
        calls.append(command)
        code = 255 if "ssh" in command else 0
        return subprocess.CompletedProcess(command, code, "", "")

    g = ctl.Gcloud(ctl.load(), runner=runner)
    ctl.vm_stop(g, sleep=lambda s: None)
    assert any(c[1:4] == ["compute", "instances", "stop"] for c in calls)


def test_a_vm_that_cannot_be_stopped_gets_its_runs_back():
    calls = []

    def runner(command, **kw):
        calls.append(command)
        if command[1:4] == ["compute", "instances", "stop"]:
            return subprocess.CompletedProcess(command, 1, "", "ERROR: PERMISSION_DENIED")
        if command[1:3] == ["storage", "cat"]:
            return subprocess.CompletedProcess(command, 0, '{"runs": {}, "heartbeat_epoch": %f}' % time.time(), "")
        return subprocess.CompletedProcess(command, 0, "", "")

    g = ctl.Gcloud(ctl.load(), runner=runner)
    try:
        ctl.vm_stop(g, sleep=lambda s: None)
        raise AssertionError("vm_stop went on after a refused stop")
    except SystemExit as e:
        assert "could not stop the VM" in str(e) and "PERMISSION_DENIED" in str(e)
    assert any("resume all reboot" in " ".join(c) for c in calls if c[1:3] == ["compute", "ssh"])


def test_a_refused_resize_starts_the_vm_again(monkeypatch):
    calls = []

    def runner(command, **kw):
        calls.append(command)
        code = 1 if "set-machine-type" in command else 0
        return subprocess.CompletedProcess(command, code, "", "quota exceeded" if code else "")

    real = ctl.Gcloud
    monkeypatch.setattr(ctl, "Gcloud", lambda cfg, dry_run=False: real(cfg, dry_run, runner=runner))
    monkeypatch.setattr(ctl, "vm_stop", lambda g: None)
    try:
        ctl.main(["vm-resize", "n2-standard-32"])
    except SystemExit:
        pass
    assert calls[-1][1:4] == ["compute", "instances", "start"]


def test_setup_on_an_existing_vm_updates_its_startup_script():
    fake = Recorder(existing=True, enabled=ctl.APIS)
    ctl.setup(ctl.Gcloud(CFG, runner=fake))
    update = fake.made("instances", "add-metadata")
    assert update and update[0][-2].endswith("cloud/startup.sh")
    fresh = Recorder(existing=False, enabled=ctl.APIS)
    ctl.setup(ctl.Gcloud(CFG, runner=fresh))
    assert not fresh.made("instances", "add-metadata")  # a new VM gets it with its creation
