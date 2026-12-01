#!/usr/bin/env bash
# Checks that the example files and the YAML tools are in place. Grades nothing.
set -euo pipefail
sudo test -e /home/student/probe/station.yaml
sudo test -e /home/student/probe/crew.yaml
sudo test -e /home/student/probe/colon.yaml
sudo test -e /home/student/probe/twice.yaml
command -v jq yq >/dev/null
