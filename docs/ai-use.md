# AI Use Disclosure

**Status: Updated through the new-GitHub plan Stages 0–5** (honesty rule: never claim AI work that was not done, and never hide AI help that was used).

## How AI was used in this project so far
- **Existing student code (before AI-assisted stages):** CLI chatbot (`app.py`), web knowledge base (`chatbot_logic.py`), Flask app (`web_app.py`), ML experiments (`ml_fruit_algorithms.py`, `ml_groups.py`), agent demo (`agent_demo.py`), Gemini API experiment (`ask_gemini.py`).
- **AI-assisted Stage 1 (first plan, with student approval):** project inspection, running tests and recording real outputs, creating `data/faq.md` (extracted only from existing `chatbot_logic.py` answers), and writing Day 1–12 learning logs / workflow docs. No Flask/Python code was changed in that stage.
- **AI-assisted later stages (each separately approved by the student):** CampusSphere templates/CSS/routes (Stage 3), experiments + tests (Stage 4), honest-fallback upgrade (Stage 5), then under the new-GitHub plan: Priority-1 fixes (shared `get_answer`, precedence, CLI sync), security audit + fixes (localhost/debug defaults, headers, error sanitising), Gemini grounding service (implemented, opt-in, mock-tested), and this documentation refresh. The student reviewed test evidence at every stage.
- **Not used:** no API key was created, read, requested or printed; no `.env` contents were opened; **no live Gemini API call was made** (mocked HTTP only); no push/deploy was performed.

## Human responsibility
The student reviews AI-generated documentation and any future AI-generated code using the Day 11 checklist (read the diff, check for secrets, run it, test edge cases, explain it back), owns all credentials, and decides what is committed, pushed or deployed.

## Known limitations recorded honestly
- Gemini grounding is implemented and mock-tested but **not live-verified** (owner must enable it with their own key and test manually).
- CSRF protection is deferred (accepted for localhost-only use; required before hosting).
- A stale duplicate `mohan_clg_of_university/app.py` and unreferenced `templates/static/style.css` remain pending an approved cleanup stage.
