# Scalars And Types

Every value at the end of a branch of the tree is a **scalar**: a string, a number, a boolean or null. In JSON, quotes say which values are strings. In YAML, most values have no quotes, so the parser looks at each value and decides its type. Most of the time it guesses what you meant. Sometimes it does not: a country code becomes `false`, a version number loses a digit, and a time of day becomes a number of minutes.

This module shows how YAML decides a type, when and how to quote a value, and which values older tools read differently.

## What you will learn

After this module, you can:

- name the scalar types of YAML 1.2 and show the type of any value with `yq` and `tag`;
- choose between plain, single-quoted and double-quoted strings, and write a quote, a backslash or a newline inside one;
- spot values that need quotes because they look like another type, contain `: ` or ` #`, or start with a special character;
- explain why YAML 1.1 tools read `no`, `0755` and `12:30` differently, and write values that every parser reads the same way.

## How the module is laid out

**Strings, Numbers, Booleans And Null** shows the scalar types and how YAML 1.2 recognises each one. **Quoting Strings** covers the three ways to write a string and the characters that force quotes. **YAML 1.1 Traps** compares the two YAML versions on the same file, and a graded lab follows it, where you fix five type bugs.

## Before you start

You need a terminal, `nano`, and the basics of YAML structure: a mapping of `key: value` pairs, nested by indentation, and lists of `- ` items. `yq .port file.yaml` prints one value.

## Your playground

Your playground is a small Ubuntu virtual machine with `jq` 1.8.2, `yq` 4.54.3, `yamllint` 1.38.0 and Python 3.12 installed, with two YAML parsers for Python: ruamel.yaml, which follows YAML 1.2, and PyYAML, which follows YAML 1.1. Your home folder holds one folder, `probe`, with example files for each type, a file of quoting examples, a file full of type traps and a small script that reads a file with both parsers.

Start your playground now and keep it running while you read:

<!-- astrona:playground -->
