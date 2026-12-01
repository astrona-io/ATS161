# Literal And Folded Blocks

A **block scalar** is a string written over several lines below its key. The key ends with a sign, `|` or `>`, and the text follows on the next lines, indented further than the key. The text needs no quotes and no escapes: `#`, `:` and quotes are plain characters inside it.

The sign decides what YAML does with the line breaks.

## The two styles

Print the example file:

```sh
cd ~/probe
cat block.yaml
```

```text
# Two block scalars
literal: |
  line one
  line two

  after a blank line
folded: >
  This long sentence is
  written on three lines
  but reads as one.

  A blank line starts a new paragraph.
```

Show the exact strings as JSON, where `\n` marks each line break:

```sh
yq -o json block.yaml
```

```text
{
  "literal": "line one\nline two\n\nafter a blank line\n",
  "folded": "This long sentence is written on three lines but reads as one.\nA blank line starts a new paragraph.\n"
}
```

- A **literal block**, `|`, keeps every line break as it is. Use it for scripts, configuration files, certificates and anything else where lines matter.
- A **folded block**, `>`, joins lines with a space, like a paragraph of prose. A blank line becomes one line break. Use it for long descriptions and messages that a program shows as one line.

In both styles, the indentation of the first text line is removed from every line, and the string ends with one line break. The next page shows how to change that ending.

`yq` without `-o json` prints the string itself. The last empty line in the output below is the line break at the end of the string, followed by the line break `yq` adds after any value:

```sh
yq .literal block.yaml
```

```text
line one
line two

after a blank line

```

## Lines that stay in a folded block

A folded block only joins lines that start at the block's own indentation. A line that starts further in is kept on its own line, with its extra spaces:

```sh
cat motd.yaml
yq -o json motd.yaml
```

```text
motd: >
  Welcome to the probe.
    Keep this line as it is.
  Have a good shift.
{
  "motd": "Welcome to the probe.\n  Keep this line as it is.\nHave a good shift.\n"
}
```

The indented line kept its line breaks and two spaces. This is useful for a list or a code example inside prose, but it surprises you when a line is indented by accident.

## Where the block ends

The block ends at the first line that is indented as far as the key or less. In `block.yaml`, the line `folded: >` starts in column 1, so it ends the literal block and starts a new key. Blank lines inside the block are part of the text.

## Why this matters for cloud native

A ConfigMap often holds a whole configuration file under one key, written as a literal block. The `command` or `args` of a container, the `run` steps of a CI pipeline and cloud-init `runcmd` scripts carry shell scripts the same way. A folded block keeps a long `description` or annotation readable in the file while the program sees one line.

You now know how a literal block keeps line breaks, how a folded block joins lines, and where a block ends.

## Common pitfalls

> [!WARNING]
> - A shell script in a folded block (`>`) is joined into one line and breaks. Use `|` for scripts.
> - A line indented further in a folded block keeps its line break. Check the result with `yq -o json`.
> - The text of the block must be indented further than its key; a text line in the key's column ends the block.
> - Tabs are not allowed for the block's indentation, though a tab inside the text after the indentation is kept.
