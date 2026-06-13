from __future__ import annotations

from collections import Counter, defaultdict
from typing import Any

from .curriculum import CognitiveLevels, get_topic, get_topics

def compute_dashboard(student: dict[str, Any]) -> dict[str, Any]:
    mastery = student.get("topic_mastery", {})
    mastery_cards = []
    for topic in get_topics():
        topic_id = topic["id"]
        levels = mastery.get(topic_id, {})
        overall = round(sum(levels.get(level, 0.0) for level in CognitiveLevels) / len(CognitiveLevels), 1)
        mastery_cards.append({
            "topic_id": topic_id,
            "topic_name": topic["name"],
            "overall": overall,
            "levels": {level: round(levels.get(level, 0.0), 1) for level in CognitiveLevels},
            "difficulty": topic["difficulty"],
        })

    weak_topics = detect_weak_topics(student)
    recommendations = build_recommendations(student, weak_topics)
    recent_activity = list(reversed(student.get("attempt_history", [])[-8:]))
    confidence_trends = _confidence_trends(student)
    progress = {
        "completed_sessions": len(student.get("session_history", [])),
        "total_attempts": len(student.get("attempt_history", [])),
        "average_accuracy": _average_accuracy(student),
        "overall_mastery": round(sum(card["overall"] for card in mastery_cards) / max(len(mastery_cards), 1), 1),
    }
    return {
        "mastery_cards": mastery_cards,
        "weak_topics": weak_topics,
        "recommendations": recommendations,
        "recent_activity": recent_activity,
        "confidence_trends": confidence_trends,
        "progress": progress,
    }

def detect_weak_topics(student: dict[str, Any]) -> list[dict[str, Any]]:
    mastery = student.get("topic_mastery", {})
    attempt_history = student.get("attempt_history", [])
    by_topic = defaultdict(list)
    for attempt in attempt_history:
        by_topic[attempt.get("topic_id")].append(attempt)

    weak = []
    for topic in get_topics():
        topic_id = topic["id"]
        attempts = by_topic.get(topic_id, [])
        levels = mastery.get(topic_id, {})
        low_level_scores = [levels.get(level, 0.0) for level in CognitiveLevels if levels.get(level, 0.0) < 60]
        failed_recently = sum(1 for item in attempts[-5:] if not item.get("correct"))
        hint_usage = sum(1 for item in attempts[-5:] if item.get("hint_used"))
        low_confidence = sum(1 for item in attempts[-5:] if item.get("inferred_confidence") == "Low")
        if low_level_scores or failed_recently >= 2 or hint_usage >= 2 or low_confidence >= 2:
            weak.append({
                "topic_id": topic_id,
                "topic_name": topic["name"],
                "reasons": _weak_reasons(low_level_scores, failed_recently, hint_usage, low_confidence),
            })
    return weak

def build_recommendations(student: dict[str, Any], weak_topics: list[dict[str, Any]]) -> list[str]:
    recommendations = []
    if weak_topics:
        recommendations.append(f"Revise {weak_topics[0]['topic_name']} first.")
    mastery = student.get("topic_mastery", {})
    weakest_topic = None
    weakest_score = 101.0
    weakest_level = "Recognition"
    for topic_id, levels in mastery.items():
        for level, score in levels.items():
            if score < weakest_score:
                weakest_score = score
                weakest_topic = topic_id
                weakest_level = level
    if weakest_topic:
        topic_name = get_topic(weakest_topic)["name"]
        recommendations.append(f"Practice {topic_name} at {weakest_level} level.")
    if len(recommendations) < 2:
        recommendations.append("Continue the current topic and aim for a high-confidence correct answer.")
    return recommendations[:3]

def _weak_reasons(low_scores: list[float], failed_recently: int, hint_usage: int, low_confidence: int) -> list[str]:
    reasons = []
    if low_scores:
        reasons.append("Low mastery on one or more cognitive levels")
    if failed_recently >= 2:
        reasons.append("Repeated recent failures")
    if hint_usage >= 2:
        reasons.append("Frequent hint usage")
    if low_confidence >= 2:
        reasons.append("Repeated low-confidence responses")
    return reasons

def _confidence_trends(student: dict[str, Any]) -> list[dict[str, Any]]:
    counts = Counter(item.get("inferred_confidence", "Medium") for item in student.get("attempt_history", []))
    return [{"name": label, "value": counts.get(label, 0)} for label in ["Low", "Medium", "High"]]

def _average_accuracy(student: dict[str, Any]) -> float:
    attempts = student.get("attempt_history", [])
    if not attempts:
        return 0.0
    return round(sum(100 if item.get("correct") else 0 for item in attempts) / len(attempts), 1)

def compute_analytics(student: dict[str, Any]) -> dict[str, Any]:
    attempts = student.get("attempt_history", [])
    by_index = []
    mastery_trends = []
    correct_count = 0
    for idx, item in enumerate(attempts, start=1):
        if item.get("correct"):
            correct_count += 1
        by_index.append({"index": idx, "accuracy": round(correct_count / idx * 100, 1)})
        mastery_trends.append({
            "index": idx,
            "mastery": round(item.get("mastery_after", {}).get(item.get("cognitive_level"), 0.0), 1),
        })

    weak = detect_weak_topics(student)
    progress = {
        "attempts": len(attempts),
        "sessions": len(student.get("session_history", [])),
        "accuracy": _average_accuracy(student),
    }
    return {
        "accuracy_trends": by_index,
        "mastery_trends": mastery_trends,
        "weak_concepts": weak,
        "learning_progress": progress,
        "confidence_distribution": _confidence_trends(student),
    }
