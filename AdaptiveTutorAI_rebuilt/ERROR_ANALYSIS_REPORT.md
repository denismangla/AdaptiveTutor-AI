# ERROR ANALYSIS REPORT

## Error 1: Ollama connection failure during answer submission
- **Root Cause:** The GUI submit flow called `generate_explanation()` directly, and the Ollama client raised a connection error when the local server was unavailable.
- **Affected Files:** `adaptive_tutor/gui.py`, `adaptive_tutor/ai/service.py`, `adaptive_tutor/llm/ollama_client.py`
- **Dependencies:** `ollama` client, local Ollama runtime, Tkinter callback flow
- **Recommended Fix:** Make all AI calls safe, return fallback content on failure, and never propagate connectivity exceptions to the UI.
- **Final Fix Applied:** The backend now probes Ollama, disables it when unreachable, and automatically falls back to deterministic content.

## Error 2: UI crash path from AI exception bubbling
- **Root Cause:** The UI assumed successful AI output and did not isolate LLM failure modes.
- **Affected Files:** `adaptive_tutor/gui.py`
- **Dependencies:** Answer submission callback, explanation generation, message rendering
- **Recommended Fix:** Move exception handling into a central service layer and return safe structured payloads.
- **Final Fix Applied:** React frontend talks to a FastAPI backend that always returns a valid explanation payload.

## Error 3: Repeated question generation
- **Root Cause:** Question history was not consistently enforced across every generation path.
- **Affected Files:** `adaptive_tutor/adaptive/question_memory.py`, `adaptive_tutor/ai/service.py`
- **Dependencies:** Prompt templates, fallback generation, similarity checks
- **Recommended Fix:** Store question hashes and reject near-duplicates before serving a new item.
- **Final Fix Applied:** Question memory now checks prompt, options, topic, concept, cognitive level, and type before accepting a generated question.

## Error 4: Weak adaptive flow
- **Root Cause:** AI-generation and roadmap logic were too entangled.
- **Affected Files:** curriculum, roadmap, progression, and AI coordination layers
- **Dependencies:** Roadmap selection, mastery updates, question selection
- **Recommended Fix:** Use deterministic rules for path changes and reserve AI for content generation only.
- **Final Fix Applied:** A rule engine now decides next steps, cognitive shifts, and explanation depth.

## Error 5: Manual confidence entry
- **Root Cause:** The earlier UI asked learners to select confidence directly.
- **Affected Files:** GUI event and state layers
- **Dependencies:** Practice form, evaluation pipeline
- **Recommended Fix:** Infer confidence from observed signals instead of user selection.
- **Final Fix Applied:** Confidence is now inferred from response time, hint usage, retry count, history, and answer quality.
