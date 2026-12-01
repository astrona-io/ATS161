# Summary

A block scalar writes a string over several lines below its key, with no quotes and no escapes. A literal block, `|`, keeps every line break and is the style for scripts and embedded files. A folded block, `>`, joins lines with a space and turns a blank line into a line break, which suits long descriptions. A folded line that is indented further keeps its line break and spaces. The block ends at the first line indented as far as the key or less.

Chomping decides the final line breaks. The default, clip, ends the string with exactly one line break; `-` strips it, and `+` keeps all the trailing blank lines. A number after the sign, as in `|2`, sets the indentation when the first line starts with spaces.

A comment starts with `#` at the start of a line or after a space, and runs to the end of the line. A `#` without a space before it, inside quotes or inside a block scalar is text. `yq` keeps comments when it edits a file, but tools that load and dump the data drop them.

Key facts to remember:

- `|` for scripts and files, `>` for prose.
- `|` and `>` end with one line break; `|-` and `>-` end with none.
- `|2` keeps two leading spaces on the first line.
- A comment needs a space before `#`, and never goes inside a block scalar.

<!-- astrona:playground:destroy -->
