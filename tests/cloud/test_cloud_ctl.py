"""cloud/ctl.py without a cloud: setup creates only what is missing, the status table, and the commands it sends."""

import subprocess
import time

from cloud import ctl

CFG = ctl.load()


class Recorder:
    """A fake gcloud: describe commands succeed when `existing` says so; every command is recorded."""

    def __init__(self, existing):
        self.existing, self.calls = existing, []

    def __call__(self, command, **kwargs):
        self.calls.append(command)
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


def test_a_dry_run_changes_nothing(capsys):
    fake = Recorder(existing=False)
    ctl.setup(ctl.Gcloud(CFG, dry_run=True, runner=fake))
    assert all("describe" in c for c in fake.calls)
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
