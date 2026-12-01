# YAML 1.1 Traps

YAML has two versions in wide use. **YAML 1.2**, from 2009, is the current one and is what this course teaches. **YAML 1.1**, from 2005, had a much longer list of patterns for booleans and numbers. Many tools still read files with YAML 1.1 rules, so the same file can mean two different things depending on the program that reads it.

This page puts the two versions side by side on one file and shows the values that change.

## Two parsers, one file

The playground has two Python YAML libraries. **ruamel.yaml** follows YAML 1.2. **PyYAML** follows YAML 1.1 and is the library behind many Python tools, Ansible among them. The script `compare.py` reads a file with both and prints each value as Python sees it:

```sh
cd ~/probe
cat compare.py
```

```text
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
```

Now look at a settings file that seems harmless:

```sh
cat traps.yaml
./compare.py traps.yaml
```

```text
# Settings that look right but hide type traps
country: NO
answer: yes
version: 1.10
mode: 0755
window: 12:30
key          YAML 1.2 (ruamel.yaml)     YAML 1.1 (PyYAML)
country      'NO'                       False
answer       'yes'                      True
version      1.1                        1.1
mode         755                        493
window       '12:30'                    750
```

Every line is a trap. The sections below explain each one.

## The Norway problem: yes, no, on, off

YAML 1.1 reads 22 words as booleans: `y`, `Y`, `yes`, `Yes`, `YES`, `n`, `N`, `no`, `No`, `NO`, `true`, `True`, `TRUE`, `false`, `False`, `FALSE`, `on`, `On`, `ON`, `off`, `Off` and `OFF`. The country code of Norway, `NO`, is one of them, so a list of countries loses Norway and gains `false`. This is known as the **Norway problem**.

YAML 1.2 keeps only `true` and `false` in their three spellings, so `NO` and `yes` are strings there. Not every YAML 1.1 parser follows the list exactly: PyYAML, for example, reads `y` and `n` as strings. Do not rely on any of it:

- write booleans as `true` or `false`;
- quote any text that is one of the words above: `country: "NO"`, `answer: "yes"`.

## Numbers that change: 1.10 and 0755

`version: 1.10` is a float in both versions, and a float has no trailing zeros: the program gets 1.1, and version 1.10 becomes version 1.1. `yq` keeps the original text when it prints, which hides the problem, but any program that reads the value as a number sees 1.1. Quote version numbers: `version: "1.10"`.

A leading zero means **octal**, a number in base 8, in YAML 1.1. `0755` is 7×64 + 5×8 + 5 = 493 there. YAML 1.2 writes octal as `0o755`, and a plain `0755` is the decimal number 755. Neither may be what you meant:

- for a file mode, write the form the program documents, often a quoted string such as `"0755"`;
- for a code with leading zeros, such as `0123`, quote it so every digit stays.

## Sexagesimal: 12:30

YAML 1.1 reads numbers separated by colons as **sexagesimal**, base 60, as on a clock. `12:30` is 12×60 + 30 = 750. YAML 1.2 dropped this rule, so `12:30` is a string. Quote times and anything with colons between digits: `window: "12:30"`.

## Quotes go the other way too

A string in quotes stays a string under both versions. That is the fix for the traps above, but it is also a bug when a program wants another type. `debug: "false"` is the text `false`, and many programs treat any non-empty text as true. Leave quotes off booleans and numbers that must stay booleans and numbers.

## Which tools use which rules

- `yq` 4 follows YAML 1.2, so it shows `NO`, `yes` and `12:30` as strings.
- PyYAML, and the Python tools built on it, use YAML 1.1.
- Kubernetes reads manifests with the Go library `sigs.k8s.io/yaml`, which keeps the YAML 1.1 booleans: `yes`, `no`, `on` and `off` are booleans in a Kubernetes manifest.

You rarely know which parser reads your file, so write values that every parser reads the same way. The check is easy: run `compare.py` on your file and make sure both columns agree.

## Why this matters for Cloud Native

A ConfigMap with `country: NO` or `enabled: on` in its `data` fails, because Kubernetes reads a boolean where it needs a string. An Ansible variable file is read by PyYAML, which turns `12:30` into 750 and `0755` into 493 without an error. The fix is always the same: quote text and write booleans as `true` and `false`.

You now know why `NO`, `1.10`, `0755` and `12:30` change type or value between YAML versions, and how to write them so every parser agrees.

## Common pitfalls

> [!WARNING]
> - `NO`, `yes`, `on` and `off` are booleans for YAML 1.1 parsers. Quote them when you mean text.
> - `1.10` loses its zero as a number. Quote versions.
> - `0755` is 493 in YAML 1.1 and 755 in YAML 1.2. Quote numbers with leading zeros.
> - `12:30` is 750 in YAML 1.1. Quote times.
> - `"false"` in quotes is text, not a boolean.
