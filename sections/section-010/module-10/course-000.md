# Maps And Lists

Every YAML file is a tree built from two shapes. A **mapping** is a set of `key: value` pairs, like the settings of one service. A **sequence**, or list, is an ordered row of values, like the people on a shift. Put mappings inside mappings, lists inside mappings and mappings inside lists, and you can describe any configuration, from a small settings file to a Kubernetes Deployment.

This module teaches you to write both shapes by hand, and to read any value back with `yq`.

## What you will learn

After this module, you can:

- write a mapping with one `key: value` pair per line, and explain why every key must be unique;
- nest a mapping under a key with indentation, and find an indentation mistake from a parser error;
- write a list with `- ` items, and a list of mappings, the shape of almost every Kubernetes object;
- read a value from any depth of a file with a `yq` path such as `.crew[0].name`.

## How the module is laid out

**Mappings And Keys** starts with the simplest YAML file: a flat set of keys and values. **Indentation And Nesting** puts mappings inside mappings and shows how a single space changes the tree. **Lists And Lists Of Mappings** adds lists, and a graded lab follows it, where you write a file from a description.

## Before you start

You need a terminal and the commands `cd`, `ls`, `cat` and `nano`. You should know the building blocks of structured data: a scalar is one value, a mapping is a set of key and value pairs, and a list is an ordered row of values. `yq .port file.yaml` prints the value of the key `port`.

## Your playground

Your playground is a small Ubuntu virtual machine with `jq` 1.8.2, `yq` 4.54.3, `yamllint` 1.38.0 and Python 3.12 installed. Your home folder holds one folder, `probe`, with the settings of the outpost station, its crew list and a few small files that each hold one mistake.

Start your playground now and keep it running while you read:

<!-- astrona:playground -->
