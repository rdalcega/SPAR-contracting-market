"""Operating the experiment VM from an operator's computer (needs the gcloud CLI, logged in as the operator). Every
command the monitor runs is one of these (cloud/MONITOR.md).

    python -m cloud.ctl setup [--dry-run]       create what is missing: APIs, service account, bucket, firewall, VM,
                                                operators' access (config.yaml); running it again changes nothing
    python -m cloud.ctl deploy [REF] [--force]  install a commit (default HEAD) on the VM as a git bundle through the
                                                bucket; refused while runs are running unless --force (which pauses
                                                them, restarts the supervisor on the new code, and resumes them)
    python -m cloud.ctl start RUNS.yaml         run the runs of that file (a path in the deployed repo)
    python -m cloud.ctl status [--json]         the VM's status.json, from the bucket
    python -m cloud.ctl logs RUN|supervisor [N] the last N lines (default 80) of a run's or the supervisor's log
    python -m cloud.ctl pause|resume|restart RUN|all
    python -m cloud.ctl set-parallel RUN|all N|auto
    python -m cloud.ctl sync                    copy the records to the bucket now
    python -m cloud.ctl fetch [DEST]            copy the bucket's records here (default runs/cloud)
    python -m cloud.ctl vm-stop | vm-start | vm-resize MACHINE_TYPE
    python -m cloud.ctl ssh [-- COMMAND...]
"""

import argparse
import json
import os
import shlex
import subprocess
import sys
import tempfile
import time

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
CONFIG = os.path.join(HERE, "config.yaml")
APIS = ["compute.googleapis.com", "iap.googleapis.com", "storage.googleapis.com", "aiplatform.googleapis.com",
        "cloudquotas.googleapis.com", "oslogin.googleapis.com"]
SA_PROJECT_ROLES = ["roles/aiplatform.user", "roles/logging.logWriter"]
IAP_RANGE = "35.235.240.0/20"  # where IAP's TCP forwarding comes from
FIREWALL = "spar-allow-iap-ssh"
TAG = "spar-runner"
VM_PYTHON = "/srv/spar/repo/.venv/bin/python"
VM_CONFIG = "/srv/spar/repo/cloud/config.yaml"


class Gcloud:
    """gcloud for one project; with dry_run it prints each command that would change something instead."""

    def __init__(self, cfg, dry_run=False, runner=subprocess.run):
        self.cfg, self.dry_run, self.runner = cfg, dry_run, runner

    def base(self, args):
        return ["gcloud", *args, f"--project={self.cfg['project']}"]

    def run(self, args, check=True, capture=False, changes=True, interactive=False):
        command = self.base(args)
        if self.dry_run and changes:
            print("would run: " + shlex.join(command))
            return subprocess.CompletedProcess(command, 0, "", "")
        if interactive:
            return self.runner(command, check=check)
        done = self.runner(command, capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if check and done.returncode:
            raise SystemExit(f"failed: {shlex.join(command)}\n{done.stderr.strip()}")
        if not capture and done.stdout.strip():
            print(done.stdout.strip())
        return done

    def exists(self, args):
        return self.runner(self.base(args), capture_output=True, text=True,
                           stdin=subprocess.DEVNULL).returncode == 0

    def ensure(self, what, describe, create):
        if self.exists(describe):
            print(f"{what}: exists")
        else:
            print(f"{what}: creating")
            self.run(create)

    def ssh(self, command, check=True, capture=False):
        vm = self.cfg["vm"]
        args = ["compute", "ssh", vm["name"], f"--zone={self.cfg['zone']}", "--tunnel-through-iap"]
        if command is not None:
            args += ["--command", command]
        return self.run(args, check=check, capture=capture, changes=False, interactive=not capture)


def load(path=CONFIG):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def sa_email(cfg):
    return f"{cfg['service_account']}@{cfg['project']}.iam.gserviceaccount.com"


def as_spar(script):
    """A shell command for SSH that runs `script` as the VM's spar user in the repo."""
    return f"sudo -u spar -H bash -c {shlex.quote('cd /srv/spar/repo && ' + script)}"


def _retrying(g, args, tries=6, sleep=time.sleep):
    """A grant just after its service account was made can fail until Google has propagated it."""
    for attempt in range(tries):
        if not g.run(args, check=attempt == tries - 1).returncode:
            return
        sleep(10)


def _grant(g, command, member, role, where):
    """Grant `role` to `member`; when it is refused, say what is missing and go on."""
    done = g.run([*command, f"--member={member}", f"--role={role}", "--format=none"], check=False)
    if done.returncode:
        reason = done.stderr.strip().splitlines()[-1] if done.stderr.strip() else "refused"
        print(f"operator {member}: could not grant {role} on {where} ({reason}). Skip this if they hold its "
              "permissions already (through another role or on the project), otherwise ask an admin.")


def setup(g):
    cfg, vm, email = g.cfg, g.cfg["vm"], sa_email(g.cfg)
    # Only what is off: turning on an API takes serviceusage.services.enable, which an operator may not hold.
    enabled = set(g.run(["services", "list", "--enabled", "--format=value(config.name)"], capture=True,
                        changes=False).stdout.split())
    missing = [api for api in APIS if api not in enabled]
    if missing:
        print(f"APIs: enabling {', '.join(missing)}")
        g.run(["services", "enable", *missing])
    else:
        print("APIs: all enabled")
    g.ensure(f"service account {email}", ["iam", "service-accounts", "describe", email],
             ["iam", "service-accounts", "create", cfg["service_account"], "--display-name=SPAR experiment VM"])
    for role in SA_PROJECT_ROLES:
        _retrying(g, ["projects", "add-iam-policy-binding", cfg["project"], f"--member=serviceAccount:{email}",
                      f"--role={role}", "--condition=None", "--format=none"])
    bucket = f"gs://{cfg['bucket']}"
    g.ensure(f"bucket {bucket}", ["storage", "buckets", "describe", bucket],
             ["storage", "buckets", "create", bucket, f"--location={cfg['region']}", "--uniform-bucket-level-access",
              "--public-access-prevention"])
    _retrying(g, ["storage", "buckets", "add-iam-policy-binding", bucket, f"--member=serviceAccount:{email}",
                  "--role=roles/storage.objectAdmin", "--format=none"])
    g.ensure(f"firewall rule {FIREWALL}", ["compute", "firewall-rules", "describe", FIREWALL],
             ["compute", "firewall-rules", "create", FIREWALL, "--network=default", "--direction=INGRESS",
              "--allow=tcp:22", f"--source-ranges={IAP_RANGE}", f"--target-tags={TAG}"])
    startup = os.path.join(HERE, "startup.sh")
    describe_vm = ["compute", "instances", "describe", vm["name"], f"--zone={cfg['zone']}"]
    if g.exists(describe_vm):  # its boot script as the repo has it now (it runs at every boot)
        print(f"VM {vm['name']}: exists; updating its startup script")
        g.run(["compute", "instances", "add-metadata", vm["name"], f"--zone={cfg['zone']}",
               f"--metadata-from-file=startup-script={startup}"])
    g.ensure(f"VM {vm['name']}", describe_vm,
             ["compute", "instances", "create", vm["name"], f"--zone={cfg['zone']}",
              f"--machine-type={vm['machine_type']}", f"--image-family={vm['image_family']}",
              f"--image-project={vm['image_project']}", f"--boot-disk-size={vm['disk_gb']}GB",
              "--boot-disk-type=pd-balanced", f"--service-account={email}", "--scopes=cloud-platform",
              f"--tags={TAG}", "--metadata=enable-oslogin=TRUE",
              f"--metadata-from-file=startup-script={startup}"])
    # What every ctl command needs: read the records and status, upload code bundles (deploy), SSH through IAP with
    # sudo, find the VM (compute.viewer: gcloud compute ssh looks up the project), stop, start and resize it, and act
    # as the VM's service account (vm-start, vm-resize). An operator who runs setup may hold the right to grant only
    # some roles (an IAM condition): a refused grant is reported and setup goes on.
    for member in cfg.get("operators", []):
        print(f"operator {member}: granting access")
        for role in ("roles/storage.objectViewer", "roles/storage.objectCreator"):
            _grant(g, ["storage", "buckets", "add-iam-policy-binding", bucket], member, role, f"bucket {bucket}")
        for role in ("roles/iap.tunnelResourceAccessor", "roles/compute.viewer"):
            _grant(g, ["projects", "add-iam-policy-binding", cfg["project"], "--condition=None"], member, role,
                   f"project {cfg['project']}")
        for role in ("roles/compute.osAdminLogin", "roles/compute.instanceAdmin.v1"):
            _grant(g, ["compute", "instances", "add-iam-policy-binding", vm["name"], f"--zone={cfg['zone']}"],
                   member, role, f"VM {vm['name']}")
        _grant(g, ["iam", "service-accounts", "add-iam-policy-binding", email], member,
               "roles/iam.serviceAccountUser", f"service account {email}")
    print("setup done. The VM's startup script takes a few minutes on first boot; then: "
          "uv run python -m cloud.ctl deploy")


def read_status(g):
    where = f"gs://{g.cfg['bucket']}/status.json"
    done = g.run(["storage", "cat", where], check=False, capture=True, changes=False)
    if done.returncode:
        err = done.stderr.strip()
        if any(w in err.lower() for w in ("reauth", "gcloud auth login", "refresh", "credentials")):
            raise SystemExit(f"your gcloud login has expired or is missing: run `gcloud auth login` ({err[-300:]})")
        raise SystemExit(f"could not read {where}: {err[-500:]}")
    return json.loads(done.stdout)


def render(status, now=None):
    """status.json as a table, its heartbeat's age first."""
    now = time.time() if now is None else now
    age = now - status.get("heartbeat_epoch", 0)
    sync = status.get("sync") or {}
    lines = [f"heartbeat {status.get('heartbeat')} ({age / 60:.1f} min ago)" + ("  STALE" if age > 300 else "")
             + ("  ALL DONE" if status.get("all_done") else ""),
             f"commit {status.get('commit')}  host {status.get('host')}",
             f"sync: last ok {sync.get('last_ok')}" + (f"  ERROR {sync['last_error']}" if sync.get("last_error") else "")]
    rows = [("run", "state", "gen", "spend", "eps", "next start", "last stop")]
    for name, r in sorted(status.get("runs", {}).items()):
        cap = r.get("cap_usd")
        rows.append((name, r["state"], f"{r.get('generation', 0)}/{r.get('generations')}",
                     f"${r.get('spend_usd', 0):.0f}/{'$' + str(cap) if cap else '-'}",
                     f"{r.get('parallel')}/{r.get('max_parallel')}" + ("p" if r.get("pinned") else ""),
                     r.get("next_start") or "-", (r.get("last_outcome") or "-")))
    widths = [max(len(str(row[i])) for row in rows) for i in range(len(rows[0]))]
    lines += ["  ".join(str(c).ljust(w) for c, w in zip(row, widths)).rstrip() for row in rows]
    for name, r in sorted(status.get("runs", {}).items()):
        if r.get("last_error") and r["state"] not in ("running", "done"):
            lines.append(f"{name} last error: {r['last_error'][:300]}")
        if r.get("last_alert"):
            lines.append(f"{name}: {r['last_alert']}")
    return "\n".join(lines)


def deploy(g, ref, force):
    sha = subprocess.run(["git", "-C", REPO, "rev-parse", f"{ref}^{{commit}}"], capture_output=True, text=True,
                         check=True).stdout.strip()
    ready = g.ssh("sudo test -x /srv/spar/.local/bin/uv && test -f /etc/systemd/system/spar-supervisor.service "
                  "&& echo ready", capture=True, check=False)
    if "ready" not in (ready.stdout or ""):
        raise SystemExit(f"the VM is not ready: its startup script has not finished, or it failed. Its log: gcloud "
                         f"compute instances get-serial-port-output {g.cfg['vm']['name']} --zone={g.cfg['zone']} "
                         f"| grep startup-script\n{(ready.stderr or '').strip()[-500:]}")
    if not force:  # the VM's own status.json (the bucket's may be a minute old); none yet on a fresh VM
        found = g.ssh("sudo cat /srv/spar/state/status.json 2>/dev/null || echo '{}'", capture=True)
        runs = json.loads(found.stdout or "{}").get("runs", {})
        busy = [n for n, r in runs.items() if r["state"] in ("running", "stopping", "waiting")]
        if busy:
            raise SystemExit(f"runs are running ({', '.join(busy)}): deploying would change their code mid-run. "
                             f"Use --force to pause them, deploy, and resume them on the new code.")
    bundle = os.path.join(tempfile.mkdtemp(), f"{sha}.bundle")
    subprocess.run(["git", "-C", REPO, "update-ref", "refs/deploy/tmp", sha], check=True)
    try:
        subprocess.run(["git", "-C", REPO, "bundle", "create", bundle, "refs/deploy/tmp"], check=True,
                       capture_output=True)
    finally:
        subprocess.run(["git", "-C", REPO, "update-ref", "-d", "refs/deploy/tmp"], check=True)
    remote = f"gs://{g.cfg['bucket']}/code/{sha}.bundle"
    g.run(["storage", "cp", "--no-clobber", bundle, remote])  # the same commit again: the bundle is already there
    fetch = (f"set -e; cd /srv/spar; [ -d repo/.git ] || git init -q repo; cd repo; "
             f"gcloud storage cp {remote} /tmp/spar.bundle; "
             f"git fetch -q /tmp/spar.bundle +refs/deploy/tmp:refs/deploy/current; rm -f /tmp/spar.bundle")
    switch = (f"cd /srv/spar/repo; prev=$(git rev-parse -q --verify HEAD || true); "
              f"if git checkout -q --detach {sha} && ~/.local/bin/uv sync --frozen -q; then exit 0; fi; "
              f'echo "install failed: back to $prev" >&2; '
              f'[ -n "$prev" ] && git checkout -q --detach "$prev" && ~/.local/bin/uv sync --frozen -q; exit 1')
    # The commit is fetched while the runs go on (that changes no file they use). Then the supervisor stops, which
    # pauses every run, so none imports code or starts a program from a checkout changing under it; the switch is
    # rolled back if it fails, and the supervisor starts again either way, resuming the runs.
    g.ssh(f"set -e; sudo -u spar -H bash -c {shlex.quote(fetch)}; set +e; sudo systemctl stop spar-supervisor; "
          f"sudo -u spar -H bash -c {shlex.quote(switch)}; ok=$?; sudo systemctl start spar-supervisor; "
          f"sudo systemctl is-active --quiet spar-supervisor || {{ echo 'the supervisor is not running' >&2; ok=1; }}; "
          f"exit $ok")
    print(f"deployed {sha}; the supervisor restarted on it")


def vm_stop(g, wait_s=900, sleep=time.sleep):
    """Pause every running run (each resumes when the VM starts again), wait until none is running, stop the VM.
    A VM that does not answer SSH is stopped anyway: the supervisor pauses the runs itself when the VM shuts down."""
    asked = g.ssh(as_spar(f"{VM_PYTHON} -m cloud.supervisor ctl {VM_CONFIG} pause all reboot"), check=False)
    end = time.time() + (wait_s if not asked.returncode else 0)
    if asked.returncode:
        print("could not reach the VM over SSH to pause the runs: stopping it anyway")
    while time.time() < end:
        sleep(60)  # status.json reaches the bucket every minute
        try:
            status = read_status(g)
            busy = [n for n, r in status.get("runs", {}).items() if r["state"] in ("running", "stopping")]
            if busy and time.time() - status.get("heartbeat_epoch", 0) > 300:
                print("the supervisor's heartbeat is stale: stopping the VM without waiting")
                break
        except SystemExit as e:  # a failed read: keep waiting, never leave the runs held on a running VM
            busy = [f"(status unreadable: {str(e)[:100]})"]
        if not busy:
            break
        print(f"waiting for {', '.join(busy)} to pause")
    stopped = g.run(["compute", "instances", "stop", g.cfg["vm"]["name"], f"--zone={g.cfg['zone']}"], check=False)
    if stopped.returncode:
        if not asked.returncode:  # the runs were paused for this stop: let them go on
            g.ssh(as_spar(f"{VM_PYTHON} -m cloud.supervisor ctl {VM_CONFIG} resume all reboot"), check=False)
        raise SystemExit(f"could not stop the VM; the runs paused for it were resumed:\n{stopped.stderr.strip()}")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m cloud.ctl")
    parser.add_argument("--config", default=CONFIG)
    sub = parser.add_subparsers(dest="what", required=True)
    sub.add_parser("setup").add_argument("--dry-run", action="store_true")
    p = sub.add_parser("deploy")
    p.add_argument("ref", nargs="?", default="HEAD")
    p.add_argument("--force", action="store_true")
    sub.add_parser("start").add_argument("runs")
    sub.add_parser("status").add_argument("--json", action="store_true")
    p = sub.add_parser("logs")
    p.add_argument("run")
    p.add_argument("lines", nargs="?", type=int, default=80)
    for cmd in ("pause", "resume", "restart"):
        sub.add_parser(cmd).add_argument("run")
    p = sub.add_parser("set-parallel")
    p.add_argument("run")
    p.add_argument("value")
    sub.add_parser("sync")
    sub.add_parser("fetch").add_argument("dest", nargs="?", default=os.path.join(REPO, "runs", "cloud"))
    sub.add_parser("vm-stop")
    sub.add_parser("vm-start")
    sub.add_parser("vm-resize").add_argument("machine_type")
    sub.add_parser("ssh").add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    cfg = load(args.config)
    g = Gcloud(cfg, dry_run=getattr(args, "dry_run", False))
    vm = ["compute", "instances"]
    where = [cfg["vm"]["name"], f"--zone={cfg['zone']}"]
    ctl = f"{VM_PYTHON} -m cloud.supervisor ctl {VM_CONFIG}"
    if args.what == "setup":
        setup(g)
    elif args.what == "deploy":
        deploy(g, args.ref, args.force)
    elif args.what == "start":
        g.ssh(as_spar(f"{VM_PYTHON} -m cloud.supervisor start {VM_CONFIG} {shlex.quote(args.runs)}"))
    elif args.what == "status":
        status = read_status(g)
        print(json.dumps(status, indent=1) if args.json else render(status))
    elif args.what == "logs":
        name = "supervisor" if args.run == "supervisor" else args.run
        g.ssh(f"sudo tail -n {int(args.lines)} {shlex.quote(f'/srv/spar/state/logs/{name}.log')}")
    elif args.what in ("pause", "resume", "restart"):
        g.ssh(as_spar(f"{ctl} {args.what} {shlex.quote(args.run)}"))
    elif args.what == "set-parallel":
        g.ssh(as_spar(f"{ctl} set-parallel {shlex.quote(args.run)} {shlex.quote(args.value)}"))
    elif args.what == "sync":
        g.ssh(as_spar(f"{ctl} sync"))
    elif args.what == "fetch":
        os.makedirs(args.dest, exist_ok=True)
        g.run(["storage", "rsync", "--recursive", f"gs://{cfg['bucket']}/runs", args.dest], changes=False)
    elif args.what == "vm-stop":
        vm_stop(g)
    elif args.what == "vm-start":
        g.run([*vm, "start", *where])
    elif args.what == "vm-resize":
        vm_stop(g)
        try:  # a refused type (quota, a typo) must not leave the VM off: start it either way
            g.run([*vm, "set-machine-type", *where, f"--machine-type={args.machine_type}"])
        finally:
            g.run([*vm, "start", *where])
    elif args.what == "ssh":
        command = args.command[1:] if args.command[:1] == ["--"] else args.command
        g.ssh(shlex.join(command) if command else None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
