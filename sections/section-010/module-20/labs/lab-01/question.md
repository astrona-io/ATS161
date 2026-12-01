# Fix Five Type Bugs In A Settings File

The scout probe reads `~/probe-161-010-02-01/settings.yaml`. Part of the team reads it with a YAML 1.2 parser and part with a YAML 1.1 parser, and the two get different values. Five keys hold the wrong type or a value that changes between parsers.

Fix `settings.yaml` so that both YAML 1.2 and YAML 1.1 parsers read:

| Key | Value | Type |
| --- | --- | --- |
| `country` | `NO` | string |
| `version` | `1.10` | string |
| `access_code` | `0123` | string |
| `window` | `12:30` | string |
| `debug` | `false` | boolean |

`compare.py settings.yaml` in the same folder prints every value as both parsers read it.

You are done when `astrona submit --watch` shows every check passing.

Constraints:

- Keep `probe: scout` and `retries: 3`, and add or remove no keys.
- Keep one document in the file.
