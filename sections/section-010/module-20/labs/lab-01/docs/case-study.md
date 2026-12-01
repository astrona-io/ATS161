# Starting Environment

The lab VM runs Ubuntu 24.04 with `nano`, jq 1.8.2, yq 4.54.3 and two Python YAML parsers. The folder `~/probe-161-010-02-01` holds two files:

- `settings.yaml`, the settings of the scout probe, with seven top-level keys;
- `compare.py`, a script that prints each top-level value as ruamel.yaml (YAML 1.2) and PyYAML (YAML 1.1) read it.

Five keys read differently from what the probe expects, under one parser or both.
