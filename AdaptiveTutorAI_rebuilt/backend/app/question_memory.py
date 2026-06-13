from __future__ import annotations

import hashlib
import re
from difflib import SequenceMatcher
from typing import Any

def normalize_text(text: Any) -> str:
    return " ".join(re.sub(r"[^a-z0-9\s]", " ", str(text).lower()).split())

def question_hash(payload: dict[str, Any]) -> str:
    body = "|".join([
        normalize_text(payload.get("topic_id", "")),
        normalize_text(payload.get("concept_name", "")),
        normalize_text(payload.get("cognitive_level", "")),
        normalize_text(payload.get("question_type", "")),
        normalize_text(payload.get("prompt", "")),
        normalize_text(" ".join(payload.get("options", []))),
        normalize_text(payload.get("answer", "")),
    ])
    return hashlib.sha256(body.encode("utf-8")).hexdigest()

def similarity(left: str, right: str) -> float:
    return SequenceMatcher(None, left, right).ratio()

class QuestionMemory:
    def __init__(self, threshold: float = 0.88) -> None:
        self.threshold = threshold

    def is_duplicate(self, history: list[dict[str, Any]], candidate: dict[str, Any]) -> bool:
        candidate_prompt = normalize_text(candidate.get("prompt", ""))
        candidate_options = normalize_text(" ".join(candidate.get("options", [])))
        candidate_hash = question_hash(candidate)
        for item in history[-60:]:
            if item.get("question_hash") == candidate_hash:
                return True
            if similarity(candidate_prompt, normalize_text(item.get("prompt", ""))) >= self.threshold:
                return True
            if candidate_options and similarity(candidate_options, normalize_text(" ".join(item.get("options", [])))) >= self.threshold:
                return True
        return False

    def record(self, history: list[dict[str, Any]], candidate: dict[str, Any]) -> dict[str, Any]:
        record = {
            "question_hash": question_hash(candidate),
            "topic_id": candidate.get("topic_id", ""),
            "concept_name": candidate.get("concept_name", ""),
            "cognitive_level": candidate.get("cognitive_level", ""),
            "question_type": candidate.get("question_type", ""),
            "prompt": candidate.get("prompt", ""),
            "options": candidate.get("options", []),
            "created_at": candidate.get("created_at"),
        }
        history.append(record)
        return record
