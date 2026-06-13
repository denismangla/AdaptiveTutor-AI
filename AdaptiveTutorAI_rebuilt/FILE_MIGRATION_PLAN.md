# FILE MIGRATION PLAN

## KEEP
- `adaptive_tutor/curriculum/*` — useful fixed curriculum ideas and cognitive-level taxonomy.
- `adaptive_tutor/adaptive/question_memory.py` — core duplicate-prevention logic.
- `adaptive_tutor/adaptive/rule_engine.py` — deterministic adaptive decision rules.
- `adaptive_tutor/evaluation/*` — answer evaluation patterns and grading utilities.
- `adaptive_tutor/storage/*` — persistence patterns for local prototype state.

## MODIFY
- `adaptive_tutor/ai/service.py` — convert into a safe AI content service with fallback guarantees.
- `adaptive_tutor/llm/ollama_client.py` — make connectivity probing and failure handling non-fatal.
- `adaptive_tutor/analytics/*` — strengthen weak-topic detection and progress reporting.
- `adaptive_tutor/app.py` — remove GUI-first control flow.

## MERGE
- curriculum + progression + roadmap logic — merge into one deterministic curriculum service.
- evaluation + analytics — merge orchestration into backend API responses where appropriate.

## DELETE
- Tkinter UI modules — replaced by React.
- AI-driven roadmap control code — violates the required architecture.
- Any duplicate UI/state files that only supported the old desktop flow.

## REPLACE
- `main.py` entrypoint — replace with FastAPI server bootstrapping.
- frontend layer — replace Tkinter with React + Vite + Tailwind.
- old AI call sites — replace direct exception-prone usage with centralized backend endpoints.

## Why
The project needed a rule-first adaptive flow, modern UI, and safe fallback behavior. The old stack mixed presentation, control logic, and LLM calls too tightly. The new structure cleanly separates deterministic learning decisions from AI-generated educational content.
