# Setup (Windows)

Each year folder (`2025/`, `2026/`, …) has its own Python version (`.python-version`), packages (`requirements.txt`) and virtual environment (`.venv/`, not committed). [uv](https://docs.astral.sh/uv/) manages all three.

## Install the tools

- **Python install manager (optional):** provides the global `py`/`python` commands for scripts outside this repo. Get it from https://www.python.org/downloads/windows/, then `py install 3.15`.
- **uv:** `winget install --id astral-sh.uv -e`
  - Update it with `winget upgrade astral-sh.uv`. `uv self update` does not work on a winget install.
  - Open a new terminal or restart VS Code afterwards so `uv` is on your `PATH`.
- **pip:** you never need to upgrade it. uv replaces it.

## Set up a year's venv

From the repo root, for example for 2026:

```powershell
uv --directory 2026 venv                                 # creates 2026\.venv using 2026\.python-version
uv --directory 2026 pip install -r requirements.txt     # installs the pinned packages
```

uv downloads the pinned Python version if it isn't installed.

## Run a solution

From a day folder, `uv run` finds the year's `.venv` automatically:

```powershell
cd "2026\Day 01"
uv run part1.py input.txt
uv run part1.py -d sample1a.txt                          # -d = debug logging
```

Logs go to stderr. To capture them in a file: `uv run part1.py input.txt 2> part1-output.txt`

## Update a year's packages

```powershell
uv --directory 2026 pip install --upgrade <package>
uv --directory 2026 pip freeze > 2026\requirements.txt
```

Use `--only-binary :all:` when installing on a brand-new Python. It fails cleanly instead of trying to compile packages, which needs Visual Studio build tools.

## Editors

- **VS Code:** "Python: Select Interpreter" → `<year>\.venv\Scripts\python.exe`. Switch it when you change years.
- **IntelliJ:** each year's `.venv` is excluded in `.idea/advent-of-code.iml`. Add the year's `.venv` as the project SDK when you change years.

## New year / new day

With Claude Code, run `/aoc-new-year [YYYY]` and `/aoc-new-day [YYYY] [D]`. The steps are in [.claude/skills/](../.claude/skills/), so you can also follow them by hand.
