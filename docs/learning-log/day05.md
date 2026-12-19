# Day 05 — Git and GitHub

**Status: Partially completed** (repository exists; Stage 1 files not yet committed — committing/pushing is your manual action)

## Objective
Initialise Git, create a GitHub repository, and use status/add/commit/push safely.

## Concepts learned
- `git status` shows changed/untracked files; `git add` stages them; `git commit` saves a snapshot; `git push` uploads (only when *you* choose).
- `.gitignore` must exclude `.venv/`, `__pycache__/` and **`.env`** — secrets are never committed.
- A folder containing its own `.git` inside another repo becomes a gitlink — decide deliberately how to handle the nested repo (see Remaining).

## Files created or updated
- `docs/learning-log/day05.md` (this file, Stage 1)
- Existing `.gitignore` verified: contains `.venv/`, `__pycache__/`, `.env` ✅

## Practical activity / test results (actually run in Stage 1, project repo)
- `git log --oneline -3`: `e5fcc96 Merge branch 'main' …`, `0c3698f Initial commit`, `3c9be1f Add files via upload`.
- Remote `origin`: `https://github.com/MOHANASUNDARAM12345/AI-PROJECT.git` (name only; no push performed by me).
- `git status --short` listed the working files as untracked except committed `app.py`; **`.env` did NOT appear** — it is correctly ignored ✅.
- Parent repo note: `AI_SESSION` recorded this folder as a gitlink (`160000`) because of its nested `.git`; its content is not stored in the parent repo.

## What I learned
Checking `git status` *before* committing is the safety step that proves `.env` stays out — and nested repos need an explicit decision, not an accidental commit.

## New-GitHub-plan update (Stage 0 audit, verified)
- Both the nested project repo and the parent `AI_SESSION` repo point `origin` at https://github.com/MOHANASUNDARAM12345/AI-PROJECT.git. A read-only `git ls-remote` returned **no refs (exit 0) — the GitHub repository is currently empty**.
- Nested repo: branch `main` @ `e5fcc96`, only 2 tracked files (`app.py`, `mohan_clg_of_university/app.py`); all current work is untracked. Parent repo still records this folder as a broken gitlink (no `.gitmodules`). **Do not push either repo as-is** — a staged-commit plan for the empty repo is prepared in the Git stage (Stages 7–8) and every add/commit/push needs explicit approval with the exact file list shown first.

## Remaining tasks
- [ ] Requires your manual action (after the Stage 7/8 plan is approved): stage + commit in meaningful groups, then push (I will not push without separate explicit approval).
- [ ] Decide with me later: keep nested repo, convert to a normal folder in one repo, or make it a proper submodule with `.gitmodules`.
