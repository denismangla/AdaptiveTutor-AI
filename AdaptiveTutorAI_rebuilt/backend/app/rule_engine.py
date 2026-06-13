from __future__ import annotations

from typing import Any
from .curriculum import CognitiveLevels

CONFIDENCE_ORDER = ["Low", "Medium", "High"]

def clamp(value: int, lo: int, hi: int) -> int:
    return max(lo, min(value, hi))

def advance_level(level: str, shift: int) -> str:
    try:
        index = CognitiveLevels.index(level)
    except ValueError:
        index = 0
    return CognitiveLevels[clamp(index + shift, 0, len(CognitiveLevels) - 1)]

class RuleEngine:
    def decide_next_step(self, *, correctness: bool, confidence: str, current_level: str) -> dict[str, Any]:
        confidence = confidence.title().strip()
        if confidence not in CONFIDENCE_ORDER:
            confidence = "Medium"

        if correctness and confidence == "High":
            action = "harder_question"
            shift = 1
            hint_intensity = "low"
            explanation_depth = "brief"
        elif correctness and confidence == "Medium":
            action = "same_difficulty"
            shift = 0
            hint_intensity = "low"
            explanation_depth = "standard"
        elif correctness and confidence == "Low":
            action = "reinforcement_question"
            shift = 0
            hint_intensity = "medium"
            explanation_depth = "standard"
        elif (not correctness) and confidence == "High":
            action = "misconception_explanation"
            shift = 0
            hint_intensity = "high"
            explanation_depth = "deep"
        elif (not correctness) and confidence == "Medium":
            action = "hint_and_similar_question"
            shift = -1
            hint_intensity = "medium"
            explanation_depth = "standard"
        else:
            action = "easier_question_and_detailed_explanation"
            shift = -1
            hint_intensity = "high"
            explanation_depth = "deep"

        return {
            "action": action,
            "confidence": confidence,
            "next_cognitive_level": advance_level(current_level, shift),
            "shift": shift,
            "hint_intensity": hint_intensity,
            "explanation_depth": explanation_depth,
        }

    def choose_question_type(self, cognitive_level: str, attempt_index: int = 0) -> str:
        level = cognitive_level.lower()
        if level == "recognition":
            return "mcq" if attempt_index % 2 == 0 else "true_false"
        if level == "understanding":
            return "short_answer"
        if level == "application":
            return "scenario"
        return "code_analysis"

    def mastery_gain(self, correctness: bool, confidence: str, question_type: str) -> float:
        confidence = confidence.title()
        base = {
            ("mcq", True, "High"): 10.0,
            ("mcq", True, "Medium"): 7.0,
            ("mcq", True, "Low"): 4.0,
            ("mcq", False, "High"): -6.0,
            ("mcq", False, "Medium"): -4.0,
            ("mcq", False, "Low"): -2.0,
        }
        gain = base.get((question_type, correctness, confidence), 0.0)
        if question_type in {"short_answer", "scenario", "code_analysis"}:
            gain += 1.5 if correctness else -1.5
        return gain
