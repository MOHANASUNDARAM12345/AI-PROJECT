# SDLC — Software Development Life Cycle

**Status: Partially completed** (analysis/inspection done in Stage 1; later phases are staged and need approval)

## Phases as applied to this project
1. **Analysis/Inception:** inspect the existing app before touching it — done (Stage 0 inspection: `web_app.py` Flask app, `chatbot_logic.py` rules, CSS/dependency bugs recorded in Day 7/8/6 logs).
2. **Design:** CampusSphere IA (Home / AI Assistant / College Information / About / Features / Contact), target folder structure in the root README; migration only after approval.
3. **Construction:** small approved stages — docs+FAQ → CSS/dependency fixes → CampusSphere pages → experiments/tests → honest-fallback upgrade → Priority-1 fixes → security fixes → optional Gemini service. Working code is reused, never silently overwritten. (AI-assisted development, human review at each stage — see `ai-dlc.md`.)
4. **Testing:** after each stage — app starts, routes respond, forms tested, FAQ + unknown questions tested, Python errors checked, unrelated files untouched; results recorded honestly.
5. **Deployment/Operations:** not performed. Requires the owner's manual credentials and explicit approval (Part 5 security rules).

## Quality gates
- `day09.md` test table must pass under grounding before any LLM answer is trusted.
- Day 11 five-point checklist before accepting AI-generated code.
- `.env` never committed (`git status` check, Day 5/10).
