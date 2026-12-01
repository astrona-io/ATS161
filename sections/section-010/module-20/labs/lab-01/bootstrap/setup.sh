#!/usr/bin/env bash
# Runs inside the lab VM from /opt/astrona-lab, as the astrona user.
# Installs the pinned YAML tools and builds the starting state as student.
set -euo pipefail
lab="ats-161-lab-010-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
install_yaml_tools
workspace=/home/student/probe-161-010-02-01
sudo rm -rf "$workspace"
student_file "$workspace/settings.yaml" <<'FILE'
# Settings of the scout probe
probe: scout
retries: 3
country: NO
version: 1.10
access_code: 0123
window: 12:30
debug: "false"
FILE
student_file "$workspace/compare.py" 755 <<'FILE'
#!/opt/yaml-tools/bin/python3
"""Print every top-level value of a YAML file as YAML 1.2 and YAML 1.1 read it."""
import sys
import yaml
from ruamel.yaml import YAML

text = open(sys.argv[1], encoding='utf-8').read()
new = YAML(typ='safe', pure=True).load(text)
old = yaml.safe_load(text)
print(f"{'key':<12} {'YAML 1.2 (ruamel.yaml)':<26} YAML 1.1 (PyYAML)")
for key in new:
    print(f"{key:<12} {new[key]!r:<26} {old[key]!r}")
FILE
