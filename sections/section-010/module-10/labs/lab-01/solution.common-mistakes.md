---
title: Common Mistakes
order: 1
summary: The mistakes that keep a check red in this lab, and how to fix each one.
---

# Common Mistakes

Each mistake below keeps one check red. Fix the file in `nano` and the check turns green on the next run of `astrona submit --watch`.

## bridge.yaml is not valid YAML

Every check reads the file first. A tab, a missing space after a colon or a key in the wrong column stops the parser, and every check fails with "is not valid YAML" and a line number. Run `yq bridge.yaml` to see the same error, and fix the line it names or the line above it.

## dock has the wrong types

`bays: "3"` is the string `3`, not a number, and `shielded: "true"` is a string too. Remove the quotes. `shielded: yes` reads as text in YAML 1.2 and as a boolean in YAML 1.1, so the check refuses it; write `true`.

## dock or crew is at the wrong level

When `bays` starts in column 1, it becomes a top-level key and `dock` has no value. The top level must have exactly `station`, `region`, `dock` and `crew`. Print the file with `yq -o json bridge.yaml` and check where each key sits.

## A shift is a string, not a list

`shifts: night` gives the string `night`. A list needs a `- ` item: `shifts:` on one line and `- night` on the next, two spaces further in.

## The crew is in the wrong order

A list keeps its order. Nova Reyes must be the first item and Kai Okafor the second.
