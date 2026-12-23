# CampusSphere AI – System Design

## 1. Architecture Overview

CampusSphere AI is a Python Flask-based College Information Assistant for JJCET students and staff.

It uses approved FAQ information, keyword-based retrieval and optional Gemini AI integration. A database is not required for the current version.

## 2. System Flow

1. The student enters a question through the browser.
2. The Flask server receives the question through the `/chat` POST route.
3. The server validates the input and checks the 200-character limit.
4. The Gemini service checks whether Gemini is enabled and configured.
5. The system retrieves the relevant section from `data/faq.md` using keyword matching.
6. If a matching FAQ section is found and Gemini is available, only that section and the question are sent to Gemini.
7. If Gemini returns a valid answer, the answer is displayed.
8. If Gemini is disabled or fails, the system uses the rule-based answer from `chatbot_logic.py`.
9. If the question is unknown or unsupported, the system provides an honest information-not-available response.

**Important:** If no matching FAQ section is found, the Gemini API is not called.

## 3. Architecture Components

| Component | File | Responsibility |
|---|---|---|
| Web application | `web_app.py` | Flask routes, input handling and web responses |
| Terminal chatbot | `app.py` | Command-line chatbot |
| Chatbot logic | `chatbot_logic.py` | Keyword matching and rule-based answers |
| Gemini service | `gemini_service.py` | FAQ retrieval, optional Gemini API call and fallback |
| FAQ knowledge base | `data/faq.md` | Approved college FAQ information |
| Web templates | `templates/` | HTML pages |
| Styles | `static/style.css` | Website appearance |
| Chat interaction | `static/js/chat.js` | Browser chat interaction |
| Automated tests | `tests/` | Application and Gemini service tests |
| Environment template | `.env.example` | Environment variable names without secret values |
| Dependencies | `requirements.txt` | Required Python packages |

## 4. Flask Routes

| Route | Method | Responsibility |
|---|---|---|
| `/` | GET | Home page |
| `/assistant` | GET | Assistant page |
| `/chat` | POST | Receives and processes questions |
| `/info` | GET | College information |
| `/features` | GET | Features page |
| `/about` | GET | About page |
| `/contact` | GET | Contact page |

Unknown routes receive a custom 404 page.

## 5. Retrieval-Augmented Generation (RAG)

RAG means Retrieval-Augmented Generation.

The system first retrieves the relevant approved FAQ section using keyword matching. If a suitable section is found and Gemini is enabled, the retrieved section is provided to Gemini as context.

Gemini is instructed to answer using only the supplied FAQ information.

The current project uses simple keyword matching instead of a vector database because the FAQ knowledge base is small.

## 6. Failure Handling and Fallback

| Situation | System behaviour |
|---|---|
| Gemini disabled | Use rule-based answer |
| API key missing | Use rule-based answer |
| Network timeout | Use rule-based answer |
| API returns an error | Use rule-based answer |
| Invalid or empty AI response | Use rule-based answer |
| No matching FAQ section | Do not call Gemini; use rule-based answer |
| Unknown question | Show information-not-available response |
| Unsupported specific details | Do not invent information |

## 7. Design Decisions

- Python and Flask are used for a simple web application.
- Approved FAQ content is stored in `data/faq.md`.
- Keyword matching is used instead of a vector database.
- Gemini is optional and disabled by default.
- Only the relevant FAQ section is sent to Gemini.
- API keys are stored in environment variables, not source code.
- No database is required because the current version does not store student records.
- Rule-based fallback keeps the assistant useful when Gemini is unavailable.
- Unsupported college information must never be invented.

## 8. Build Route

**Selected route:** Continue with the existing Python and Flask implementation.

The current project already contains the web interface, FAQ logic, optional Gemini integration, fallback handling and automated tests.

No migration to React or Node.js is required.

## 9. Approval

Approved by: Pending teacher approval

Date: Pending