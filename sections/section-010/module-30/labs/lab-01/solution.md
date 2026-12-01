# Embed A Script In A Job File — Solution

You solve this lab by rewriting two keys of `job.yaml` in `nano`. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing.

## Step 1: look at both files

Move into the lab folder and print the files:

```sh
cd ~/relay-161-010-03-01
cat job.yaml
cat check.sh
```

```text
# Nightly link check
name: link-check
schedule: "0 2 * * *"
description: Checks the link between the scout probe and the relay station before the nightly upload starts.
script: ""
#!/usr/bin/env bash
# Check the link to the relay before the upload starts
set -euo pipefail
if ! ping -c 1 relay.local >/dev/null; then
  echo "relay is down: retry in 30s"
  exit 1
fi
echo "link ok"
```

The script has `#`, `:` and quotes, which a literal block keeps as text. The description line is too long.

## Step 2: embed the script (check `script-exact`)

Open the file:

```sh
nano job.yaml
```

Replace `script: ""` with a literal block, and indent every line of the script by two spaces:

```yaml
script: |
  #!/usr/bin/env bash
  # Check the link to the relay before the upload starts
  set -euo pipefail
  if ! ping -c 1 relay.local >/dev/null; then
    echo "relay is down: retry in 30s"
    exit 1
  fi
  echo "link ok"
```

`|` keeps every line break and ends the string with one line break, like the file. The `#` lines inside the block are part of the script, not YAML comments.

## Step 3: add the comment (check `comment-placed`)

Add the comment on its own line right above `script: |`, in column 1:

```yaml
# Source: check.sh
script: |
```

## Step 4: fold the description (check `description-folded`)

Replace the description line with a folded block that strips the final line break:

```yaml
description: >-
  Checks the link between the scout probe and the relay
  station before the nightly upload starts.
```

`>` joins the two lines with a space, and `-` removes the line break at the end. Save with Ctrl+O and Enter, and leave `nano` with Ctrl+X.

## Step 5: check the result

Compare the script with the file. `load_str` reads a file as one string:

```sh
yq '.script == load_str("check.sh")' job.yaml
```

```text
true
```

Print the description as JSON, where a line break would show as `\n`:

```sh
yq -o json .description job.yaml
```

```text
"Checks the link between the scout probe and the relay station before the nightly upload starts."
```

List the lines longer than 60 characters. The command prints nothing when there are none:

```sh
awk 'length > 60' job.yaml
```

## Step 6: submit

When `astrona submit --watch` shows every check passing, stop it with Ctrl+C and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

To start over, run `astrona reset` to rebuild the lab.

## Common pitfalls

> [!WARNING]
> - `script: |-` drops the last line break, so the script no longer matches the file. Use `|`.
> - `script: >` joins the script into a few long lines. Use `|`.
> - `description: >` keeps a line break at the end. Use `>-`.
> - A comment inside the block is part of the script. `# Source: check.sh` goes above `script:`, in column 1.
