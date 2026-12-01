# Merge Keys

An alias reuses a whole node. Often you want most of a mapping, plus a few keys of your own, or with one value changed. The **merge key**, `<<`, does that: it copies the keys of one or more anchored mappings into the current mapping, and keys written in the mapping itself win.

The merge key comes from YAML 1.1 and is not part of the YAML 1.2 core schema, but `yq`, ruamel.yaml, PyYAML and the Go library behind Kubernetes all support it.

## Merge shared settings

Print the example:

```sh
cd ~/probe
cat merge.yaml
```

```text
x-defaults: &defaults
  restart: always
  logging: json-file
probe:
  <<: *defaults
  image: probe:1.4
relay:
  <<: *defaults
  restart: on-failure
  image: relay:2.0
```

`x-defaults` holds the shared settings under the anchor `&defaults`. The `x-` prefix is a common way to mark a key that only exists to be reused. Both services merge it with `<<: *defaults` and add their own `image`. `relay` also sets its own `restart`.

Expand the file to see what a program gets:

```sh
yq --yaml-fix-merge-anchor-to-spec 'explode(.)' merge.yaml
```

```text
x-defaults:
  restart: always
  logging: json-file
probe:
  restart: always
  logging: json-file
  image: probe:1.4
relay:
  logging: json-file
  restart: on-failure
  image: relay:2.0
```

`probe` got both shared keys. `relay` got `logging`, but its own `restart: on-failure` won over the merged `restart: always`. Keys written in the mapping always win over merged keys, wherever the `<<` line stands.

### About the yq warning

Without `--yaml-fix-merge-anchor-to-spec`, `yq` 4.54 prints a warning on every file that uses `<<`:

```text
time=2026-12-01T12:18:32.089Z level=WARN msg="--yaml-fix-merge-anchor-to-spec is false; causing merge anchors to override the existing values which isn't to the yaml spec. This flag will default to true in late 2025."
```

The flag makes `yq` follow the YAML merge rules exactly, so this course always passes it when a file uses `<<`. On the files here, the result is the same with or without it.

## Merge several mappings

`<<` also takes a list of aliases:

```sh
cat many.yaml
yq --yaml-fix-merge-anchor-to-spec 'explode(.)' many.yaml
```

```text
x-restart: &restart
  restart: always
x-logs: &logs
  logging: json-file
scout:
  <<: [*restart, *logs]
  image: scout:0.9
x-restart:
  restart: always
x-logs:
  logging: json-file
scout:
  restart: always
  logging: json-file
  image: scout:0.9
```

When two merged mappings have the same key, the first one in the list wins.

## Override one value of a shared block

A merge works at any depth. To reuse a mapping and change one key of it, merge it and write the key again:

```yaml
limits: &limits
  cpu: 250m
  memory: 256Mi
big:
  <<: *limits
  memory: 512Mi
```

`big` resolves to `cpu: 250m` and `memory: 512Mi`. Only the keys at the merged level are combined: a nested mapping under a merged key is replaced as a whole, never merged key by key.

## Check that nothing changed

Removing repetition must not change the data. Keep a copy of the file before you start, then compare both with the keys sorted, so that the order of keys does not matter. Sorting is needed because merged keys come first in the expanded output:

```sh
diff <(yq 'sort_keys(..)' before.yaml) <(yq --yaml-fix-merge-anchor-to-spec 'explode(.) | sort_keys(..)' after.yaml)
```

`diff` prints nothing when both files hold the same data. The lab uses this check.

## Why this matters for Cloud Native

Docker Compose files use `x-` keys and `<<: *defaults` to share settings between services, and CI pipelines do the same for jobs. Kubernetes reads merge keys too, but tools such as Helm or Kustomize are the usual way to share settings between manifests, and the cluster stores only the resolved data.

You now know how to merge one or several anchored mappings, how local keys override merged ones, and how to check that a refactored file still holds the same data.

## Common pitfalls

> [!WARNING]
> - A merge combines only the top level of the mapping. A nested mapping such as `logging` is replaced whole when you write it again.
> - With `<<: [*a, *b]`, the first mapping wins on a shared key.
> - `<<` needs a mapping. Merging a scalar or a list is an error.
> - Some tools follow only YAML 1.2 and treat `<<` as a plain key. Check the tool before you rely on merges.
