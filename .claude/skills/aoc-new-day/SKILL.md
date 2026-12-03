---
name: aoc-new-day
description: Start a new Advent of Code day - create YYYY/Day NN seeded with the previous day's part 1 and part 2 files and list it in the root README. Use when the user asks to add, start or set up a new AoC day.
argument-hint: "[YYYY] [D]"
---

# /aoc-new-day

The no-hints rule in AGENTS.md applies: do not comment on the puzzle or on the copied code.

## 1. Work out the target

- `YEAR` = first argument, else the newest `YYYY/` folder.
- `DAY` = second argument, else one more than the highest existing `YEAR/Day NN`.
- `NN` = `DAY` as two digits.
- Stop and tell the user if `YEAR/` does not exist (suggest `/aoc-new-year`) or `YEAR/Day NN` already exists. Never overwrite.

## 2. Pick the source folder

- `DAY` is 1: `<YEAR-1>/Day 01`.
- Otherwise: `YEAR/Day <DAY-1>`, or if missing, the highest existing day in `YEAR` below `DAY`.
- No source found: stop and ask the user.

## 3. Create and seed `YEAR/Day NN`

Copy these files from the source unchanged. Skip any that are missing and say so:

- `README.md`
- `part1.py`
- `input.txt`
- `part1-output.txt`
- every `sample1*.txt`
- `README2.md`
- `part2.py`
- `part2-output.txt`
- every `sample2*.txt`

Then make only these edits to the copies:

- `README.md`: the heading becomes `# YEAR Day NN`, and the puzzle URL becomes `https://adventofcode.com/YEAR/day/DAY` (no leading zero).
- `README2.md`: the heading becomes `# YEAR Day NN`, and the puzzle URL becomes `https://adventofcode.com/YEAR/day/DAY#part2` (no leading zero).
- `README.md` and `README2.md`: every `<article ...>...</article>` element, including its tags and everything between them, is replaced with `TBD`.
- `part1.py`: the argparse description becomes `Advent of Code YEAR Day NN Part 1 Solution`.
- `part2.py`: the argparse description becomes `Advent of Code YEAR Day NN Part 2 Solution`.

## 4. Update the root README.md

Under `## YEAR Event`, add this line in day order:

```
* [Day DAY](YEAR/Day%20NN/README.md) not yet started
```

If the section is missing, stop and tell the user.

## 5. Report

List the files created and the README line added. Nothing else.
