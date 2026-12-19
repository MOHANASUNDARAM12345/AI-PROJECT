# Day 08 — HTML Forms and CSS

**Status: Completed** (form, CSS fix in Stage 2, and the CampusSphere responsive redesign in Stage 3 — all verified by test client; visual browser check remains yours)

## Objective
Use HTML forms with GET/POST, CSS styling, responsive layout and validation.

## Concepts learned
- **GET** sends data in the URL (good for searches); **POST** sends data in the request body (used here for the chat form: `<form action="/chat" method="POST">`).
- A form field needs a `name` (`name="question"`) for Flask's `request.form.get("question")` to receive it.
- `required` attribute gives basic browser validation; Flask also strips whitespace and treats empty input as "no answer".
- Responsive basics: `<meta name="viewport">` + a max-width container.

## Files created or updated
- `docs/learning-log/day08.md` (this file, Stage 1)
- Existing (reused): `templates/index.html` (POST form, question/answer display), CSS currently in `templates/static/style.css`.

## Test results (Stage 1 inspection + test client)
- `POST /chat` with a library question returned the answer inside the page ✅
- Empty question returned HTTP 200 with no answer block ✅ (no crash)
- ⚠️ **Bug found in Stage 1, fixed in Stage 2 (approved):** the file Flask served, `static/style.css`, contained **Python code** (a Gemini script), while the real CSS sat in `templates/static/style.css`. Stage 2 preserved that Python script as `experiments/api_testing/gemini_generatecontent.py` and copied the real CSS into `static/style.css`. Re-test in `.venv`: `GET /static/style.css` → 200, starts with `body {`, no `import os` ✅. (The duplicate copy in `templates/static/style.css` was left untouched — delete it only in an approved cleanup.)
- Stage 3 (approved): new responsive `static/style.css` (fluid type via `clamp`, auto-fit card grid, `@media (max-width: 640px)` stacking, `prefers-reduced-motion` support), `static/js/chat.js` suggested-question chips (progressive enhancement — form still works without JS), labelled inputs, `maxlength=200`, `aria-live` answer region, skip link. Mobile layout verified in code/CSS only — **not** by browser screenshot; please eyeball it at http://127.0.0.1:5000 on your phone / browser device toolbar.

## What I learned
A form is a contract: HTML `name` → Flask `request.form` → template variable. And a stylesheet only works if it sits where `url_for('static', ...)` expects it.

## Remaining tasks
- [x] Stage 2 (approved & verified): real CSS now in `static/style.css`; Python script preserved at `experiments/api_testing/gemini_generatecontent.py`.
- [x] Stage 3 (approved & test-verified): responsive CampusSphere layout, assistant welcome/empty state, honest unknown-answer state. Visual phone-width check = your manual browser check above.
- Note (Stage 5 docs audit): the chat form uses **POST only** (no GET) — deliberate, since answers are generated server-side from form input; concepts of both methods are documented above.
- Stage 6 quality (P1 minus removals, approved & verified): custom `templates/404.html` + error handler (unknown URL → branded 404), server-side 200-character limit on `/chat` (over-long questions get a polite message; HTML `maxlength` alone is client-only). Tests: `test_error_pages_and_limits` PASS. Stale duplicates deliberately left in place per owner decision.
