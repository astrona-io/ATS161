---
title: Common Mistakes
order: 1
summary: The mistakes that keep a check red in this lab, and how to fix each one.
---

# Common Mistakes

Each mistake below keeps one or more checks red. Run `./compare.py settings.yaml` after every change: both columns must agree and match the task.

## settings.yaml is not valid YAML

Every check reads the file first. A missing closing quote, such as `country: "NO`, stops the parser and every check fails with "is not valid YAML". Close every quote you open.

## A value is fixed for YAML 1.2 only

`yq` and ruamel.yaml read `NO` and `12:30` as strings already, so the file looks right to them. The check message names the parser that disagrees, for example "country reads as False under YAML 1.1". Quote the value so both parsers read text.

## access_code lost its zero

`0123` without quotes is 123 in YAML 1.2 and 83 in YAML 1.1. Only `"0123"` or `'0123'` keeps the four characters.

## debug is still text

`debug: "false"` and `debug: 'false'` are strings. Remove the quotes to get the boolean.

## Another key changed

The checks also read `probe` and `retries`. `probe` must stay `scout` and `retries` the number 3, and the file must hold exactly the seven keys it started with.
