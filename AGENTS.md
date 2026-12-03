# Agent instructions

## Rule: no puzzle hints (applies to everything in this repo)

**Never divulge, hint, or otherwise refer to possible algorithm improvements or solutions to the puzzles unless explicitly instructed to do so.**

- Read any permission as narrowly as possible. It covers only what was literally asked, in that one request. It does not carry over to later requests, the other part, or other days. The user cannot unsee a hint.
- "Find the bug that ..." means locate and describe that bug only. Do not fix it unless asked to fix it. When asked to fix something, change only what is needed for that fix.
- When asked to run a solution, report its output and errors verbatim and nothing else: no remarks on runtime, performance, or approach.
- Never start review or simplification commands or skills (for example `/code-review`, `/simplify`) on your own. Only the user runs them; when they do, the request is the permission.
- This covers everything you produce: chat replies, code comments, commit messages, and file contents.
- When unsure whether something counts as a hint, say nothing about the puzzle and ask.

## Repository layout

```
README.md                 index of every year and day, with status lines
docs/setup.md             human setup instructions (Python, uv, venvs)
YYYY/
  .python-version         Python version for that year
  requirements.txt        pinned packages for that year
  .venv/                  that year's venv (git-ignored)
  Day NN/                 two-digit day, e.g. "Day 01"
    README.md             part 1 write-up; README2.md is part 2
    part1.py, part2.py    solutions; take the input file as an argument
    input.txt             puzzle input (supplied by the user; never fetch it)
    sample1a.txt, ...     sample inputs for part 1 (sample2*.txt for part 2)
    part1-output.txt, ... recorded output of a correct run
```

Root README status phrases: `not yet started`, `part one solved`, `both parts solved`, `neither part solved`. Change a status only through a skill that does so, or when the user asks.

Never fetch puzzle text or inputs from adventofcode.com.

## Python

- Each year has its own venv. Always go through `uv`, from inside the year or day folder (or with `uv --directory <folder>`):
  - Run: `uv --directory "2026/Day 01" run part1.py input.txt`
  - Install: `uv --directory 2026 pip install -r requirements.txt`
- Never use a global `python`/`pip`, never install packages outside a year's venv, and never activate venvs.
- Solutions log to stderr.

## Procedures

| Task | Claude Code | Other agents: follow |
|------|-------------|----------------------|
| Start a new year | `/aoc-new-year [YYYY]` | [.claude/skills/aoc-new-year/SKILL.md](.claude/skills/aoc-new-year/SKILL.md) |
| Start a new day | `/aoc-new-day [YYYY] [D]` | [.claude/skills/aoc-new-day/SKILL.md](.claude/skills/aoc-new-day/SKILL.md) |
| Complete a day | `/aoc-commit-day [YYYY] [D]` | [.claude/skills/aoc-commit-day/SKILL.md](.claude/skills/aoc-commit-day/SKILL.md) |
