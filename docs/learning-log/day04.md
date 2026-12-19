# Day 04 — Functions, Lists, Dictionaries and Files

**Status: Completed** (`data/faq.md` in Stage 1; `faq_reader.py` created and run in Stage 4)

## Objective
Use functions, lists, dictionaries and file handling (with `pathlib`) to read FAQ questions and answers.

## Concepts learned
- **Function:** a reusable block with input and output. Example here: `get_answer(question)` — input: the user's question (str); output: the answer (str).
- **List:** keyword lists in `chatbot_logic.py`, e.g. `["exam", "timetable", "result"]`.
- **Dictionary:** the agent timetable in `agent_demo.py`, e.g. `{"Mon": 1, "Tue": 0, ...}`; also the ML `models` dict.
- **File handling:** `open("study_plan.txt", "w")` in `agent_demo.py`; reading files should use `pathlib.Path` for safe, OS-independent paths.
- **pathlib:** `Path(__file__).parent / "data" / "faq.md"` avoids hard-coded `C:\...` paths.

## Files created or updated
- `data/faq.md` — new in Stage 1: 9 FAQ sections extracted **only** from existing `chatbot_logic.py` answers (College Overview, Departments, Library, Transportation, Hostel, Training & Placement, Examination, Admission, Contact). Facts not in the source (library hours, late-book fine, phone/email) are explicitly marked "not specified" rather than invented.
- `docs/learning-log/day04.md` (this file)
- Existing (reused): `chatbot_logic.py` holds the same content as if/elif branches today.

## Practical activity / test results
- `data/faq.md` sections counted: 9 (≥ 7 required) ✅
- Source check: every section traces to a `get_answer()` branch in `chatbot_logic.py` ✅

## What I learned
Moving answers out of code into `faq.md` means a teacher/non-coder can correct a fact (e.g. add real library hours) without touching Python — `faq_reader.py` will load it with `pathlib` in a later stage.

## Stage 4 update (approved & verified)
- Created `experiments/python_basics/faq_reader.py`: builds the path with `pathlib` (`Path(__file__).resolve().parents[2] / "data" / "faq.md"`), parses `## ` headings into `{heading: text}`. Run output: "Found 9 FAQ sections" with all 9 headings ✅ (works from any current directory).

## Remaining tasks
- [x] `faq_reader.py` with `pathlib` created and run (Stage 4).
- [ ] Requires your manual action: supply verified library hours / fine / contact details if you want them added — I will not invent them.
