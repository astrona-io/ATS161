# Summary

A YAML stream can hold several documents, each started by `---`; `...` ends one without starting another. `yq` runs a plain expression once per document, `select(document_index == n)` picks one, and `yq ea` loads all of them for one expression. A program that reads a single document fails or stops at the second one.

An anchor, `&name`, names a node, and an alias, `*name`, stands for the same node later in the same document. A program sees only the data, and `yq 'explode(.)'` shows it with every alias expanded. An alias must come after its anchor and cannot cross into another document.

The merge key `<<: *name` copies the keys of an anchored mapping into the current one, and `<<: [*a, *b]` merges several, the first winning on a shared key. Keys written in the mapping itself always win. A merge only combines the top level; nested mappings are replaced whole. Compare the expanded file with a copy of the original, keys sorted, to prove that the data has not changed.

Key facts to remember:

- `---` separates documents; `yq ea` works across them.
- `&name` defines, `*name` reuses, in that order and in one document.
- `<<: *defaults` merges; local keys override; nested mappings do not merge.
- Pass `--yaml-fix-merge-anchor-to-spec` to `yq` on files with `<<`.

<!-- astrona:playground:destroy -->
