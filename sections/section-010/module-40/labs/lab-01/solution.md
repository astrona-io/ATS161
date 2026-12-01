# Remove Repeated Blocks With Anchors — Solution

You solve this lab by rewriting `services.yaml` in `nano` and comparing the result with a copy of the original. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing.

## Step 1: keep a copy and read the file

Move into the lab folder, copy the file and print it:

```sh
cd ~/deploy-161-010-04-01
cp services.yaml original.yaml
cat services.yaml
```

```text
# Services of the scout probe
services:
  probe:
    image: probe:1.4
    restart: always
    logging:
      driver: json-file
      max-size: 10m
    limits:
      cpu: 250m
      memory: 256Mi
  relay:
    image: relay:2.0
    restart: always
    logging:
      driver: json-file
      max-size: 10m
    limits:
      cpu: 250m
      memory: 256Mi
  scout:
    image: scout:0.9
    restart: always
    logging:
      driver: json-file
      max-size: 10m
    limits:
      cpu: 250m
      memory: 512Mi
```

`restart` and `logging` are the same in all three services. The limits are the same except the memory of `scout`.

## Step 2: write the shared defaults (checks `services-same` and `defaults-merged`)

Open the file:

```sh
nano services.yaml
```

Add `x-defaults` at the top, in column 1, with the anchor:

```yaml
# Services of the scout probe
x-defaults: &defaults
  restart: always
  logging:
    driver: json-file
    max-size: 10m
```

In each service, replace the `restart` and `logging` lines with one merge line:

```yaml
  probe:
    <<: *defaults
    image: probe:1.4
```

Do the same for `relay` and `scout`.

## Step 3: reuse the limits (check `limits-reused`)

Anchor the limits of `probe`, reuse them in `relay`, and merge them in `scout` with its own memory:

```yaml
services:
  probe:
    <<: *defaults
    image: probe:1.4
    limits: &limits
      cpu: 250m
      memory: 256Mi
  relay:
    <<: *defaults
    image: relay:2.0
    limits: *limits
  scout:
    <<: *defaults
    image: scout:0.9
    limits:
      <<: *limits
      memory: 512Mi
```

The `scout` limits get `cpu: 250m` from the merge and keep their own `memory: 512Mi`. Save with Ctrl+O and Enter, and leave `nano` with Ctrl+X.

## Step 4: compare with the original

Expand the new file, sort the keys of both, and compare:

```sh
diff <(yq 'sort_keys(..) | .services' original.yaml) <(yq --yaml-fix-merge-anchor-to-spec 'explode(.) | sort_keys(..) | .services' services.yaml)
```

`diff` prints nothing: the services hold the same data as before. Look at one service as a program sees it:

```sh
yq --yaml-fix-merge-anchor-to-spec 'explode(.) | .services.scout' services.yaml
```

```text
restart: always
logging:
  driver: json-file
  max-size: 10m
image: scout:0.9
limits:
  cpu: 250m
  memory: 512Mi
```

Count the logging settings, which must appear once:

```sh
grep -c json-file services.yaml
```

```text
1
```

The copy `original.yaml` is not graded. Remove it when you are done: `rm original.yaml`.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it with Ctrl+C and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

To start over, run `astrona reset` to rebuild the lab.

## Common pitfalls

> [!WARNING]
> - `limits: *limits` in `scout` gives it 256Mi. Merge with `<<: *limits` and write `memory: 512Mi`.
> - An alias before its anchor fails with `unknown anchor`. Keep `x-defaults` at the top and the `&limits` service first.
> - `x-defaults` must hold only `restart` and `logging`, not the image or the limits.
> - Without `--yaml-fix-merge-anchor-to-spec`, `yq` prints a warning before its output. The result is the same.
