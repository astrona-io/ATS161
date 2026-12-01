#!/usr/bin/env bash
# Runs inside the lab VM from /opt/astrona-lab, as the astrona user.
# Installs the pinned YAML tools and builds the starting state as student.
set -euo pipefail
lab="ats-161-lab-010-04-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
install_yaml_tools
workspace=/home/student/deploy-161-010-04-01
sudo rm -rf "$workspace"
student_file "$workspace/services.yaml" <<'FILE'
# Services of the scout probe
services:
  probe:
    image: probe:1.4
    restart: always
    logging:
      driver: json-file
      max-size: 10m
    limits:
      cpu: 250m
      memory: 256Mi
  relay:
    image: relay:2.0
    restart: always
    logging:
      driver: json-file
      max-size: 10m
    limits:
      cpu: 250m
      memory: 256Mi
  scout:
    image: scout:0.9
    restart: always
    logging:
      driver: json-file
      max-size: 10m
    limits:
      cpu: 250m
      memory: 512Mi
FILE
