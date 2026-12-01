# Multi-line Strings And Comments

Configuration often carries text that spans many lines: a shell script that a job runs, a long description, a certificate, a small configuration file stored inside another one. Writing such text in quotes with `\n` for every line break is hard to read and easy to break. YAML has two **block scalar** styles for this, one that keeps every line break and one that joins lines into paragraphs, plus a few signs that decide what happens to the line breaks at the end.

This module also covers comments: where they start, where they cannot appear, and what tools do with them.

## What you will learn

After this module, you can:

- write multi-line text with a literal block (`|`) and a folded block (`>`), and predict the string each one gives;
- control the final line breaks with the chomping signs `-` and `+`, and set the indentation of a block with a number;
- embed a shell script in a YAML file so the program gets it character for character;
- write comments on their own line and after a value, and know where a `#` is text instead.

## How the module is laid out

**Literal And Folded Blocks** shows the two block styles side by side. **Chomping And Indentation** covers what happens at the end of a block and how to keep leading spaces. **Comments** shows where comments start and what `yq` does with them. A graded lab follows, where you embed a script in a job file.

## Before you start

You need a terminal, `nano`, and the scalar types and quoting rules of the previous module: a string in double quotes understands `\n`, and a plain value cannot contain ` #`.

## Your playground

Your playground is a small Ubuntu virtual machine with `jq` 1.8.2, `yq` 4.54.3, `yamllint` 1.38.0 and Python 3.12 installed. Your home folder holds one folder, `probe`, with example files for each block style, the chomping signs and comments.

Start your playground now and keep it running while you read:

<!-- astrona:playground -->
