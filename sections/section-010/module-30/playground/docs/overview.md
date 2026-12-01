# Guided Practice: Block Scalars And Comments

This is a playground, not a lab. Nothing is graded. Use it to follow the commands on the module pages.

## Starting state

The virtual machine runs Ubuntu 24.04 with `jq` 1.8.2, `yq` 4.54.3, `yamllint` 1.38.0 and Python 3.12. You are logged in as the user `student`. Your home folder holds one folder, `probe`, with these files:

- `block.yaml`, a literal and a folded block;
- `motd.yaml`, a folded block with one extra-indented line;
- `chomp.yaml`, the three chomping signs;
- `indent.yaml` and `noindent.yaml`, a block whose first line starts with spaces, with and without an indentation number;
- `comments.yaml`, comments in every position.

The terminal starts in another folder, so move into `probe` first:

```sh
cd ~/probe
```

## Things to try

1. Print `block.yaml` and `chomp.yaml` as JSON and find every `\n`.
2. Change `|` to `>` in `block.yaml` and predict the JSON before you print it.
3. Run `yq noindent.yaml`, read the error, and fix it with an indentation number.
4. Remove a key with `yq 'del(.port)' comments.yaml` and see which comments stay.
5. Write a small shell script into a new file as a literal block, and compare it with `yq '.key == load_str("script.sh")'`.

## Clean up

Nothing here touches anything outside the `probe` folder. To start over, end the playground and start it again. The playground is removed when you finish the module.
