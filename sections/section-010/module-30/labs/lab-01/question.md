# Embed A Script In A Job File

The nightly link check of the scout probe runs the script in `~/relay-161-010-03-01/check.sh`. The job runner only reads `job.yaml` in the same folder, so the script must be part of that file.

Change `job.yaml` so that:

1. `script` holds exactly the text of `check.sh`: every line, every character, and one line break at the end.
2. The line right above `script:` is the comment `# Source: check.sh`.
3. `description` is written as a folded block and still reads as the same one-line sentence, with no line break at the end.
4. No line of `job.yaml` is longer than 60 characters.

You are done when `astrona submit --watch` shows every check passing.

Constraints:

- Keep `name` and `schedule` as they are, and add no other keys.
- Do not change `check.sh`.
