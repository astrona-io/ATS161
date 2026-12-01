# Write A Station File From A Description — Solution

You solve this lab by writing one file in `nano`, using `outpost.yaml` as a model. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing.

## Step 1: look at the model file

Move into the lab folder and print the outpost settings:

```sh
cd ~/fleet-161-010-01-01
cat outpost.yaml
```

```text
station: outpost
region: north
dock:
  bays: 2
  shielded: false
crew:
  - name: Lena Park
    role: medic
    shifts:
      - early
```

The bridge file has the same shape: two flat keys, a nested `dock` mapping, and a `crew` list of mappings, each with a `shifts` list.

## Step 2: write the top and the dock (check `station-mapping`)

Open a new file:

```sh
nano bridge.yaml
```

Type the first part. Indent with two spaces, never with Tab:

```yaml
# The bridge station
station: bridge
region: south
dock:
  bays: 3
  shielded: true
```

`3` without quotes is a number and `true` is a boolean, which is what the task asks for.

## Step 3: add the crew list (checks `crew-list` and `shifts-nested`)

Add the crew under the dock, starting in column 1:

```yaml
crew:
  - name: Nova Reyes
    role: pilot
    shifts:
      - early
      - late
  - name: Kai Okafor
    role: engineer
    shifts:
      - night
```

Each crew member starts with `- `. `role` and `shifts` line up under `name`, and the shift items are two spaces further in than `shifts`. Save with Ctrl+O and Enter, and leave `nano` with Ctrl+X.

## Step 4: check the file

Read the names back in order:

```sh
yq '.crew[].name' bridge.yaml
```

```text
Nova Reyes
Kai Okafor
```

Check that Kai's shifts are a list, even with one item:

```sh
yq '.crew[1].shifts' bridge.yaml
```

```text
- night
```

Check the types of the dock values as JSON:

```sh
yq -o json .dock bridge.yaml
```

```text
{
  "bays": 3,
  "shielded": true
}
```

`3` has no quotes, so it is a number, and `true` is a boolean.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it with Ctrl+C and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

To start over, remove the file with `rm bridge.yaml` and write it again.

## Common pitfalls

> [!WARNING]
> - `shifts: night` is a string, not a list. Write `shifts:` and a `- night` item on the next line.
> - `role` must start in the same column as `name`, two spaces after the dash, or the file breaks.
> - `bays: "3"` with quotes is a string, and `shielded: yes` is read as text by YAML 1.2 tools but as a boolean by YAML 1.1 tools. Write `3` and `true`.
