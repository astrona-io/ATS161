# Multiple Documents

A YAML **stream** can hold several **documents**, each a complete tree of its own. A line of three dashes, `---`, starts a new document. Kubernetes uses this all the time: one file can hold a Deployment, its Service and its ConfigMap, separated by `---`.

## Several documents in one file

Print the example:

```sh
cd ~/probe
cat stations.yaml
```

```text
# Two stations in one file
---
station: outpost
region: north
---
station: bridge
region: south
```

The comment comes before the first `---`, so it belongs to no document. The first `---` is optional when nothing but comments comes before it, but many files write it anyway.

A line of three dots, `...`, ends a document without starting a new one. It is rare in configuration files and is used mostly when documents are sent over a stream, one at a time.

## Reading every document

`yq` runs an expression on each document in turn and prints the results with `---` between them:

```sh
yq .station stations.yaml
```

```text
outpost
---
bridge
```

`document_index` is the position of a document, counting from 0. Use it to pick one:

```sh
yq 'select(document_index == 1)' stations.yaml
```

```text
station: bridge
region: south
```

## Reading all documents at once

Sometimes you need all documents together, for example to count them or to collect them in one list. `yq eval-all`, or `yq ea` for short, loads every document first and runs the expression once on all of them. `[.]` collects them into a list:

```sh
yq ea '[.]' -o json stations.yaml
```

```text
[
  {
    "station": "outpost",
    "region": "north"
  },
  {
    "station": "bridge",
    "region": "south"
  }
]
```

## Not every reader expects several documents

A program that reads one document stops at the second. PyYAML's `safe_load` reads exactly one, and fails on this file:

```text
yaml.composer.ComposerError: expected a single document in the stream
  in "stations.yaml", line 3, column 1
but found another document
  in "stations.yaml", line 5, column 1
```

Such programs have a second function, `safe_load_all` in PyYAML, that returns every document. `kubectl apply -f` reads them all. Check what a tool expects before you put two documents in a file it reads.

## Why this matters for Cloud Native

Kubernetes manifests, the output of `kubectl get -o yaml` for several resources, and many generated files are streams of documents. `yq` with `select(document_index == …)` or a test on `.kind` picks one resource out of such a file, and `yq ea` works on all of them at once.

You now know how `---` splits a file into documents, how to read one or all of them, and why some programs read only the first.

## Common pitfalls

> [!WARNING]
> - `---` starts a document only at the very start of a line. Inside a block scalar, an indented `---` is text.
> - `yq` runs a plain expression once per document. Use `yq ea` for an expression that needs all documents together.
> - A tool that reads one document fails or ignores the rest. Use one file per document for such tools.
> - An empty document between two `---` lines is null, which some tools reject.
