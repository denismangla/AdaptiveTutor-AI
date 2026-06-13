# PROJECT AUDIT

## Existing Folder Structure
- `adaptive_tutor/` package with curriculum, evaluation, adaptive logic, LLM integration, storage, and Tkinter GUI.
- `tests/` for parser, evaluation, and curriculum checks.
- Root scripts: `main.py`, `requirements.txt`.

## File Responsibilities
- `adaptive_tutor/app.py` — Tkinter application shell and state controller.
- `adaptive_tutor/gui.py` — all GUI pages and event handling.
- `adaptive_tutor/ai/service.py` — central content generation wrapper.
- `adaptive_tutor/llm/ollama_client.py` — Ollama client and JSON parsing bridge.
- `adaptive_tutor/curriculum/*` — curriculum catalog, mastery, progression, roadmap.
- `adaptive_tutor/adaptive/*` — rule engine, question memory, recommendations.
- `adaptive_tutor/evaluation/*` — MCQ / True-False / descriptive evaluation.
- `adaptive_tutor/analytics/*` — reporting and tracker logic.
- `adaptive_tutor/storage/*` — session persistence.
- `tests/*` — parser/evaluation/curriculum coverage.

## Dead Files
- `adaptive_tutor/curriculum/roadmap.py` and related roadmap-driven logic were architecturally harmful because they let AI/path generation leak into curriculum control.
- Tkinter pages became dead code after the React refactor.

## Duplicate Files
- Curriculum-level selection existed in multiple modules with overlapping responsibility.
- Question generation logic appeared in both prompt builders and fallback logic.
- UI state was duplicated between `app.py` and `gui.py`.

## Broken Modules
- `adaptive_tutor/llm/ollama_client.py` raised a connection exception when Ollama was unavailable.
- `adaptive_tutor/gui.py` called `generate_explanation()` directly from the submit flow without a safe fallback.
- UI code assumed the AI layer would always respond.
- Roadmap/progression logic was partially coupled to AI content generation.

## Runtime Issues
- If Ollama was not running, the app crashed during answer submission.
- Confidence was manually requested in the UI in earlier iterations.
- Question repetition occurred because the memory check was not enforced across all generation paths.

## Logic Issues
- AI was allowed to shape learning flow too heavily.
- Difficulty and roadmap progression were not fully deterministic.
- Mastery tracking was too weak and not sufficiently separated by cognitive level.
- Fallback content existed but did not fully guard every AI call.

## Architectural Problems
- Learning control was not properly rule-first.
- Adaptive decisions, mastery logic, and content generation were mixed.
- The GUI layer directly depended on low-level AI exceptions.

## GUI Problems
- Tkinter-based UI was not aligned with the requested modern product-grade experience.
- Manual confidence selection polluted the adaptive signal.
- Session flow did not include a full analytics/dashboard experience.

## AI Problems
- The model was used as a controller instead of a content generator.
- Lack of safe fallback handling for local Ollama outages.
- Repetition and prompt drift produced repetitive educational content.

## Question Generation Problems
- Duplicate detection was incomplete.
- Prompt structure was too weak for controlled educational generation.
- Question type and level mapping were not enforced strongly enough.

## Repetition Sources
- Reused question prompts and answer templates.
- Repeated content generation across topic and concept loops.
- Weak topic navigation logic could cycle content without adequate variation.
