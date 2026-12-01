#!/usr/bin/env bash
# Checks that the example files and the YAML tools are in place. Grades nothing.
set -euo pipefail
sudo test -e /home/student/probe/stations.yaml
sudo test -e /home/student/probe/anchors.yaml
sudo test -e /home/student/probe/merge.yaml
sudo test -e /home/student/probe/many.yaml
command -v jq yq >/dev/null
