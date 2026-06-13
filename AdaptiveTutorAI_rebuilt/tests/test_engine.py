from __future__ import annotations

from pathlib import Path

from backend.app.ai_service import AIService
from backend.app.curriculum import get_topics
from backend.app.engine import AdaptiveTutorEngine
from backend.app.storage import Store

def make_engine(tmp_path: Path) -> AdaptiveTutorEngine:
    store = Store(state_path=tmp_path / "state.json")
    return AdaptiveTutorEngine(store=store, ai_service=AIService())

def test_curriculum_topics_have_order(tmp_path: Path) -> None:
    engine = make_engine(tmp_path)
    topics = engine.list_topics()
    assert [t["id"] for t in topics] == ["arrays", "stack", "queue", "linked-list"]

def test_registration_login_and_session_flow(tmp_path: Path) -> None:
    engine = make_engine(tmp_path)
    student = engine.register("Test Learner", "learner@example.com", "secret1")
    logged_in = engine.login("learner@example.com", "secret1")
    assert student["id"] == logged_in["id"]
    session_data = engine.start_session(student["id"], "arrays")
    assert session_data["question"]["topic_id"] == "arrays"
    result = engine.submit_answer(
        student["id"],
        session_data["session"]["session_id"],
        session_data["question"]["id"],
        session_data["question"]["answer"],
        response_time_seconds=2.2,
    )
    assert "correctness" in result
    assert "mastery" in result

def test_question_generation_avoids_duplicates(tmp_path: Path) -> None:
    engine = make_engine(tmp_path)
    student = engine.register("Dup Tester", "dup@example.com", "secret1")
    session_data = engine.start_session(student["id"], "stack")
    first_prompt = session_data["question"]["prompt"]
    result = engine.submit_answer(
        student["id"],
        session_data["session"]["session_id"],
        session_data["question"]["id"],
        session_data["question"]["answer"],
        response_time_seconds=2.0,
    )
    second_prompt = result["next_question"]["prompt"]
    assert first_prompt != second_prompt

def test_analytics_shape(tmp_path: Path) -> None:
    engine = make_engine(tmp_path)
    student = engine.register("Analytics", "analytics@example.com", "secret1")
    dashboard = engine.get_dashboard(student["id"])
    analytics = engine.get_analytics(student["id"])
    assert "mastery_cards" in dashboard
    assert "confidence_distribution" in analytics
