# Summary

Every leaf of a YAML tree is a scalar with a type, called a tag: a string (`!!str`), an integer (`!!int`), a float (`!!float`), a boolean (`!!bool`) or null (`!!null`). A plain value without quotes gets its type from the YAML 1.2 core schema: `true` and `false` are booleans, `null`, `~` and an empty value are null, numbers are integers or floats, and everything else is a string. `yq '.key | tag'` shows the tag `yq` chose.

Quotes make a value a string. Single quotes keep every character, with `''` for one quote. Double quotes understand escapes such as `\n`, `\t` and `\\`. A value needs quotes when it contains `: ` or ` #`, starts with a character such as `*`, `&`, `[` or `{`, or looks like another type.

YAML 1.1 tools read more patterns as booleans and numbers. `NO`, `yes`, `on` and `off` become booleans, `0755` becomes the octal number 493, and `12:30` becomes the base-60 number 750. In both versions, `1.10` is the float 1.1. PyYAML and Ansible use YAML 1.1 rules, and Kubernetes keeps the YAML 1.1 booleans, so write values that every parser reads the same way.

Key facts to remember:

- Booleans are `true` and `false`. Quote `yes`, `no`, `on`, `off` and country codes such as `NO`.
- Quote versions, codes with leading zeros, times and anything with `: ` or ` #`.
- Do not quote a value that must stay a number or a boolean.
- `yq` follows YAML 1.2; compare with a YAML 1.1 parser when other tools read the file.

<!-- astrona:playground:destroy -->
