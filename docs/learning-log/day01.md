# Day 01 — AI Fundamentals

**Status: Partially completed** (this log written in Stage 1; diagram/activity completed as written explanation below)

## Objective
Understand AI, ML, Deep Learning, Generative AI, LLMs and AI Agents, and how they relate to this College FAQ Helper.

## Concepts learned
- **Artificial Intelligence (AI):** software that performs tasks needing human-like judgement — recognising, predicting or generating.
- **Machine Learning (ML):** AI that learns patterns from data instead of hand-written rules. Used in this project in `ml_fruit_algorithms.py`.
- **Deep Learning:** ML with multi-layer neural networks; powers speech, image and language models.
- **Generative AI:** AI that *creates* new text/images/code (e.g. an LLM writing an answer).
- **Large Language Model (LLM):** a generative model trained on huge text collections; the Gemini API experiment in `ask_gemini.py` uses one.
- **AI Agent:** an LLM/program with a goal, tools, step-by-step checks and human approval — see `agent_demo.py` (Day 11).

## AI family diagram
```
Artificial Intelligence
├── Machine Learning
│   ├── Supervised learning (labelled data → prediction)   [Day 6 classifiers]
│   ├── Unsupervised learning (find groups)                [Day 6 clustering]
│   └── Deep Learning (neural networks)
│       └── Generative AI
│           └── Large Language Models (LLMs)
└── Rule-based systems (hand-written if/else)              [chatbot_logic.py]
└── AI Agents (goal + tools + checks + human approval)     [agent_demo.py]
```
Note: this project's web assistant today is a **rule-based** system (Day 3/4), while ML (Day 6), an LLM API call (Day 10) and an agent pattern (Day 11) are separate learning experiments.

## Five smartphone AI examples
1. Face unlock — image classification (input: camera frame → output: identity match).
2. Voice assistant — speech-to-text + language understanding (input: voice → output: action/answer).
3. Photo search ("find beach photos") — image tagging learned from examples.
4. Keyboard next-word suggestions — a language model predicting the next word.
5. Battery/health predictions and spam-call filtering — ML predicting from usage patterns.

## Input → process → output
Every AI system takes **input** (text, image, numbers), applies rules or a learned model, and produces an **output** — either a *prediction* (which class? e.g. Apple/Banana) or a *creation* (new text, e.g. an LLM answer).

## How AI can help a College FAQ Helper
Rule-based matching (today) is exact and safe but rigid. ML could rank likely FAQs; an LLM could rephrase the approved FAQ answer (Day 9 grounding) — but must never invent facts such as hours or fines that are not in `data/faq.md`.

## Files created or updated
- `docs/learning-log/day01.md` (this file, Stage 1)

## Test results
- No code test applicable; concepts checked against project files (`ml_fruit_algorithms.py`, `ask_gemini.py`, `agent_demo.py`, `chatbot_logic.py` all inspected in Stage 1).

## What I learned
AI is the big family; ML, deep learning, generative AI and agents are branches inside it — and hand-written rules are still a valid, controllable branch.

## Remaining tasks
- [ ] Add a visual diagram image if required by your teacher (text diagram above is the content).
