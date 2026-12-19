# Day 07 — Flask Web Application

**Status: Completed** (Flask app verified working in Stages 1–3; it lives in `web_app.py`, not `app.py` — see below)

## Objective
Understand Flask installation, `app.py`, routes, pages and the local server at http://127.0.0.1:5000.

## Concepts learned
- **Flask** turns Python functions into web pages via **routes**: `@app.route("/")` maps a URL to a function.
- `render_template("index.html", ...)` fills an HTML page with values.
- Dev server: `app.run(debug=True)` — run the Flask file, open http://127.0.0.1:5000.
- ⚠️ In this project **`app.py` is the CLI chatbot** (terminal `input()` loop). **The Flask app is `web_app.py`.** Running `app.py` will wait for terminal input, not start a website.

## Files created or updated
- `docs/learning-log/day07.md` (this file, Stage 1)
- Existing (reused, not modified): `web_app.py` (Flask: `/`, `POST /chat`, `/about`), `chatbot_logic.py`, `templates/index.html`, `static/`, `requirements.txt` (`flask==3.1.3`).

## Practical activity / test results (actually run via Flask test client, Stage 1 — no server left running)
| Request | Result |
|---|---|
| `GET /` | 200, home page HTML |
| `GET /about` | 200, inline HTML "About JJCET" |
| `POST /chat` "What are the library facilities?" | 200, LIBRARY answer |
| `POST /chat` unknown question | 200, "INFORMATION NOT AVAILABLE" |
| `POST /chat` empty question | 200, blank answer section |

## What I learned
Routes are just URL→function mappings, and I can test them safely with Flask's test client without opening a browser or a long-running server.

## Stage 3 update (approved & verified)
- New templates: `base.html`, `index.html` (hero + categories + how-it-works), `assistant.html`, `info.html`, `about.html`, `features.html`, `contact.html`. `/about` is now a template (no longer inline HTML); new routes `/assistant`, `/info`, `/features`, `/contact`. `POST /chat` contract unchanged; it now renders `assistant.html`.
- Test-client results (Stage 3): `/`, `/assistant`, `/info`, `/features`, `/about`, `/contact`, `/static/style.css`, `/static/js/chat.js` all **200**; chat tests for bus/hostel/library/unknown/bypass all correct; all 9 info anchors present.

## Remaining tasks
- [x] Stage 3 (approved): proper templates + routes; CSS serving fixed in Stage 2.
- [ ] Manual check by you: run `.venv\Scripts\python web_app.py`, open http://127.0.0.1:5000 in a browser (visual check, incl. phone width).
