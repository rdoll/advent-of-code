---
name: aoc-commit-day
description: Complete an Advent of Code day - work out which parts are solved, update the day's status in the root README and commit. Use when the user asks to complete, finish or commit an AoC day.
argument-hint: "[YYYY] [D]"
---

# /aoc-commit-day

The no-hints rule in AGENTS.md applies: do not comment on the puzzle, the code, the outputs or the differences between files. Report only which checks passed or failed.

Finish every check and question (steps 1 to 6) before editing, staging or committing anything. If the user stops at any point, leave everything untouched.

## 1. Work out the target

- `YEAR` = first argument, else the newest `YYYY/` folder.
- `DAY` = second argument, else the highest existing `YEAR/Day NN`.
- `NN` = `DAY` as two digits.
- Stop and tell the user if `YEAR/Day NN` does not exist.
- Previous day folder:
  - `DAY` is 1: `<YEAR-1>/Day 01`.
  - Otherwise: `YEAR/Day <DAY-1>`, or if missing, the highest existing day in `YEAR` below `DAY`.
  - If there is none, tell the user which comparisons cannot be made.

## 2. Comparing files

- Output files: identical means the same content, timestamps included. Ignore only line-ending differences.
- Python files: also ignore the seeding edit, which is the argparse description line (`Advent of Code YYYY Day NN Part N Solution`).

## 3. Part 1

Part 1 is completed if, and only if, `README2.md` contains Part Two's `<article>...</article>` element in place of `TBD`.

If Part 1 is completed and `part1-output.txt` is missing or identical to the previous day's `part1-output.txt`: hard stop. Say which check failed and ask whether to override. On override, Part 1 stays completed. Otherwise stop.

## 4. Part 2

Part 2 is not solved, with no question and no halt, if any of these is true:

- Part 1 is not completed.
- `part2.py` is missing.
- `part2.py` matches the previous day's `part2.py`.
- `part2.py` matches this day's `part1.py`.

Otherwise ask the user whether Part 2 was solved.

If the user says it was solved, and `part2-output.txt` is missing, identical to the previous day's `part2-output.txt`, or identical to this day's `part1-output.txt`: hard stop. Say which check failed and ask what to do. The user may override, in which case Part 2 counts as solved. Otherwise do only what the user says.

## 5. Changes outside the day

Run `git status --porcelain --untracked-files=all`. Changes in `YEAR/Day NN/` and the root `README.md` are always committed. If there are other changes, list them and ask whether to include all, none or specific files. Excluded files stay uncommitted.

## 6. Commit message

- Both parts completed: `YEAR Day NN`.
- Otherwise, propose the matching message and get confirmation before using it:

| State | Proposal |
|-------|----------|
| Part 1 not completed | `YEAR Day NN Part 1 WIP` |
| Part 1 completed, Part 2 not solved, `part2.py` missing or matching the previous day's | `YEAR Day NN Part 1` |
| Part 1 completed, Part 2 not solved, otherwise | `YEAR Day NN Part 2 WIP` |

The message is exactly that one line. Never add a body, trailers or attribution (no `Co-Authored-By`) unless the user instructs it.

## 7. Update the root README.md

Set the status on the `[Day DAY]` line under `## YEAR Event`:

| State | Status |
|-------|--------|
| Both parts completed | `both parts solved` |
| Only Part 1 completed | `part one solved` |
| Neither | `neither part solved` |

If the line is missing, stop and tell the user.

## 8. Commit

- Stage `YEAR/Day NN/`, the root `README.md` and the other files the user chose to include.
- Make sure nothing the user excluded is committed, even if it was already staged.
- Never commit files that likely contain secrets.
- If there is nothing to commit, say so.
- Commit on the current branch. Do not push or create a branch.

## 9. Report

List the status of each part, the commit message and any files left uncommitted. Nothing else.
