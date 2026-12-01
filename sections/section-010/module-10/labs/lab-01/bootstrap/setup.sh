#!/usr/bin/env bash
# Runs inside the lab VM from /opt/astrona-lab, as the astrona user.
# Installs the pinned YAML tools and builds the starting state as student.
set -euo pipefail
lab="ats-161-lab-010-01-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
install_yaml_tools
workspace=/home/student/fleet-161-010-01-01
sudo rm -rf "$workspace"
# An example of the house style: the outpost station, written by a colleague.
student_file "$workspace/outpost.yaml" <<'FILE'
# The outpost station
station: outpost
region: north
dock:
  bays: 2
  shielded: false
crew:
  - name: Lena Park
    role: medic
    shifts:
      - early
FILE
