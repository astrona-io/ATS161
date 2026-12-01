# Guided Practice: Scalars, Quotes And YAML 1.1 Traps

This is a playground, not a lab. Nothing is graded. Use it to follow the commands on the module pages.

## Starting state

The virtual machine runs Ubuntu 24.04 with `jq` 1.8.2, `yq` 4.54.3, `yamllint` 1.38.0 and Python 3.12 with ruamel.yaml (YAML 1.2) and PyYAML (YAML 1.1). You are logged in as the user `student`. Your home folder holds one folder, `probe`, with these files:

- `types.yaml` and `more.yaml`, one value of each scalar type;
- `quotes.yaml`, `hash.yaml` and `star.yaml`, quoting examples and two values that need quotes;
- `traps.yaml`, settings that YAML 1.1 parsers read differently;
- `compare.py`, a script that prints each top-level value as both parsers read it.

The terminal starts in another folder, so move into `probe` first:

```sh
cd ~/probe
```

## Things to try

1. Print the tag of every value: `yq '. | to_entries | .[] | .key + ": " + (.value | tag)' types.yaml`.
2. Print `quotes.yaml` as JSON and compare each string with the way it is written.
3. Run `./compare.py traps.yaml`, then quote the values in `traps.yaml` until both columns agree.
4. Add `answer: on` and `code: 007` to a file and predict both columns before you run `compare.py`.
5. Run `yq star.yaml`, read the error, and fix the file with quotes.

## Clean up

Nothing here touches anything outside the `probe` folder. To start over, end the playground and start it again. The playground is removed when you finish the module.
