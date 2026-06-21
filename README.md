# wordfreq-cli

`wordfreq-cli` counts words in text files and exported log archives. It prints the top N rows, and equal counts are sorted by word so repeated runs produce the same output.

This is a small stdlib-only project meant for learning how a CLI, dataclasses, and unit tests fit together.

## Quick start

```sh
python -m wordfreq.cli notes/*.txt --top 20
```

Example:

```sh
python -m wordfreq.cli logs/access-*.txt --top 5
```

## Options

| Flag | Default | Purpose |
| --- | --- | --- |
| `paths` | required | One or more text files to scan. |
| `--top N` | `20` | Print at most N rows. `0` prints nothing. |
| `--min-length N` | `1` | Ignore tokens shorter than N characters. |
| `--case-sensitive` | off | Keep original casing instead of lowercasing. |
| `--json` | off | Print totals and rows as JSON. |

There are no environment variables. The command reads only the paths you pass.

## Sample input and output

Input file `notes.txt`:

```text
Alpha beta beta
Gamma alpha beta
```

Command:

```sh
python -m wordfreq.cli notes.txt --top 3
```

Output:

```text
beta 3
alpha 2
gamma 1
```

Ties are ordered alphabetically. For example, two words with count `2` are printed in word order, not file order.

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Scan completed. |
| `2` | Invalid arguments or a missing input file. |

## Tests

```sh
python -m unittest discover -s tests
```

The tests cover token normalization, stable ties, JSON output, and missing-file handling.

Source: https://github.com/rGummyBear/wordfreq-cli
