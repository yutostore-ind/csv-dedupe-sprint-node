# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/yutostore-ind/csv-dedupe-sprint-node/rank.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/yutostore-ind/csv-dedupe-sprint-node/reward.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the Make.fun bounty "Fastest CSV Dedupe Sprint in Node"
(yutostore-ind/csv-dedupe-sprint-node). This is a judged-text bounty:
`main.py` writes the entry text (a complete Node program, `main.mjs`,
at most 1000 characters) to `/output/entry.txt`.

## The Node program

It finds the single `/input/<id>.in` file, then makes one pass over the
text: native `indexOf` locates each line end (no split array is built),
each whole line is added to a `Set`, and the size-change check means
every row costs exactly one set lookup. First occurrences are collected
in original order — the header is the first line, so it prints once and
a data row identical to it is dropped as a duplicate. A trailing
newline only terminates the last row, so a single trailing empty line
never becomes a row. Output is joined once, every line ending in a
newline, written to `/output/<id>.out`.

## Tests

The Node program was extracted and run against an independent Python
oracle: 15 edge cases (empty file, header only, no trailing newline,
trailing empty lines, header repeated as data, quoted commas/quotes,
CRLF, blank rows), 60 randomized cases, and a 1,000,000-row input with
50% duplicates. All outputs matched the oracle byte-for-byte; the
large case ran in about 0.4 s including Node startup (see test log).

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # local check
```
