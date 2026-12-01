# Quoting Strings

Most strings in YAML need no quotes: `name: probe` is already a string. Quotes are for the cases where a plain value would be read as something else, or would not parse at all. YAML has three ways to write a string, and each one treats special characters differently.

## Three styles of string

Print the quoting examples:

```sh
cd ~/probe
cat quotes.yaml
```

```text
plain: Hello, outpost
single: 'It''s 10:30 # not a comment'
double: "line one\nline two\tend"
path: 'C:\temp\new'
star: "*important*"
```

Read them back as JSON, where every string shows its exact characters:

```sh
yq -o json quotes.yaml
```

```text
{
  "plain": "Hello, outpost",
  "single": "It's 10:30 # not a comment",
  "double": "line one\nline two\tend",
  "path": "C:\\temp\\new",
  "star": "*important*"
}
```

- **Plain** strings have no quotes. They cannot start with a special character and cannot contain `: ` or ` #`.
- **Single-quoted** strings keep every character as written. A backslash is just a backslash, so `'C:\temp\new'` is exactly that text. The only special case is the quote itself: write two single quotes, `''`, for one.
- **Double-quoted** strings understand **escape sequences**: `\n` is a newline, `\t` a tab, `\"` a double quote and `\\` one backslash. JSON shows the path with doubled backslashes because JSON escapes them too.

Print the double-quoted value as plain text to see the escapes turn into real characters:

```sh
yq .double quotes.yaml
```

```text
line one
line two	end
```

The `\n` became a line break and the `\t` a tab. Use double quotes when you need such characters; use single quotes when you want the text exactly as typed, such as a Windows path or a regular expression.

## When a value needs quotes

### It contains ": " or " #"

A colon followed by a space starts a new key, and a space followed by `#` starts a comment. Inside a plain value, both cause trouble:

```sh
cat hash.yaml
yq -o json hash.yaml
```

```text
note: it is 10:30 # a comment
next: #hash
mail: hi@probe
{
  "note": "it is 10:30",
  "next": null,
  "mail": "hi@probe"
}
```

Everything from ` #` on is a comment, so `note` lost its end and `next` is null. `10:30` and `hi@probe` stayed, because the colon has no space after it and `@` is in the middle. A `: ` in the middle of a value does not parse at all: `title: Note: read me` fails with `mapping values are not allowed in this context`. Quote the whole value: `title: "Note: read me"`.

### It starts with a special character

A plain value cannot start with characters that YAML uses as syntax: `*`, `&`, `!`, `%`, `@`, `` ` ``, `{`, `[`, `|`, `>`, `'`, `"`, and `-`, `?` or `:` followed by a space. `*important*` without quotes makes YAML look for an anchor:

```text
Error: bad file 'star.yaml': go-yaml load error in composer at L1.C7: unknown anchor 'important*' referenced
```

The fourth module explains anchors. For now, quote such a value, as `quotes.yaml` does.

### It looks like another type

`port: "8080"`, `enabled: "true"` and `owner: "null"` are strings only because of the quotes. Without them, YAML reads a number, a boolean and null. The next page shows values that look like strings but are read as another type by older tools, which is where quotes matter most.

## Why this matters for cloud native

Kubernetes labels, annotations and environment variable values must be strings. `value: "8080"` and `value: "true"` need their quotes, and a command line in a container spec such as `args: ["--level=debug: verbose"]` needs them too. A shell command or regular expression with backslashes is safest in single quotes, which keep every character.

You now know the three string styles, the escapes of double quotes, the doubled quote of single quotes, and the values that need quotes.

## Common pitfalls

> [!WARNING]
> - Text after ` #` in a plain value is a comment and disappears without an error. Quote values that contain ` #`.
> - `\n` inside single quotes stays two characters, a backslash and `n`. Use double quotes for escapes.
> - Inside double quotes, a single backslash before an unknown letter is an error. Write `\\` or switch to single quotes.
> - To put a single quote inside single quotes, double it: `'It''s'`. A backslash does not escape it.
