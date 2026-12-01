# Chomping And Indentation

By default, a block scalar ends with exactly one line break, however many blank lines follow it in the file. YAML calls the handling of these final line breaks **chomping**, and a sign after `|` or `>` changes it. A second sign, a number, sets the indentation of the block when its first line starts with spaces.

## The three chomping signs

Print the example:

```sh
cd ~/probe
cat chomp.yaml
```

```text
clip: |
  text

strip: |-
  text

keep: |+
  text

last: done
```

Each block holds the word `text` followed by a blank line. Show the strings:

```sh
yq -o json chomp.yaml
```

```text
{
  "clip": "text\n",
  "strip": "text",
  "keep": "text\n\n",
  "last": "done"
}
```

| Sign | Name | Final line breaks |
| --- | --- | --- |
| `\|` or `>` | clip | exactly one, whatever follows |
| `\|-` or `>-` | strip | none |
| `\|+` or `>+` | keep | all of them, including the blank lines |

**Clip** is right for most files and scripts, which end with a line break. **Strip** is right for a value that a program compares or joins with other text, such as a description, a password or a single-line command: `>-` gives one line of text with no line break at the end. **Keep** is rare; use it when the trailing blank lines matter.

## Leading spaces: the indentation sign

YAML takes the indentation of a block from its first text line. When the first line itself must start with spaces, YAML cannot tell which spaces belong to the text. Without help, the file breaks:

```text
banner: |
    indented first line
  normal line
```

```text
Error: bad file 'noindent.yaml': go-yaml load error in parser (while parsing a block mapping) at L1.C1-L3.C3: did not find expected key
```

The first line set the indentation to four spaces, so the second line, with two, ends the block and is not a valid key. A number after the sign states the indentation of the block, counted from the key's column:

```sh
cat indent.yaml
yq -o json indent.yaml
```

```text
banner: |2
    indented first line
  normal line
{
  "banner": "  indented first line\nnormal line\n"
}
```

`|2` says that the block is indented by two spaces, so the first line keeps its two extra spaces. Use both signs together when you need both, such as `|2-`.

## Why this matters for Cloud Native

Kubernetes reads a script in `args` or a file in a ConfigMap exactly as the block gives it. A password or token stored with `|` ends with a line break that the program then sends as part of the secret, which is why such values are written with `|-` or `>-`. A literal block with the default clip keeps a script or configuration file ending with one line break, as most tools expect.

You now know how clip, strip and keep change the end of a block, and how a number keeps the leading spaces of the first line.

## Common pitfalls

> [!WARNING]
> - `|` adds one line break at the end. A value that must not end with one needs `|-` or `>-`.
> - Blank lines at the end of a block are dropped unless you write `|+` or `>+`.
> - A block whose first line starts with extra spaces needs an indentation number, such as `|2`.
> - The number and the chomping sign may come in either order, `|2-` or `|-2`. Pick one and use it everywhere.
