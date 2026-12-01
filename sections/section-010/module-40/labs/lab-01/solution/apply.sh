#!/usr/bin/env bash
# The reference solution. Runs inside the lab VM from /opt/astrona-lab, as
# the astrona user; every command the learner types runs as student.
set -euo pipefail
lab="ats-161-lab-010-04-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
workspace=/home/student/deploy-161-010-04-01
student_file "$workspace/services.yaml" <<'FILE'
# Services of the scout probe
x-defaults: &defaults
  restart: always
  logging:
    driver: json-file
    max-size: 10m
services:
  probe:
    <<: *defaults
    image: probe:1.4
    limits: &limits
      cpu: 250m
      memory: 256Mi
  relay:
    <<: *defaults
    image: relay:2.0
    limits: *limits
  scout:
    <<: *defaults
    image: scout:0.9
    limits:
      <<: *limits
      memory: 512Mi
FILE
