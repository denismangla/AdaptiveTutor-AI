from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any
import uuid

from .ai_service import AIService
from .analytics import compute_analytics, compute_dashboard, detect_weak_topics, build_recommendations
from .curriculum import CognitiveLevels, default_topic, get_concept, get_topic, get_topics, next_topic, topic_index
from .evaluation import evaluate_answer
from .question_memory import question_hash
from .rule_engine import RuleEngine
from .storage import Store, default_profile, sha256_text, utc_now

def _clamp(value: float, lo: float, hi: float) -> float:
    return max(lo, min(value, hi))

def _topic_mastery_average(levels: dict[str, float]) -> float:
    return round(sum(levels.get(level, 0.0) for level in CognitiveLevels) / len(CognitiveLevels), 1)

class AdaptiveTutorEngine:
    def __init__(self, store: Store | None = None, ai_service: AIService | None = None, rule_engine: RuleEngine | None = None) -> None:
        self.store = store or Store()
        self.ai = ai_service or AIService()
        self.rules = rule_engine or RuleEngine()

    # Authentication
    def register(self, name: str, email: str, password: str) -> dict[str, Any]:
        existing = self.store.get_student_by_email(email)
        if existing:
            raise ValueError("Email already registered.")
        student_id = f"stu_{uuid.uuid4().hex[:12]}"
        student = default_profile(student_id, name.strip(), email.strip().lower(), sha256_text(password))
        self.store.add_student(student)
        return self._profile_view(student)

    def login(self, email: str, password: str) -> dict[str, Any]:
        student = self.store.get_student_by_email(email)
        if not student or student.get("password_hash") != sha256_text(password):
            raise ValueError("Invalid email or password.")
        student["login_count"] = int(student.get("login_count", 0)) + 1
        self.store.update_student(student)
        return self._profile_view(student)

    def _profile_view(self, student: dict[str, Any]) -> dict[str, Any]:
        return {
            "id": student["id"],
            "name": student["name"],
            "email": student["email"],
            "created_at": student["created_at"],
            "topic_mastery": student["topic_mastery"],
            "session_count": student.get("session_count", 0),
            "current_topic": student.get("current_topic", default_topic()),
        }

    # Curriculum
    def list_topics(self) -> list[dict[str, Any]]:
        topics = []
        for topic in get_topics():
            topics.append({
                "id": topic["id"],
                "name": topic["name"],
                "summary": topic["summary"],
                "difficulty": topic["difficulty"],
                "examples": topic["examples"],
            })
        return topics

    def topic_overview(self, topic_id: str) -> dict[str, Any]:
        topic = get_topic(topic_id)
        return {
            "id": topic["id"],
            "name": topic["name"],
            "summary": topic["summary"],
            "difficulty": topic["difficulty"],
            "examples": topic["examples"],
            "prerequisites": self.store.state["program"]["prerequisites"],
            "learning_objectives": self.store.state["program"]["learning_objectives"],
            "levels": list(topic["levels"].keys()),
        }

    def get_dashboard(self, student_id: str) -> dict[str, Any]:
        student = self._student(student_id)
        data = compute_dashboard(student)
        profile = self._profile_view(student)
        return {
            "profile": profile,
            **data,
        }

    def get_analytics(self, student_id: str) -> dict[str, Any]:
        student = self._student(student_id)
        return compute_analytics(student)

    # Sessions
    def start_session(self, student_id: str, topic_id: str) -> dict[str, Any]:
        student = self._student(student_id)
        session_id = f"sess_{uuid.uuid4().hex[:12]}"
        session = {
            "session_id": session_id,
            "student_id": student_id,
            "topic_id": topic_id,
            "topic_name": get_topic(topic_id)["name"],
            "current_level": "Recognition",
            "current_concept_index": 0,
            "turn_index": 0,
            "completed": False,
            "created_at": utc_now(),
            "question_history": [],
            "last_question": None,
            "hint_usage": 0,
            "retry_count": 0,
            "response_times": [],
        }
        self.store.create_session(session)
        student["current_topic"] = topic_id
        student["session_count"] = int(student.get("session_count", 0)) + 1
        student.setdefault("session_history", []).append({"session_id": session_id, "topic_id": topic_id, "started_at": utc_now()})
        self.store.update_student(student)
        question = self.next_question(student_id, session_id)
        return {
            "session": self._session_view(session),
            "question": question,
        }

    def get_session(self, session_id: str) -> dict[str, Any]:
        session = self._session(session_id)
        return self._session_view(session)

    def hint(self, student_id: str, session_id: str, question_id: str, hint_level: int = 1) -> dict[str, Any]:
        session = self._session(session_id)
        question = session.get("last_question")
        if not question or question.get("id") != question_id:
            raise ValueError("Question not found in session.")
        session["hint_usage"] = int(session.get("hint_usage", 0)) + 1
        self.store.update_session(session)
        hint = self.ai.generate_hint(question, intensity="high" if hint_level > 1 else "medium")
        return {"hint": hint, "session": self._session_view(session)}

    def next_question(self, student_id: str, session_id: str) -> dict[str, Any]:
        student = self._student(student_id)
        session = self._session(session_id)
        if session.get("completed"):
            raise ValueError("Session already completed.")
        topic_id = session["topic_id"]
        current_level = session["current_level"]
        concept_index = int(session.get("current_concept_index", 0))
        concept = get_concept(topic_id, current_level, concept_index)
        topic = get_topic(topic_id)

        levels = topic["levels"][current_level]
        question_type = self.rules.choose_question_type(current_level, attempt_index=session.get("turn_index", 0))
        request = {
            "topic_id": topic_id,
            "topic_name": topic["name"],
            "concept": concept["concept"],
            "concept_index": concept_index,
            "cognitive_level": current_level,
            "question_type": question_type,
            "difficulty": topic["difficulty"],
            "previous_questions": session.get("question_history", []),
        }
        question = self.ai.generate_question(request, topic_state=session)
        session["last_question"] = question
        self.store.update_session(session)
        self.store.register_question(question)
        return question

    def submit_answer(self, student_id: str, session_id: str, question_id: str, answer: str, response_time_seconds: float = 0.0, hint_used: bool = False, retry_count: int = 0) -> dict[str, Any]:
        student = self._student(student_id)
        session = self._session(session_id)
        question = session.get("last_question")
        if not question or question.get("id") != question_id:
            raise ValueError("Question mismatch.")
        evaluation = evaluate_answer(question, answer)

        inferred_confidence = self._infer_confidence(
            question=question,
            evaluation=evaluation,
            response_time_seconds=response_time_seconds,
            hint_used=hint_used,
            retry_count=retry_count,
            student=student,
            session=session,
        )
        next_action = self.rules.decide_next_step(
            correctness=evaluation["correct"],
            confidence=inferred_confidence,
            current_level=question["cognitive_level"],
        )

        mastery_after = self._update_mastery(student, question, evaluation["correct"], inferred_confidence)
        feedback = self.ai.generate_feedback(question, evaluation)
        explanation = self.ai.generate_explanation(question, depth=next_action["explanation_depth"])
        if not evaluation["correct"] and next_action["action"] in {"hint_and_similar_question", "easier_question_and_detailed_explanation", "misconception_explanation"}:
            explanation = f"{explanation} {evaluation['improvement_suggestion']}"

        attempt = {
            "attempt_id": f"att_{uuid.uuid4().hex[:12]}",
            "timestamp": utc_now(),
            "student_id": student_id,
            "session_id": session_id,
            "topic_id": question["topic_id"],
            "topic_name": question["topic_name"],
            "question_id": question["id"],
            "question_hash": question.get("question_hash"),
            "question_type": question["question_type"],
            "cognitive_level": question["cognitive_level"],
            "concept_name": question["concept_name"],
            "prompt": question["prompt"],
            "user_answer": evaluation["user_answer"],
            "correct_answer": evaluation["correct_answer"],
            "correct": evaluation["correct"],
            "score": evaluation["score"],
            "inferred_confidence": inferred_confidence,
            "response_time_seconds": response_time_seconds,
            "hint_used": hint_used,
            "retry_count": retry_count,
            "mastery_after": mastery_after,
        }
        self._append_attempt(student, attempt)

        self._advance_session(session, question, evaluation["correct"], inferred_confidence, next_action, hint_used=hint_used, retry_count=retry_count)
        self.store.update_student(student)
        self.store.update_session(session)
        self.store.record_attempt(attempt)

        weak_topics = [item["topic_name"] for item in self.get_dashboard(student_id)["weak_topics"]]
        recommendations = build_recommendations(student, detect_weak_topics(student))

        result_view = {
            "student_answer": evaluation["user_answer"],
            "correct_answer": evaluation["correct_answer"],
            "explanation": explanation,
            "why_correct": self._why_correct(question),
            "why_incorrect_options_wrong": self._why_wrong_options(question),
            "suggested_revision": evaluation["improvement_suggestion"],
            "feedback": feedback,
        }

        next_question = None
        if not session.get("completed"):
            next_question = self.next_question(student_id, session_id)

        return {
            "correctness": evaluation["correct"],
            "score": evaluation["score"],
            "inferred_confidence": inferred_confidence,
            "feedback": feedback,
            "explanation": explanation,
            "next_action": next_action,
            "mastery": mastery_after,
            "weak_topics": weak_topics,
            "recommendations": recommendations,
            "result_view": result_view,
            "next_question": next_question,
        }

    def _advance_session(self, session: dict[str, Any], question: dict[str, Any], correct: bool, confidence: str, next_action: dict[str, Any], hint_used: bool = False, retry_count: int = 0) -> None:
        topic = get_topic(session["topic_id"])
        current_level = question["cognitive_level"]
        concept_index = int(session.get("current_concept_index", 0))
        levels = topic["levels"][current_level]
        final_concept = len(levels) - 1

        if correct and confidence == "High":
            if current_level == "Debugging":
                session["completed"] = True
            else:
                next_level_index = CognitiveLevels.index(current_level) + 1
                if next_level_index < len(CognitiveLevels):
                    session["current_level"] = CognitiveLevels[next_level_index]
                    session["current_concept_index"] = 0
                else:
                    session["completed"] = True
        elif correct and confidence == "Medium":
            session["current_concept_index"] = min(concept_index + 1, final_concept)
        elif correct and confidence == "Low":
            session["retry_count"] = int(session.get("retry_count", 0)) + 1
        else:
            if confidence == "Low":
                session["current_concept_index"] = max(concept_index - 1, 0)
            elif confidence == "Medium":
                session["retry_count"] = int(session.get("retry_count", 0)) + 1
            else:
                session["current_concept_index"] = concept_index

        session.setdefault("response_times", []).append({"confidence": confidence, "correct": correct})
        session["turn_index"] = int(session.get("turn_index", 0)) + 1
        if session["turn_index"] >= 20:
            session["completed"] = True

    def _update_mastery(self, student: dict[str, Any], question: dict[str, Any], correct: bool, confidence: str) -> dict[str, float]:
        topic_id = question["topic_id"]
        level = question["cognitive_level"]
        mastery = student.setdefault("topic_mastery", {})
        topic_scores = mastery.setdefault(topic_id, {lvl: 20.0 for lvl in CognitiveLevels})
        delta = self.rules.mastery_gain(correct, confidence, question["question_type"])
        if question["question_type"] == "mcq":
            level_delta = delta
        elif question["question_type"] == "true_false":
            level_delta = delta - 0.5
        elif question["question_type"] == "short_answer":
            level_delta = delta + 1.0
        else:
            level_delta = delta + 1.5

        topic_scores[level] = _clamp(float(topic_scores.get(level, 20.0)) + level_delta, 0.0, 100.0)
        # gentle propagation to related levels
        for other in CognitiveLevels:
            if other != level:
                topic_scores[other] = _clamp(float(topic_scores.get(other, 20.0)) + (level_delta * 0.08), 0.0, 100.0)
        return {lvl: round(topic_scores.get(lvl, 0.0), 1) for lvl in CognitiveLevels}

    def _infer_confidence(self, *, question: dict[str, Any], evaluation: dict[str, Any], response_time_seconds: float, hint_used: bool, retry_count: int, student: dict[str, Any], session: dict[str, Any]) -> str:
        question_type = question.get("question_type", "short_answer")
        level = question.get("cognitive_level", "Recognition")
        difficulty_factor = {"Recognition": 20, "Understanding": 30, "Application": 45, "Debugging": 55}.get(level, 30)
        expected_time = difficulty_factor / 10.0 + (2.0 if question_type == "mcq" else 4.0)
        score = 0.55
        if response_time_seconds > 0:
            if response_time_seconds <= expected_time * 0.8:
                score += 0.16
            elif response_time_seconds >= expected_time * 1.5:
                score -= 0.16
            else:
                score += 0.03
        if hint_used:
            score -= 0.12
        else:
            score += 0.08
        if retry_count == 0:
            score += 0.08
        elif retry_count == 1:
            score -= 0.03
        else:
            score -= 0.08
        if evaluation.get("correct"):
            score += 0.10 if evaluation.get("score", 0) >= 85 else 0.03
        else:
            score -= 0.10 if evaluation.get("score", 0) < 40 else 0.04
        history = student.get("attempt_history", [])
        if history:
            same_topic = [item for item in history[-8:] if item.get("topic_id") == question["topic_id"]]
            if same_topic:
                recent_accuracy = sum(1 for item in same_topic if item.get("correct")) / len(same_topic)
                score += (recent_accuracy - 0.5) * 0.10
        if session.get("turn_index", 0) > 0:
            score += 0.02
        score = _clamp(score, 0.0, 1.0)
        if score >= 0.7:
            return "High"
        if score >= 0.45:
            return "Medium"
        return "Low"

    def _append_attempt(self, student: dict[str, Any], attempt: dict[str, Any]) -> None:
        student.setdefault("attempt_history", []).append(attempt)
        self._trim(student["attempt_history"], 250)

    def _trim(self, items: list[Any], limit: int) -> None:
        if len(items) > limit:
            del items[:-limit]

    def _student(self, student_id: str) -> dict[str, Any]:
        student = self.store.get_student(student_id)
        if not student:
            raise ValueError("Student not found.")
        return student

    def _session(self, session_id: str) -> dict[str, Any]:
        session = self.store.get_session(session_id)
        if not session:
            raise ValueError("Session not found.")
        return session

    def _session_view(self, session: dict[str, Any]) -> dict[str, Any]:
        return {
            "session_id": session["session_id"],
            "student_id": session["student_id"],
            "topic_id": session["topic_id"],
            "topic_name": session["topic_name"],
            "current_level": session["current_level"],
            "current_concept_index": session["current_concept_index"],
            "turn_index": session["turn_index"],
            "completed": session["completed"],
        }

    def _why_correct(self, question: dict[str, Any]) -> str:
        return f"The answer matches the core idea of {question.get('concept_name', 'the concept')} in {question.get('topic_name', 'the topic')}."

    def _why_wrong_options(self, question: dict[str, Any]) -> list[str]:
        options = question.get("options", [])
        answer = question.get("answer")
        if not options:
            return []
        wrong = [opt for opt in options if opt != answer]
        return [f"{opt} contradicts the definition or behavior of {question.get('concept_name', 'the concept')}." for opt in wrong[:3]]
