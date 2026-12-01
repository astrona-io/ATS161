# Lists And Lists Of Mappings

Some settings are not one value but several, in order: the shifts of a station, the ports of a service, the containers of a Pod. YAML calls an ordered list a **sequence**. When each item of the list has several settings of its own, every item is a mapping, and the result is a list of mappings. It is the most common shape in Kubernetes.

This page writes a simple list, then a list of mappings, and reads both with `yq`.

## A simple list

Print the crew file:

```sh
cd ~/probe
cat crew.yaml
```

```text
# Who works on the outpost station
station: outpost
shifts:
  - early
  - late
crew:
  - name: Nova Reyes
    role: pilot
    skills:
      - navigation
      - docking
  - name: Kai Okafor
    role: engineer
    skills:
      - power
```

`shifts` holds a list of two items. Each item starts with a dash and a space, `- `, and the items line up under each other. The order matters: `early` is the first item and `late` the second.

`yq` counts items from 0. `[0]` is the first item, and `[-1]` the last one:

```sh
yq '.shifts[0]' crew.yaml
yq '.shifts[-1]' crew.yaml
```

```text
early
late
```

The quotes around the path stop the shell from reading the square brackets as a file pattern.

## Where the dash goes

The dashes of `shifts` start two spaces in, under the key. YAML also accepts the dashes in the same column as the key:

```yaml
shifts:
- early
- late
```

Both forms give the same list, and you will meet both in real files. Pick one per file. The dash needs a space after it: `-early` without the space is not a list item, but plain text.

## A list of mappings

`crew` is a list, and each item is a mapping with `name`, `role` and `skills`. The first key of each mapping comes right after the dash, and the other keys of the same item line up under that first key:

```text
  - name: Nova Reyes
    role: pilot
```

`role` starts in the same column as `name`, two spaces after the dash. That is how the parser knows `role` belongs to the same item. Inside each item, `skills` holds a list of its own.

Read one item, and one value inside an item:

```sh
yq '.crew[0]' crew.yaml
```

```text
name: Nova Reyes
role: pilot
skills:
  - navigation
  - docking
```

```sh
yq '.crew[0].skills[1]' crew.yaml
```

```text
docking
```

`[]` without a number means "every item". This prints the name of each crew member:

```sh
yq '.crew[].name' crew.yaml
```

```text
Nova Reyes
Kai Okafor
```

`length` counts the items of a list:

```sh
yq '.crew | length' crew.yaml
```

```text
2
```

The `|` sign passes the result on the left to the next step on the right, here `length`.

## A broken list of mappings

The file `crewbad.yaml` has one item with its second key in the wrong column:

```sh
cat crewbad.yaml
yq crewbad.yaml
```

```text
crew:
  - name: Nova Reyes
  role: pilot
Error: bad file 'crewbad.yaml': go-yaml load error in parser (while parsing a block collection) at L2.C3-L3.C3: did not find expected '-' indicator
```

`role` starts in the column of the dash, so the parser expected another list item there, a `-`. Move `role` two spaces further in, under `name`, and the file works.

## Why this matters for Cloud Native

A Pod lists its containers as a list of mappings:

```yaml
containers:
  - name: probe
    image: registry.example/probe:2.4
  - name: relay
    image: registry.example/relay:1.8
```

Each container is one item with its own `name` and `image`. The same shape holds the ports of a Service, the environment variables of a container and the rules of an Ingress. If you can write `crew.yaml`, you can write all of them.

You now know how to write a list, a list of mappings and a list inside an item, and how to read any of them with `yq`. A graded lab follows, where you write a file from a description.

## Common pitfalls

> [!WARNING]
> - A list item needs a space after the dash. `-early` is text, not an item.
> - In a list of mappings, every key of one item starts in the same column as the first key after the dash.
> - `yq` counts list items from 0, so `.crew[1]` is the second crew member.
> - Put a `yq` path with square brackets in quotes, so the shell leaves it alone.
