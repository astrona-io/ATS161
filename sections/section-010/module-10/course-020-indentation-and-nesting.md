# Indentation And Nesting

A flat mapping is not enough for most settings. The antenna of a station has its own band and its own power settings, and the power settings have their own values. YAML puts a mapping under a key by **indentation**: the spaces at the start of a line. There are no brackets, so the spaces carry the whole structure.

This page reads a nested file, shows how the parser decides where a value belongs, and finds the three most common indentation mistakes.

## A mapping inside a mapping

Print the station settings:

```sh
cd ~/probe
cat station.yaml
```

```text
# The outpost station and its antenna
name: outpost
region: north
antenna:
  band: x
  power:
    watts: 40
    backup: true
```

`antenna:` has no value on its line. The lines below it start two spaces further in, so they form a mapping that is the value of `antenna`. Inside it, `power:` does the same again, one level deeper. The picture shows the tree.

![Diagram: station.yaml as a tree. The top mapping has name, region and antenna. antenna holds band and power, and power holds watts and backup.](images/station-tree.svg)

The rules:

- **Children start further in than their parent.** Two spaces per level is the common choice, and many projects use it.
- **Siblings line up.** All keys of one mapping start in the same column. `band` and `power` are siblings, so they both start in column 3.
- **A key with children has no value on its own line.** `antenna:` ends right after the colon.
- **Spaces only.** YAML forbids tab characters for indentation.

## Read a nested value

A `yq` path walks down the tree one key at a time, with a dot before each key:

```sh
yq .antenna.power.watts station.yaml
```

```text
40
```

Stop the path higher up to get a whole mapping:

```sh
yq .antenna station.yaml
```

```text
band: x
power:
  watts: 40
  backup: true
```

To see the tree with its brackets, print it as JSON:

```sh
yq -o json station.yaml
```

```text
{
  "name": "outpost",
  "region": "north",
  "antenna": {
    "band": "x",
    "power": {
      "watts": 40,
      "backup": true
    }
  }
}
```

Each indented block became a pair of curly brackets. When you are not sure which key a value belongs to, this view answers it.

## Three indentation mistakes

### A line one space too far

In `indent.yaml`, `power` has three spaces, one more than its sibling `band`:

```sh
cat indent.yaml
yq indent.yaml
```

```text
name: outpost
antenna:
  band: x
   power: 40
Error: bad file 'indent.yaml': go-yaml load error in scanner at L4.C9: mapping values are not allowed in this context
```

The parser read `x power` as the value of `band`, continued on the next line, and then found a second colon where no key can start. The message looks unrelated to spaces, but line 4 is the line with the wrong indentation. When an error says "mapping values are not allowed", count the spaces on that line and the line above.

### A tab character

`tabs.yaml` indents `band` with a tab:

```sh
yq tabs.yaml
```

```text
Error: bad file 'tabs.yaml': go-yaml load error in scanner (while scanning for the next token) at L3.C1: found character that cannot start any token
```

A tab cannot start any part of YAML. Most editors can insert spaces when you press Tab. In `nano`, the option `--tabstospaces` (short `-E`) does that.

### A child that is not indented

The worst mistake gives no error at all. In `flat.yaml`, `band` should belong to `antenna`, but it starts in column 1:

```sh
cat flat.yaml
yq -o json flat.yaml
```

```text
antenna:
band: x
{
  "antenna": null,
  "band": "x"
}
```

The file is valid YAML, but it means something else: `antenna` has no value, and `band` is a second top-level key. A program that looks for `antenna.band` finds nothing. Print a file as JSON whenever the structure matters, and check that every value sits where you expect.

To fix any of these files, open it with `nano`, correct the spaces and run `yq` again.

## Why this matters for cloud native

A Kubernetes Deployment nests a Pod template inside its `spec`, and the containers inside that template's own `spec`: often six or seven levels deep. A container field indented at the wrong level ends up somewhere else, and `kubectl` reports an unknown field or, worse, accepts a manifest that does not do what you meant.

You now know how indentation builds the tree, how to read a value at any depth, and how to find the three common indentation mistakes.

## Common pitfalls

> [!WARNING]
> - Sibling keys must start in the same column. One extra space breaks the file or changes the tree.
> - Tabs are never allowed for indentation. Set your editor to insert spaces.
> - A child key that is not indented becomes a top-level key, with no error. Check the structure with `yq -o json`.
> - The line in an error message is where the parser gave up. Look at that line and the one above it.
