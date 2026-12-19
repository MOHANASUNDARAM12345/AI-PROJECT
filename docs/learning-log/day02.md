# Day 02 — Python and Development Setup

**Status: Partially completed** (setup verified on this machine; VS Code step requires your confirmation)

## Objective
Set up Python, VS Code, Git and a virtual environment, and run a first Python program.

## Concepts learned
- Python version check: `python --version`.
- A **virtual environment** (`.venv/`) isolates project packages (Flask etc.) from system Python.
- Run a program: activate `.venv`, then `python <file>.py`.
- Git is already installed — never reinstall working software.

## Files created or updated
- `docs/learning-log/day02.md` (this file, Stage 1). No setup files changed.

## Practical activity / verification (actually run, Stage 1)
- System Python: `Python 3.14.6`; project `.venv` Python: `Python 3.14.6`.
- `.venv/` folder exists in the project root.
- Flask 3.1.3 importable in `.venv` (matches `requirements.txt`).
- First-program equivalent already present: the CLI chatbot `app.py` runs with `input()`/`print()` (Day 3) — run it manually in a terminal to see the welcome screen.

## Test results
| Check | Result |
|---|---|
| `python --version` (system & `.venv`) | 3.14.6 ✅ |
| Flask in `.venv` | 3.1.3 ✅ |
| VS Code installed/opened for this folder | ⚠️ Requires your manual confirmation |

## What I learned
The venv keeps this project's Flask version separate from anything else on the machine, and version commands prove the setup instead of assuming it.

## Remaining tasks
- [ ] Requires your manual action: confirm VS Code opens this folder (`AI_SESSION\mohan_clg_of_university`) with the `.venv` interpreter selected.
