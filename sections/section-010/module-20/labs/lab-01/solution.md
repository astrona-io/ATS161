# Fix Five Type Bugs In A Settings File — Solution

You solve this lab by changing five lines of one file in `nano`. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing.

## Step 1: compare the two parsers

Move into the lab folder, print the file and read it with both parsers:

```sh
cd ~/probe-161-010-02-01
cat settings.yaml
./compare.py settings.yaml
```

```text
# Settings of the scout probe
probe: scout
retries: 3
country: NO
version: 1.10
access_code: 0123
window: 12:30
debug: "false"
key          YAML 1.2 (ruamel.yaml)     YAML 1.1 (PyYAML)
probe        'scout'                    'scout'
retries      3                          3
country      'NO'                       False
version      1.1                        1.1
access_code  123                        83
window       '12:30'                    750
debug        'false'                    'false'
```

Python prints a string in single quotes. Five rows are wrong:

- `country` is a boolean for YAML 1.1, because `NO` is one of its boolean words.
- `version` is the float 1.1 in both: a number has no trailing zero.
- `access_code` is 123 in YAML 1.2 and the octal number 83 in YAML 1.1.
- `window` is 750 in YAML 1.1, read as 12×60 + 30.
- `debug` is the text `false` in both, because of the quotes.

## Step 2: quote the four strings (checks `country-string`, `version-string`, `code-string`, `window-string`)

Open the file:

```sh
nano settings.yaml
```

Put double quotes around the four values that must stay text:

```yaml
country: "NO"
version: "1.10"
access_code: "0123"
window: "12:30"
```

Single quotes work as well.

## Step 3: unquote the boolean (check `debug-boolean`)

Remove the quotes around `false`:

```yaml
debug: false
```

Save with Ctrl+O and Enter, and leave `nano` with Ctrl+X.

## Step 4: compare again

```sh
./compare.py settings.yaml
```

```text
key          YAML 1.2 (ruamel.yaml)     YAML 1.1 (PyYAML)
probe        'scout'                    'scout'
retries      3                          3
country      'NO'                       'NO'
version      '1.10'                     '1.10'
access_code  '0123'                     '0123'
window       '12:30'                    '12:30'
debug        False                      False
```

Both columns agree, and every value has the type in the task. `yq` shows the same types:

```sh
yq -o json settings.yaml
```

```text
{
  "probe": "scout",
  "retries": 3,
  "country": "NO",
  "version": "1.10",
  "access_code": "0123",
  "window": "12:30",
  "debug": false
}
```

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it with Ctrl+C and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

To start over, run `astrona reset` to rebuild the lab.

## Common pitfalls

> [!WARNING]
> - `yq` alone hides two bugs: it follows YAML 1.2, where `NO` and `12:30` are already strings. Use `compare.py` to see the YAML 1.1 column.
> - `access_code: 0o123` is a number in YAML 1.2 and text in YAML 1.1. Quote the value instead.
> - `debug: False` and `debug: FALSE` are booleans too, but write `false`, the form every parser and linter expects.
> - Changing `retries: 3` to `"3"` breaks the check that keeps the other keys.
