# Anchors And Aliases

When the same block appears twice in a file, a change has to be made twice, and sooner or later someone forgets one copy. YAML lets you write the block once and refer to it. An **anchor**, `&name`, gives a node a name. An **alias**, `*name`, stands for that node anywhere later in the same document.

## Name a node and reuse it

Print the example:

```sh
cd ~/probe
cat anchors.yaml
```

```text
base: &base
  image: probe:1.4
  restart: always
copy: *base
size: &size 3
replicas: *size
```

`&base` names the mapping under `base`. `*base` under `copy` stands for that same mapping. Anchors work on any node: `&size` names the scalar 3.

A program never sees anchors or aliases, only the data they stand for:

```sh
yq -o json anchors.yaml
```

```text
{
  "base": {
    "image": "probe:1.4",
    "restart": "always"
  },
  "copy": {
    "image": "probe:1.4",
    "restart": "always"
  },
  "size": 3,
  "replicas": 3
}
```

## Expand the aliases

`yq` keeps the anchors and aliases when it prints YAML. `explode(.)` replaces every alias with a copy of its node, which shows the YAML a reader without anchor support would need:

```sh
yq 'explode(.)' anchors.yaml
```

```text
base:
  image: probe:1.4
  restart: always
copy:
  image: probe:1.4
  restart: always
size: 3
replicas: 3
```

## One node, two places

An alias is not a copy made when the file is written: it is the same node. Change the anchored value, and every alias follows:

```sh
yq '.base.image = "probe:1.5" | .copy.image' anchors.yaml
```

```text
probe:1.5
```

That is the point of anchors: change the shared block in one place.

## The rules

- **The anchor comes first.** An alias can only point back to an anchor above it. `copy: *base` before `base: &base` fails with `unknown anchor 'base' referenced`.
- **Anchors stay in their document.** An alias in the second document cannot see an anchor in the first. ruamel.yaml and PyYAML stop with `found undefined alias`. `yq` accepts it, so do not use `yq` to check this rule.
- **A value that starts with `*` or `&` is syntax.** Quote text that starts with these characters, such as `"*important*"`.
- **An alias replaces the whole node.** You cannot change one key of `*base` with an alias alone; the next page shows the merge key, which can.

## Why this matters for Cloud Native

Docker Compose files, CI pipelines and some Kubernetes tools use anchors to share settings between services or jobs. Kubernetes itself resolves anchors when it reads a manifest, but `kubectl get -o yaml` prints the resolved data, so the anchors exist only in your source file. Some tools and linters forbid anchors: check before you use them in files others read.

You now know how to name a node with `&`, reuse it with `*`, expand the aliases with `explode`, and where an anchor is visible.

## Common pitfalls

> [!WARNING]
> - An alias must come after its anchor, in the same document.
> - `yq` accepts aliases across documents; most parsers reject them.
> - An alias stands for the whole node. Changing the anchored node changes every alias.
> - `name: *text*` is an alias, not a string. Quote values that start with `*` or `&`.
