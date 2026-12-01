# YAML Syntax

YAML is the format you will write most often in cloud native work. Kubernetes manifests, Compose files, Helm values and the workflows of many build systems are all YAML. YAML is easy to read, but its rules are strict in places you do not see at first: one space of indentation changes the structure, and a value without quotes can become a boolean or a number you did not intend. This section teaches those rules one at a time.

The section starts with the two shapes every YAML file is built from: mappings of keys and values, and lists. You learn how indentation shows which value belongs to which key, and how to write a list of mappings, the shape of almost every Kubernetes object.

Next, you learn how YAML decides the type of a value, when quotes are needed, and why some tools read `no`, `1.10` or `0755` differently. These tools follow the older YAML 1.1 rules, and the section shows both versions side by side.

Then you put whole blocks of text, such as a shell script, into one value with the literal and folded styles, and you control the newline at the end of the text. You also write comments where they help.

The section ends with files that hold several documents, and with anchors, aliases and merge keys, which let you write a repeated block once and reuse it.

## What you will learn

When you finish this section, you will be able to:

- Write nested mappings, lists and lists of mappings with correct indentation, and read any value with `yq`.
- Predict the type of a value under YAML 1.2, explain how YAML 1.1 tools read the same value, and quote values that must stay strings.
- Hold multi-line text with `|` and `>`, choose a chomping indicator, and add comments.
- Split one file into several documents with `---`, and reuse blocks with anchors, aliases and merge keys.
