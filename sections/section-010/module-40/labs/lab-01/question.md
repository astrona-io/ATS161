# Remove Repeated Blocks With Anchors

`~/deploy-161-010-04-01/services.yaml` describes three services of the scout probe: `probe`, `relay` and `scout`. All three repeat the same `restart` and `logging` settings and almost the same `limits`. Every change has to be made three times.

Rewrite `services.yaml` so that:

1. A top-level key `x-defaults`, with the anchor `&defaults`, holds `restart` and `logging`, and each service merges it with `<<: *defaults`.
2. The `limits` of `probe` carry the anchor `&limits`. `relay` reuses them, and `scout` reuses them with its own `memory: 512Mi`.
3. `restart`, `json-file`, `cpu: 250m` and `memory: 256Mi` each appear once in the file.

You are done when `astrona submit --watch` shows every check passing.

Constraints:

- After the aliases and merge keys are resolved, every service must hold exactly the settings it has now, for YAML 1.2 and YAML 1.1 parsers.
- The top level holds only `x-defaults` and `services`.
