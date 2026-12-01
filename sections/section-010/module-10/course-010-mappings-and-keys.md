# Mappings And Keys

A program needs to find each setting by a name. A **mapping** gives every value a name: the **key**. YAML writes one pair per line, the key, a colon, a space and the value. This is the shape of the top of almost every YAML file.

This page writes a flat mapping, shows the rules a key must follow, and shows what happens when a key appears twice.

## One pair per line

Move into the `probe` folder and print the first lines of the station settings:

```sh
cd ~/probe
head -3 station.yaml
```

```text
# The outpost station and its antenna
name: outpost
region: north
```

`head -3` prints the first three lines of a file. The first line is a comment, and the next two lines are two pairs of the mapping. `name` and `region` are keys, and `outpost` and `north` are their values.

Read one value with `yq`. The path `.region` means "the value of the key `region` at the top of the file":

```sh
yq .region station.yaml
```

```text
north
```

Ask for a key the file does not have:

```sh
yq .missing station.yaml
```

```text
null
```

`yq` prints `null`, YAML's word for "no value". It does not print an error, so check the spelling of the key when you get `null` back.

## The rules for a key

- **A space after the colon.** `region: north` is a pair. `region:north` is not: YAML reads it as one piece of text, and the next line then breaks the file.
- **Keys are case-sensitive.** `Name` and `name` are two different keys.
- **Keys are usually plain words.** Most files use lowercase letters, digits, `-` and `_`, such as `max-size` or `retry_count`. A key can hold spaces, but then every tool and every person must type it exactly.
- **Order is kept, but it has no meaning.** A mapping is not a list. A parser keeps the order of the keys, so the file looks the same when a tool writes it back, but `name` first or `region` first is the same data.

The file `colon.yaml` breaks the first rule. Print it and read it with `yq`:

```sh
cat colon.yaml
yq colon.yaml
```

```text
name: outpost
region:north
Error: bad file 'colon.yaml': go-yaml load error in scanner (while scanning a simple key) at L2.C1-L3.C1: could not find expected ':'
```

The parser read `region:north` as a piece of text, then looked for a colon after it and found the end of the file. The error points at line 2, where the missing space is.

## Every key once

A key can appear only once in a mapping. The YAML specification says the keys of a mapping are unique, because a program asks for a value by its key and must get one answer. The file `twice.yaml` breaks the rule:

```sh
cat twice.yaml
```

```text
name: outpost
region: north
name: bridge
```

Ask `yq` for the name:

```sh
yq .name twice.yaml
```

```text
bridge
```

`yq` does not complain. It reads the file and the second `name` wins. Other tools pick the first value, and strict parsers stop with an error. That is the danger: a forgotten duplicate key is silent, and the program may run with a value you did not expect. A **linter**, a tool that checks a file for mistakes and bad style, catches it. `yamllint` is one, and a later course of this track teaches it in full:

```sh
yamllint twice.yaml
```

```text
twice.yaml
  1:1       warning  missing document start "---"  (document-start)
  3:1       error    duplication of key "name" in mapping  (key-duplicates)
```

The error on line 3 names the duplicate key. Ignore the warning for now; the module on multiple documents explains `---`.

## Why this matters for Cloud Native

A Kubernetes manifest starts with a flat mapping of four keys: `apiVersion`, `kind`, `metadata` and `spec`. A duplicate key in a manifest is a real risk: two `image:` keys in one container, for example, and only one of them reaches the cluster.

You now know how YAML writes a mapping, the rules every key follows, and why a duplicate key is dangerous.

## Common pitfalls

> [!WARNING]
> - `key:value` without a space is not a pair. Always write a space after the colon.
> - `Name` and `name` are different keys. Match the case the program expects.
> - `yq` prints `null` for a key that does not exist. Check the spelling first.
> - A duplicate key is not an error in `yq`; the last value wins. Check a file with `yamllint` to find duplicates.
