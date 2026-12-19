# Day 11 — AI Agents and Google Antigravity

**Status: Completed** (existing `agent_demo.py` inspected, both approval cases tested, five-point checklist written, Stage 4 experiments copy verified)

## Objective
Understand an agent's goal, tools, goal-checking and human approval before any file is saved.

## How the existing example works (`agent_demo.py`, inspected — not modified)
- **Agent goal:** plan 6 study hours this week (`GOAL = 6`), max 2 hours/day, using Mon 1, Tue 0, Wed 2, Thu 1, Fri 0, Sat 3 free hours.
- **Tool:** `free_hours(day)` — the function that "looks up" the timetable.
- **Step loop:** each day, `use = min(free, remaining, 2)`; the plan grows and `remaining` shrinks.
- **Goal check:** `"goal met" if remaining == 0 else "goal NOT met"`.
- **Human approval:** `input("Save this plan? (yes/no) ")` — the plan is written to `study_plan.txt` **only** on `yes`. This is the human-in-the-loop checkpoint: the agent proposes, the person decides.
- **Google Antigravity note:** Antigravity-style agentic IDEs let an agent edit files/run commands from a goal — which is why the same discipline applies here: show the plan, get approval, then save. Review every AI-generated change before accepting it.

## Files created or updated
- `docs/learning-log/day11.md` (this file, Stage 1)
- Existing (reused): `agent_demo.py`, `study_plan.txt`

## Test results (actually run in a temp copy, Stage 1 — project files untouched)
| Case | Input | Result |
|---|---|---|
| YES | `yes` | Plan `{'Mon': 1, 'Wed': 2, 'Thu': 1, 'Sat': 2}`, "goal met", saved to `study_plan.txt` ✅ |
| NO | `no` | Same plan computed, "Nothing saved. The person decides.", no file written ✅ |

## Five-point AI code-review checklist (use before accepting AI changes)
1. **Read the diff** — every changed line makes sense and matches the request.
2. **No secrets** — no keys/passwords in code, logs or new files; `.env` untouched.
3. **Run it** — execute the changed code/tests and record the real output.
4. **Edge cases** — empty input, unknown question, missing file/key handled without crashing.
5. **Explain it back** — you can explain, in your own words, what changed and why; if not, ask before merging.

## What I learned
The agent's intelligence is the loop (goal → tool → step → check), but its safety is the approval gate: nothing is saved until a human says yes.

## Stage 4 update (approved & verified)
- Identical copy placed in `experiments/agent_demo/agent_demo.py` (hash-verified; root original untouched). Re-run there with input `no`: same plan, "goal met", nothing saved ✅.

## Remaining tasks
- [x] Copy into `experiments/agent_demo/` (Stage 4, no moves/deletes of originals).
