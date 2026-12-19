# AI-DLC — AI Development Life Cycle

**Status: Partially completed** (this document + Stage 1 executed under this workflow)

## The AI-DLC loop used here
1. **Inception with AI:** AI inspects and *proposes* (structure, design, plan) — it does not start rewriting. The student approves the stage.
2. **Construction with AI:** AI produces a small, bounded change (Stage 1: documentation + `data/faq.md` only; no Flask code touched).
3. **Human review & approval:** the student reads the result, runs/checks tests, and decides whether to commit (Day 11 checklist). Nothing is pushed or deployed by the AI.
4. **Operations:** the student runs, demonstrates and maintains the app; AI help is disclosed in `docs/ai-use.md`.
5. Repeat per stage with recorded test results (`docs/learning-log/`).

## Bolt-based development (context)
Tools like Bolt.new generate a whole app from one prompt ("Bolt-based development"). That speeds up *prototyping*, but for a graded, explainable student project the generated code still needs the loop above: understand it, test it, secure it (Day 10), and be able to explain every part yourself. Speed of generation ≠ correctness.

## Rules honoured in Stage 1
Inspect before editing · reuse working code · no duplicate files without reason · no invented facts/scores/names · secrets untouched · small approved stages only.
