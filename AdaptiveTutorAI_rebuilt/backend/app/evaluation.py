from __future__ import annotations

import re
from difflib import SequenceMatcher
from typing import Any

def normalize(text: str) -> str:
    return " ".join(re.sub(r"[^a-z0-9\s]", " ", text.lower()).split())

def exact_match(left: str, right: str) -> bool:
    return normalize(left) == normalize(right)

def semantic_similarity(left: str, right: str) -> float:
    l = normalize(left)
    r = normalize(right)
    if not l or not r:
        return 0.0
    return SequenceMatcher(None, l, r).ratio()

def evaluate_answer(question: dict[str, Any], answer: str) -> dict[str, Any]:
    qtype = question.get("question_type", "short_answer")
    correct_answer = str(question.get("answer", ""))
    user_answer = str(answer or "").strip()

    if qtype in {"mcq", "true_false"}:
        correct = exact_match(user_answer, correct_answer)
        score = 100.0 if correct else 0.0
    elif qtype == "short_answer":
        sim = semantic_similarity(user_answer, correct_answer)
        correct = sim >= 0.62
        score = round(sim * 100, 1)
    elif qtype in {"scenario", "code_analysis"}:
        sim = semantic_similarity(user_answer, correct_answer)
        rubric = " ".join(question.get("rubric", []))
        rubric_hit = semantic_similarity(user_answer, rubric)
        correct = max(sim, rubric_hit) >= 0.55
        score = round(max(sim, rubric_hit) * 100, 1)
    else:
        correct = exact_match(user_answer, correct_answer)
        score = 100.0 if correct else 0.0

    return {
        "correct": correct,
        "score": score,
        "similarity": round(semantic_similarity(user_answer, correct_answer) * 100, 1),
        "correct_answer": correct_answer,
        "user_answer": user_answer,
        "improvement_suggestion": _suggest_improvement(question, correct, score),
    }

def _suggest_improvement(question: dict[str, Any], correct: bool, score: float) -> str:
    concept = question.get("concept_name", "the concept")
    if correct:
        return f"Good work. Try a harder question on {concept} next."
    if score >= 60:
        return f"Your answer is close. Refine the wording and make sure {concept} is described precisely."
    return f"Review the definition and one simple example of {concept} before trying again."
