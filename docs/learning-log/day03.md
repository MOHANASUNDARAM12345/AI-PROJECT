# Day 03 — Python Fundamentals

**Status: Completed** (originals plus standalone `basics.py`/`rules_bot.py` created and run in Stage 4)

## Objective
Learn variables, data types, if/else, lists and loops, then build a simple rule-based chatbot.

## Concepts learned (as used in this project)
- **Variables & data types:** `student_name = input(...).strip().title()` (str) in `app.py`.
- **Lists:** keyword lists such as `["bus", "transport", "route", "routes"]` in `chatbot_logic.py`.
- **if/elif/else:** `get_answer()` checks each category in order; the final `else` returns "INFORMATION NOT AVAILABLE".
- **Loops:** the CLI `while True:` loop in `app.py` asks questions until the user types `bye`.
- **Rule-based chatbot:** match keywords → return a fixed, approved answer. No guessing.

## Files created or updated
- `docs/learning-log/day03.md` (this file, Stage 1)
- Existing (reused, not modified): `app.py` (CLI bot: library, bus, hostel, …, `bye` exits), `chatbot_logic.py` (web version of the same rules)

## Practical activity / test results (actually run in Stage 1)
| Input | Received (first heading) |
|---|---|
| "When is the library open?" | LIBRARY FACILITIES (generic text — see Day 9) |
| "Bus pass details" | TRANSPORT FACILITIES |
| "Hostel facilities" | HOSTEL FACILITIES |
| "bye" | INFORMATION NOT AVAILABLE via `get_answer()` — but exits the CLI loop in `app.py` |
| "quantum cafeteria xyz" | INFORMATION NOT AVAILABLE |

## What I learned
A rule-based bot is `input → lowercase → keyword check (if/elif) → fixed answer`, and the `else` branch is what keeps it honest about unknown questions.

## Stage 4 update (approved & verified)
- Created `experiments/python_basics/basics.py` (variables/types/list/loop/if-else — run output verified) and `experiments/python_basics/rules_bot.py` (library/bus/hostel/hello/unknown — all answers verified). Originals in the project root were not moved or modified.

## Stage 2 (new-GitHub plan) update — Priority 1, approved & verified
- `app.py` no longer duplicates the chatbot: its 367-line copy of `get_answer` was replaced with `from chatbot_logic import get_answer` (welcome screen, name prompt, menu and `bye` loop unchanged). CLI now answers identically to the web app.
- Verified by `tests/test_app.py::test_cli_uses_shared_logic` (subprocess pipe: name → college-phone question → Sunday-library question → `bye`): CONTACT precedence ✅, honest library fallback ✅, clean exit ✅.

## Remaining tasks
- [x] Standalone basics + rules bot created and run (Stage 4).
- [x] CLI/web single shared logic (Priority 1, Stage 2).
