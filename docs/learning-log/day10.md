# Day 10 — API and Secret Management

**Status: Partially completed** (concepts + existing safe pattern documented; all secret handling remains your manual action)

## Objective
Understand APIs, HTTP requests/responses, status codes and environment variables — without ever exposing a key.

## Concepts learned
- **API:** one program asking another (e.g. this project → Gemini) over HTTP.
- **HTTP request:** method + URL + headers + JSON body. **Response:** status code + body. Common codes: `200` OK, `400` bad request, `401/403` key problem, `429` rate limit, `500` server error.
- **Environment variables:** secrets/config read via `os.getenv("GEMINI_API_KEY")` from a local `.env` file that is **git-ignored**, with `.env.example` documenting the variable *names only* (no values).
- Safe pattern (already in `ask_gemini.py`): if the key is missing, exit with a clear message — never crash with a traceback showing secrets, never hard-code the key in code.

## Files created or updated
- `docs/learning-log/day10.md` (this file, Stage 1)
- Existing (reused, not modified, `.env` never read): `ask_gemini.py`, `.env.example`, `.gitignore` (contains `.env` ✅), `requirements.txt` (`requests`, `python-dotenv`).

## Test results (Stage 1)
- `git status` did **not** list `.env` ✅ (ignored, not tracked).
- `.env.example` lists `GEMINI_API_KEY=` (empty) and `GEMINI_MODEL=` — names only, no secret printed by me.
- ⚠️ Note for you to check manually: the model name in `.env.example` differs from the defaults inside `ask_gemini.py`. Verify which model name your provider actually accepts — I did not read `.env` or call the API in Stage 1.
- `ask_gemini.py` was **not run** in Stage 1 (it would use your key/quota).

## What I learned
The key pattern is: `.env` (local, ignored) → `os.getenv` → header, with a friendly exit when missing. The code must never contain, print or commit the value.

## Stage 4 (new-GitHub plan) update — verified from official docs, implemented behind opt-in
- Official docs checked (read-only): Interactions API (`v1beta/interactions`) is GA/recommended; `generateContent` legacy-but-supported. **Both** `gemini-4-hydrogen` (.env.example) and `gemini-3.5-flash-lite` (code default) are listed supported model IDs — availability for a specific key/project still needs your live/manual check.
- `gemini_service.py` implements the pattern safely: `GEMINI_ENABLED` opt-in (default `0`, now also in `.env.example`), key only in the `x-goog-api-key` header, `store=false`, 30s timeout, **no response-body printing** — non-200/timeout/parse errors silently fall back to rule-based answers. Mocked tests: `tests/test_gemini_service.py` PASS. No live call was made.

## Security-fix stage (approved & verified — after Stage 3 audit FAILs)
- `web_app.py` run defaults fixed: `host=os.getenv("FLASK_HOST", "127.0.0.1")`, `debug=os.getenv("FLASK_DEBUG", "0") == "1"` (was `0.0.0.0` + `debug=True`). Real server run verified: HTTP 200 on 127.0.0.1:5000.
- Security headers added via `after_request`: `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, CSP `default-src 'self'; style-src 'self'; script-src 'self'`, `Referrer-Policy: no-referrer` (verified on the live response).
- API scripts sanitised: `sys.exit(reply.text)` / raw exception printing replaced with generic status-only messages in `ask_gemini.py` (both copies) and `gemini_generatecontent.py`.
- Tests: `test_security_defaults_and_headers` in `tests/test_app.py` PASS; full suites pass.
- **CSRF deferred (owner-approved risk acceptance):** the chat POST has no token yet — accepted for localhost-only use, **required before any deployment/hosting**.
- Still MANUAL: OneDrive-synced `.env` location decision, GitHub 2FA/visibility, `pip-audit` CVE scan, live Gemini verification.

## Remaining tasks
- [ ] Requires your manual action: create/verify your own API key, put it in `.env` yourself (`GEMINI_ENABLED=1`, model of your choice), confirm live behaviour.
- [x] Stage 4: grounded prompt wired via `gemini_service.py` with missing-key/failure fallback (mock-tested; live test pending above).
