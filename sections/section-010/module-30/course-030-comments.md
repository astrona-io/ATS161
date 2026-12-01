# Comments

A **comment** is a note for the people who read the file. It starts with `#` and runs to the end of the line, and parsers drop it: the program never sees it. Comments explain why a value is set, mark a section of a long file, or switch off a line for a while.

## Where a comment starts

Print the example:

```sh
cd ~/probe
cat comments.yaml
```

```text
# Settings of the relay station
relay: north   # the main relay
port: 8443
# backup: south
note: |
  # this line is text, not a comment
  more text
url: http://relay.local/#status
```

Read it as JSON to see what a program gets:

```sh
yq -o json comments.yaml
```

```text
{
  "relay": "north",
  "port": 8443,
  "note": "# this line is text, not a comment\nmore text\n",
  "url": "http://relay.local/#status"
}
```

- A `#` at the start of a line, after any spaces, starts a **full-line comment**. The first line and `# backup: south` are gone. Commenting a line out like this is a common way to switch off a setting.
- A `#` after a value starts an **end-of-line comment**, but only when a space comes before it: `north   # the main relay` gave `north`.
- A `#` with no space before it is part of the value: the URL kept `#status`.
- Inside a block scalar, every line is text. The `#` line in `note` is part of the string, not a comment. A comment about a block goes above its key.
- Inside quotes, `#` is always text.

## What yq does with comments

`yq` keeps comments when it changes a file, as far as it can. Remove the `port` key and print the result:

```sh
yq 'del(.port)' comments.yaml
```

```text
# Settings of the relay station
relay: north # the main relay
# backup: south
note: |
  # this line is text, not a comment
  more text
url: http://relay.local/#status
```

The comments survived. `yq` wrote the end-of-line comment with one space before `#`, so its output is not always the same text as the input. `yq` can also read comments, with `head_comment` for the comment at the top of the file and `line_comment` for a comment after a value:

```sh
yq head_comment comments.yaml
yq '.relay | line_comment' comments.yaml
```

```text
Settings of the relay station
the main relay
```

Not every tool keeps comments. A program that reads a file into data and writes it back, such as a script with PyYAML or `kubectl` printing a resource it stored, loses every comment. Keep the commented file as the source you edit.

## Why this matters for cloud native

Comments in a manifest or values file are the place for the reason behind a setting: why a limit is that high, which ticket a workaround belongs to. `kubectl apply` sends the data, not the comments, so the cluster never stores them. The file in Git is the only place they live.

You now know where a comment starts, where `#` is text instead, and which tools keep comments.

## Common pitfalls

> [!WARNING]
> - `value#note` is one value. An end-of-line comment needs a space before `#`.
> - A `#` line inside a block scalar is text. Put the comment above the key.
> - Tools that load and dump the data drop all comments. Edit the source file, not a dump of it.
> - YAML has no multi-line comment. Start each comment line with `#`.
