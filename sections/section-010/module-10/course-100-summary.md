# Summary

A YAML file is a tree of mappings, lists and scalars. A mapping writes one `key: value` pair per line, with a space after the colon. Keys are case-sensitive and must be unique; a duplicate key is not an error in `yq`, where the last value wins, but `yamllint` reports it.

Indentation builds the tree. The keys of a nested mapping start further in than their parent, siblings start in the same column, and only spaces are allowed, never tabs. A child key that is not indented becomes a top-level key without any error, so check the structure with `yq -o json` when it matters.

A list writes one item per line, each starting with `- `. In a list of mappings, the first key comes after the dash and the other keys of the item line up under it. This is the shape of containers, ports and environment variables in Kubernetes.

Key facts to remember:

- `key: value` needs the space after the colon.
- Two spaces per level, siblings in one column, no tabs.
- `- ` starts a list item; the dash may sit under the key or two spaces in.
- `yq` paths: `.antenna.power.watts`, `.crew[0].name`, `.crew[].name`, `.crew | length`.

<!-- astrona:playground:destroy -->
