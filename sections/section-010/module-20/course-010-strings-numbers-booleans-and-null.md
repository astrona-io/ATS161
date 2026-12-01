# Strings, Numbers, Booleans And Null

A program that reads `port: 8080` wants a number it can open a network port with, not the text "8080". A program that reads `debug: false` wants a yes-or-no value, not a word. So a YAML parser does more than split keys from values: it gives every value a **type**. In YAML, the type is called a **tag**.

This page shows the types of YAML 1.2, the rules the parser uses to pick one, and how to see the tag `yq` chose.

## One value of each type

Move into the `probe` folder and print the example file:

```sh
cd ~/probe
cat types.yaml
```

```text
# One value of each type
name: probe
port: 8080
thrust: 0.75
debug: false
owner: null
backup: ~
```

None of the values has quotes. Ask `yq` for the tag of each one. The expression walks over every key and prints its name next to the tag of its value:

```sh
yq '. | to_entries | .[] | .key + ": " + (.value | tag)' types.yaml
```

```text
name: !!str
port: !!int
thrust: !!float
debug: !!bool
owner: !!null
backup: !!null
```

For a single value, `yq '.port | tag' types.yaml` is enough. The tags are:

- `!!str`, a **string**: text.
- `!!int`, an **integer**: a whole number.
- `!!float`, a **floating-point number**: a number with a decimal point or an exponent.
- `!!bool`, a **boolean**: true or false.
- `!!null`, **null**: no value.

## How YAML 1.2 picks a type

A value without quotes is called a **plain scalar**. YAML 1.2 checks it against a short list of patterns, called the **core schema**, and uses the first one that fits. Anything that fits none of them is a string.

| Type | Plain values that match |
| --- | --- |
| null | `null`, `Null`, `NULL`, `~`, or nothing at all after the colon |
| boolean | `true`, `True`, `TRUE`, `false`, `False`, `FALSE` |
| integer | `8080`, `-3`, `+12`, `0o17` (octal), `0x1F` (hexadecimal) |
| float | `0.75`, `1e3`, `.inf`, `-.inf`, `.nan` |
| string | everything else, such as `probe`, `yes`, `NO`, `12:30` |

Some things to notice:

- **Booleans are only true and false.** Words like `yes`, `no`, `on` and `off` are strings in YAML 1.2.
- **An empty value is null.** `owner:` with nothing after it means no value, not an empty string. Write `owner: ""` for an empty string.
- **The number keeps no formatting.** `1.10` and `1.1` are the same float, so the trailing zero is gone once a program reads it.

The file `more.yaml` holds a few of the rarer forms. A short script in the folder, `compare.py`, prints each value as a Python program sees it after reading the file. The YAML 1.2 column is the one that matters on this page; the next pages explain the other column:

```sh
cat more.yaml
./compare.py more.yaml
```

```text
empty:
upper: TRUE
hex: 0x1F
octal: 0o17
big: 1e3
nothing: .inf
key          YAML 1.2 (ruamel.yaml)     YAML 1.1 (PyYAML)
empty        None                       None
upper        True                       True
hex          31                         31
octal        15                         '0o17'
big          1000.0                     '1e3'
nothing      inf                        inf
```

Python writes null as `None` and a boolean as `True`. In the first column, `0x1F` became the integer 31, `0o17` became 15, and `1e3` became the float 1000.0. Quotes around a value in Python's output, like `'0o17'`, mean the value is a string.

## Typed values in JSON

JSON shows types with its own syntax: quotes for strings, no quotes for numbers, booleans and null. Print the types file as JSON:

```sh
yq -o json types.yaml
```

```text
{
  "name": "probe",
  "port": 8080,
  "thrust": 0.75,
  "debug": false,
  "owner": null,
  "backup": null
}
```

Only `probe` has quotes. Both forms of null, `null` and `~`, became `null`.

## Why this matters for Cloud Native

Kubernetes checks the type of every field. `replicas: 3` must be an integer, and the `value` of an environment variable must be a string. `replicas: "3"` fails with an error about a string where an integer was expected, and `value: 8080` fails because 8080 is a number. Knowing the type YAML picks tells you when a manifest needs quotes and when it must not have them.

You now know the five scalar types, how YAML 1.2 picks one for a plain value, and how to see the tag with `yq`.

## Common pitfalls

> [!WARNING]
> - `yes`, `no`, `on` and `off` are strings in YAML 1.2, not booleans. Write `true` and `false`.
> - `key:` with nothing after it is null, not an empty string. Write `""` for an empty string.
> - `1.10` is the number 1.1. Quote a version number to keep every digit.
> - `"8080"` in quotes is a string. A field that needs a number must not have quotes.
