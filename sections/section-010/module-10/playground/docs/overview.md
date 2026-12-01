# Guided Practice: Mappings, Indentation And Lists

This is a playground, not a lab. Nothing is graded. Use it to follow the commands on the module pages.

## Starting state

The virtual machine runs Ubuntu 24.04 with `jq` 1.8.2, `yq` 4.54.3, `yamllint` 1.38.0 and Python 3.12. You are logged in as the user `student`. Your home folder holds one folder, `probe`, with these files:

- `station.yaml`, the outpost station with a nested antenna mapping;
- `crew.yaml`, a list of shifts and a list of crew members;
- `colon.yaml`, `twice.yaml`, `indent.yaml`, `tabs.yaml`, `flat.yaml` and `crewbad.yaml`, small files that each hold one mistake.

The terminal starts in another folder, so move into `probe` first:

```sh
cd ~/probe
```

## Things to try

1. Read values at every depth: `yq .antenna.power.watts station.yaml`, `yq '.crew[0].skills[1]' crew.yaml` and `yq '.crew[].name' crew.yaml`.
2. Print `station.yaml` as JSON with `yq -o json` and match each indented block to its curly brackets.
3. Run `yq` on each broken file, read the line in the error, and fix the file in `nano`.
4. Run `yamllint twice.yaml` and find the duplicate key.
5. Add a third crew member to `crew.yaml` and count the crew with `yq '.crew | length' crew.yaml`.

## Clean up

Nothing here touches anything outside the `probe` folder. To start over, end the playground and start it again. The playground is removed when you finish the module.
