---
title: Common Mistakes
order: 1
summary: The mistakes that keep a check red in this lab, and how to fix each one.
---

# Common Mistakes

Each mistake below keeps one check red. Fix `job.yaml` in `nano` and the check turns green on the next run of `astrona submit --watch`.

## job.yaml is not valid YAML

Every check reads the file first. A script line indented less than the first one ends the block and breaks the file. Indent every line of the script by the same two spaces, and keep the extra spaces of the lines inside `if`.

## The script differs from check.sh

`yq '.script == load_str("check.sh")' job.yaml` prints `false` when one character differs. The usual causes are `|-` or `|+` instead of `|`, a folded `>` block, a missing line, or a line indented by two spaces too few or too many.

## The description has a line break

`description: >` and `description: |` both end with a line break, and `|` also keeps the break between the two lines. Write `>-`. Print the value with `yq -o json .description job.yaml` to see every `\n`.

## A line is too long

`awk 'length > 60' job.yaml` prints every line longer than 60 characters. Split the description over more lines.

## The comment is in the wrong place

The comment must be the line right above `script:`, not inside the block, not after `script: |` and not with a blank line between them.

## name or schedule changed

Every check also reads `name` and `schedule`. They must stay `link-check` and `0 2 * * *`, and the file must hold no keys other than `name`, `schedule`, `description` and `script`.
