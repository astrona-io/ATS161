#!/usr/bin/env bash
# Checks that the example files and the YAML tools are in place. Grades nothing.
set -euo pipefail
sudo test -e /home/student/probe/block.yaml
sudo test -e /home/student/probe/chomp.yaml
sudo test -e /home/student/probe/indent.yaml
sudo test -e /home/student/probe/comments.yaml
command -v jq yq >/dev/null
