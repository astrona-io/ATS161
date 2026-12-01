#!/usr/bin/env bash
# Checks that the example files and the YAML tools are in place. Grades nothing.
set -euo pipefail
sudo test -e /home/student/probe/types.yaml
sudo test -e /home/student/probe/traps.yaml
sudo test -e /home/student/probe/quotes.yaml
sudo test -e /home/student/probe/compare.py
command -v jq yq >/dev/null
