# CampusSphere AI – Intelligent College Information Assistant

> Your Campus. Your Information. One Intelligent Assistant.

A College FAQ Helper built as a Day 1–12 learning project by a 2nd-year B.Tech
Information Technology student. It answers college questions — library, transport,
hostel, training & placement, examinations, admissions and contact — **only from
approved FAQ information**, and says “information not available” instead of
inventing facts (hours, fines, fees, phone numbers, dates…).

**Repository:** https://github.com/MOHANASUNDARAM12345/AI-PROJECT.git
**Deployment status:** local development only — nothing is deployed yet.

## Features (implemented and tested unless stated otherwise)

- **Web assistant (Flask)** — Home (hero, search, category cards, how-it-works),
  AI Assistant page with suggested questions, College Information (9 categories),
  Features, About and Contact pages. Responsive, accessible layout.
- **CLI chatbot** — the same shared answer logic in a terminal loop
  (`app.py`, type `bye` to exit). CLI and web answers are identical.
- **Honest answers** — specific topics beat generic ones (e.g. “college phone
  number” reaches Contact); unsupported specifics (library hours/fines, bus
  timings, hostel fees) return a clear “not available” with the official website.
- **Optional Gemini grounding (off by default, live-unverified)** —
  `gemini_service.py` can answer from the matched `data/faq.md` section via the
  Gemini Interactions API, falling back to the rule-based answer on *every*
  failure. Mocked tests pass; a live call has **not** been performed (see
  Configuration). It is not advertised on the Features page until live-verified.
- **Learning experiments** — Python basics, a hand-written K-Means, scikit-learn
  classifiers/clustering with real recorded scores, an agent demo with human
  approval, and Gemini API scripts. See `experiments/` and `docs/learning-log/`.

## Architecture

```
Browser / Terminal
      │
  web_app.py (Flask routes) ──POST /chat──┐
  app.py (CLI loop) ──────────────────────┤
                                          ▼
                        gemini_service.get_answer_with_fallback()
                          │ (only if GEMINI_ENABLED=1, key set,
                          │  FAQ section matched, detail supported)
                          ▼
              Gemini Interactions API ──► grounded text or None
                          │ None on any failure
                          ▼
              chatbot_logic.get_answer()      (rule-based, always available)
                          ▲
              data/faq.md (grounding source, parsed by gemini_service)
```

## Project structure

```
mohan_clg_of_university/
├── app.py                  # CLI chatbot entry point
├── web_app.py              # Flask entry point (all routes)
├── chatbot_logic.py        # shared rule-based FAQ answers
├── gemini_service.py       # optional Gemini grounding + fallback
├── requirements.txt
├── .env.example            # env var NAMES only (no values)
├── .gitignore              # ignores .env, .venv/, __pycache__/
├── data/faq.md             # approved FAQ knowledge base (9 sections)
├── templates/              # base, index, assistant, info, about, features, contact
├── static/                 # style.css, js/chat.js
├── experiments/
│   ├── python_basics/      # basics.py, rules_bot.py, faq_reader.py
│   ├── machine_learning/   # ml_fruit_algorithms.py, ml_groups.py
│   ├── agent_demo/         # agent_demo.py (human-approval loop)
│   └── api_testing/        # Gemini API experiment scripts
├── tests/                  # test_app.py, test_gemini_service.py
└── docs/
    ├── learning-log/       # day01.md … day12.md (status + real test results)
    ├── project-workflow/   # pdlc.md, sdlc.md, ai-dlc.md
    ├── team.md  ai-use.md  README.md
```

## Getting started

Prerequisites: Python 3.14 (developed/tested on 3.14.6) and Git. No API key is
needed for the default (rule-based) experience.

```powershell
cd mohan_clg_of_university
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Web app → http://127.0.0.1:5000/
.venv\Scripts\python web_app.py

# CLI chatbot (another terminal / instead of the web app)
.venv\Scripts\python app.py
```

> Run the **Flask** app from `web_app.py` — `app.py` is the terminal chatbot
> and waits for typed input instead of starting a website.

## Configuration

Copy `.env.example` to `.env` **yourself** only if you want the optional Gemini
mode. Never commit `.env` (it is git-ignored) and never share its values.

| Variable | Purpose | Default in code |
|---|---|---|
| `GEMINI_API_KEY` | Your Gemini API key (owner-managed) | — (Gemini stays off without it) |
| `GEMINI_MODEL` | Model ID, e.g. `gemini-3.5-flash-lite` | `gemini-3.5-flash-lite` |
| `GEMINI_ENABLED` | Set `1` to enable Gemini grounding | `0` (off) |
| `FLASK_HOST` / `FLASK_PORT` / `FLASK_DEBUG` | Dev-server binding (defaults `127.0.0.1` / `5000` / off) | localhost, debugger off |

**To manually test Gemini live:** create your own key, put it and
`GEMINI_ENABLED=1` in your local `.env` yourself, run the app, ask the Day 9
test questions (`docs/learning-log/day09.md`), and record the results. Until
that manual test is done, Gemini support is *implemented and mock-tested, not
live-verified*.

## Testing

```powershell
.venv\Scripts\python tests\test_app.py            # routes, chat, precedence, CLI, security headers
.venv\Scripts\python tests\test_gemini_service.py  # mocked HTTP — no network, no real key
```

## Security notes

- `.env` is git-ignored; secret-shape scans of the tree and Git history found
  no committed secrets. All credentials are owner-managed (see Day 10 log).
- The dev server binds `127.0.0.1` with the debugger off by default and sends
  `nosniff` / `X-Frame-Options` / CSP / `Referrer-Policy` headers.
- **Before any hosting:** add CSRF protection to the chat form (deferred —
  accepted risk for localhost-only use), use a production server, and set
  secrets as host environment variables. This project also lives under a
  OneDrive-synced folder by default — consider moving it before adding secrets.

## Documentation

- Day 1–12 learning log: `docs/learning-log/day01.md` … `day12.md`
  (each states its status and records *actual* test output).
- Team: `docs/team.md` · AI-use disclosure: `docs/ai-use.md`
- Life cycles: `docs/project-workflow/pdlc.md`, `sdlc.md`, `ai-dlc.md`

## Known limitations

- Live Gemini behaviour unverified (manual enable + test pending, above).
- A stale duplicate `mohan_clg_of_university/app.py` and an unreferenced old
  `templates/static/style.css` remain from earlier stages — cleanup needs an
  explicit approval stage; they are not used by the running app.
- Library hours/fines, bus timings, hostel fees and contact phone/email are
  **not** in the approved FAQ — the app says so and links to https://jjcet.ac.in/.
