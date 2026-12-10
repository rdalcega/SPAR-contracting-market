#!/bin/bash
# The experiment VM's startup script (cloud/ctl.py setup passes it as metadata). Google runs it as root at every boot;
# each step checks before it changes anything, so it is safe to run again.
#
# It makes the spar user (home /srv/spar), installs uv and CPython 3.15 for it, empties that interpreter's own
# site-packages (the Linux sandbox refuses a host whose site-packages holds a package: market/sandbox.py), lets spar
# power the VM off once every run is done, and installs the supervisor's service, which starts once code is deployed
# (cloud/ctl.py deploy).
set -euo pipefail
UV_VERSION=0.13.6

id spar >/dev/null 2>&1 || useradd --system --create-home --home-dir /srv/spar --shell /bin/bash spar
if ! command -v git >/dev/null; then
  apt-get update -q
  DEBIAN_FRONTEND=noninteractive apt-get install -yq git curl ca-certificates
fi
if ! command -v gcloud >/dev/null && [ ! -x /snap/bin/gcloud ]; then
  snap wait system seed.loaded  # a snap install this early in the first boot fails until snapd has seeded
  for attempt in 1 2 3; do snap install google-cloud-cli --classic && break; sleep 20; done
  [ -x /snap/bin/gcloud ]
fi
# gcloud is a snap on Ubuntu's images, and a snap refuses to run for a user whose home is outside /home ("home
# directories outside of /home needs configuration") unless snapd is told where homes are: spar's is /srv/spar.
if [ -x /snap/bin/gcloud ] && [ "$(snap get system homedirs 2>/dev/null)" != /srv ]; then
  snap set system homedirs=/srv
fi

as_spar() { sudo -u spar -H bash -c "$1"; }
as_spar "[ -x ~/.local/bin/uv ] && ~/.local/bin/uv --version | grep -q ' $UV_VERSION' \
  || curl -LsSf https://astral.sh/uv/$UV_VERSION/install.sh | env UV_NO_MODIFY_PATH=1 sh"
as_spar "~/.local/bin/uv python install 3.15"
STDLIB=$(as_spar "~/.local/bin/uv run --no-project --python 3.15 python -I -c 'import sysconfig; print(sysconfig.get_path(\"stdlib\"))'")
if [ -d "$STDLIB/site-packages" ]; then
  find "$STDLIB/site-packages" -mindepth 1 -maxdepth 1 ! -name README.txt -exec rm -rf {} +
fi
mkdir -p /srv/spar/state && chown -R spar:spar /srv/spar/state

echo 'spar ALL=(root) NOPASSWD: /usr/bin/systemctl poweroff' > /etc/sudoers.d/spar-poweroff
chmod 0440 /etc/sudoers.d/spar-poweroff

cat > /etc/systemd/system/spar-supervisor.service <<'EOF'
[Unit]
Description=SPAR learning runs supervisor (cloud/supervisor.py)
After=network-online.target
Wants=network-online.target
ConditionPathExists=/srv/spar/repo/.venv/bin/python

[Service]
User=spar
WorkingDirectory=/srv/spar/repo
Environment=PATH=/srv/spar/.local/bin:/snap/bin:/usr/local/bin:/usr/bin:/bin
Environment=PYTHONUNBUFFERED=1
ExecStart=/srv/spar/repo/.venv/bin/python -m cloud.supervisor run /srv/spar/repo/cloud/config.yaml
Restart=on-failure
RestartSec=30
# SIGTERM to the supervisor only: it pauses every run (up to stop_grace_s, 300 s), then copies the records to the
# bucket, before anything is killed
KillMode=mixed
TimeoutStopSec=900

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload
systemctl enable spar-supervisor
if [ -x /srv/spar/repo/.venv/bin/python ]; then systemctl start spar-supervisor; fi
