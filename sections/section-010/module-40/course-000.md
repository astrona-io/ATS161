# Multiple Documents And Anchors

Real configuration files repeat themselves. A Kubernetes manifest often holds several resources one after the other, and a file that describes several services sets the same restart policy, logging and limits for each of them. YAML has tools for both: a document separator that puts several documents in one file, and anchors and aliases that write a block once and reuse it.

This module shows how to split a file into documents and read each one, and how to remove repeated blocks without changing the data a program gets.

## What you will learn

After this module, you can:

- put several documents in one file with `---`, and read one or all of them with `yq`;
- name a node with an anchor (`&`) and reuse it with an alias (`*`);
- merge a shared mapping into another with the merge key `<<`, override single keys, and merge several mappings;
- check that a file with anchors resolves to the data you expect, with `explode` and a comparison against the original.

## How the module is laid out

**Multiple Documents** covers `---`, `...` and the `yq` commands that work across documents. **Anchors And Aliases** shows how to reuse a node. **Merge Keys** combines a shared mapping with local keys. A graded lab follows, where you remove the repeated blocks of a services file.

## Before you start

You need a terminal, `nano`, and the structure of the first module: mappings, lists and indentation. The quoting rules of the second module matter too, because `*` and `&` at the start of a value are syntax, not text.

## Your playground

Your playground is a small Ubuntu virtual machine with `jq` 1.8.2, `yq` 4.54.3, `yamllint` 1.38.0 and Python 3.12 with ruamel.yaml and PyYAML. Your home folder holds one folder, `probe`, with a file of two documents and examples of anchors, aliases and merge keys.

Start your playground now and keep it running while you read:

<!-- astrona:playground -->
