# Guided Practice: Documents, Anchors And Merge Keys

This is a playground, not a lab. Nothing is graded. Use it to follow the commands on the module pages.

## Starting state

The virtual machine runs Ubuntu 24.04 with `jq` 1.8.2, `yq` 4.54.3, `yamllint` 1.38.0 and Python 3.12 with ruamel.yaml and PyYAML. You are logged in as the user `student`. Your home folder holds one folder, `probe`, with these files:

- `stations.yaml`, two documents in one file;
- `anchors.yaml`, a mapping and a scalar reused with aliases;
- `merge.yaml`, `many.yaml` and `big.yaml`, merge keys with one, two and overridden mappings;
- `cross.yaml`, an alias that points into another document.

The terminal starts in another folder, so move into `probe` first:

```sh
cd ~/probe
```

## Things to try

1. Print each station with `yq .station stations.yaml`, then collect both with `yq ea '[.]' -o json stations.yaml`.
2. Expand `anchors.yaml` with `yq 'explode(.)'` and change `.base.image` to see the alias follow.
3. Expand `merge.yaml` and `big.yaml` with `yq --yaml-fix-merge-anchor-to-spec 'explode(.)'` and find which keys came from the merge.
4. Read `cross.yaml` with `yq`, then with Python: `/opt/yaml-tools/bin/python3 -c 'import yaml, sys; print(list(yaml.safe_load_all(open(sys.argv[1]))))' cross.yaml`.
5. Swap the order of `<<: [*restart, *logs]` in `many.yaml`, give both mappings the same key, and see which one wins.

## Clean up

Nothing here touches anything outside the `probe` folder. To start over, end the playground and start it again. The playground is removed when you finish the module.
