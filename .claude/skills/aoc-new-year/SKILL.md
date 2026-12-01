---
name: aoc-new-year
description: Start a new Advent of Code year - create YYYY/ with requirements, Python version and venv, update ignores and the root README, then add Day 01. Use when the user asks to add, start or set up a new AoC year or event.
argument-hint: "[YYYY]"
---

# /aoc-new-year

The no-hints rule in AGENTS.md applies.

## 1. Work out the target

- `YEAR` = the argument, else one more than the newest `YYYY/` folder.
- `PREV` = the newest existing year folder below `YEAR`.
- Stop if `YEAR/` already exists. Never overwrite.

## 2. Create the year folder

1. Create `YEAR/`.
2. Copy `PREV/requirements.txt` to `YEAR/requirements.txt` unchanged.
3. Write `YEAR/.python-version` with the latest stable CPython as `X.Y`:
   - Run `uv python list --only-downloads`.
   - Consider only `cpython-…` lines without `+freethreaded`.
   - Of those, take the highest version with no `a`, `b` or `rc` suffix. For example, `cpython-3.15.2-…` is written as `3.15`.

## 3. Create the venv

```
uv --directory YEAR venv
uv --directory YEAR pip install --only-binary :all: -r requirements.txt
```

If the install fails because a pinned package has no prebuilt build for that Python, stop. Report which packages failed and ask the user what to do. Do not change the pins on your own.

## 4. Update the ignores

- **Git:** `.gitignore` already ignores `.venv/` at any depth. Check that `git check-ignore YEAR/.venv` prints the path. Only edit `.gitignore` if it doesn't.
- **IntelliJ:** in `.idea/advent-of-code.iml`, add the line below next to the other `excludeFolder` entries, unless it is already there:

  ```
  <excludeFolder url="file://$MODULE_DIR$/YEAR/.venv" />
  ```

## 5. Update the root README.md

Add an empty `## YEAR Event` section directly above the previous newest `## ... Event` section.

## 6. Add Day 01

Run `/aoc-new-day YEAR 1`. Other agents follow `.claude/skills/aoc-new-day/SKILL.md`. That skill adds the Day 1 line to the new section.

## 7. Report

List what was created, the Python version, and the installed package versions (`uv --directory YEAR pip freeze`).
