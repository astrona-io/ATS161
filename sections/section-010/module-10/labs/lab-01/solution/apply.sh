#!/usr/bin/env bash
# The reference solution. Runs inside the lab VM from /opt/astrona-lab, as
# the astrona user; every command the learner types runs as student.
set -euo pipefail
lab="ats-161-lab-010-01-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
workspace=/home/student/fleet-161-010-01-01
student_file "$workspace/bridge.yaml" <<'FILE'
# The bridge station
station: bridge
region: south
dock:
  bays: 3
  shielded: true
crew:
  - name: Nova Reyes
    role: pilot
    shifts:
      - early
      - late
  - name: Kai Okafor
    role: engineer
    shifts:
      - night
FILE
