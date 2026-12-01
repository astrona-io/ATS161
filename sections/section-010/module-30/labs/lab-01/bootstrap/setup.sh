#!/usr/bin/env bash
# Runs inside the lab VM from /opt/astrona-lab, as the astrona user.
# Installs the pinned YAML tools and builds the starting state as student.
set -euo pipefail
lab="ats-161-lab-010-03-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
install_yaml_tools
workspace=/home/student/relay-161-010-03-01
sudo rm -rf "$workspace"
student_file "$workspace/check.sh" 755 <<'FILE'
#!/usr/bin/env bash
# Check the link to the relay before the upload starts
set -euo pipefail
if ! ping -c 1 relay.local >/dev/null; then
  echo "relay is down: retry in 30s"
  exit 1
fi
echo "link ok"
FILE
student_file "$workspace/job.yaml" <<'FILE'
# Nightly link check
name: link-check
schedule: "0 2 * * *"
description: Checks the link between the scout probe and the relay station before the nightly upload starts.
script: ""
FILE
