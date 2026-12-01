---
title: Common Mistakes
order: 1
summary: The mistakes that keep a check red in this lab, and how to fix each one.
---

# Common Mistakes

Each mistake below keeps one or more checks red. Fix `services.yaml` in `nano` and run the `diff` command of the solution again.

## services.yaml is not valid YAML

Every check reads the file first. An alias above its anchor fails with `unknown anchor`, and a merge line indented differently from the keys around it breaks the mapping. Put `<<: *defaults` in the same column as `image`.

## A service changed

The checks resolve the file with both parsers and compare each service with the original. The message names the parser, for example "(YAML 1.2)". The usual causes are `scout` reusing `*limits` without its own memory, or a typo in a value that was retyped. Run the `diff` command to see the difference.

## x-defaults holds the wrong keys

`x-defaults` must hold exactly `restart: always` and the `logging` mapping. Keep `image` and `limits` in the services.

## A setting still appears more than once

`restart`, `json-file`, `cpu: 250m` and `memory: 256Mi` may each appear only once. `grep -n restart services.yaml` lists every line that still has one. Remove the copies and rely on the merge and the alias.

## The anchors have other names

The checks look for `x-defaults: &defaults`, `<<: *defaults` in each of the three services, and `limits: &limits`. Use these names.
