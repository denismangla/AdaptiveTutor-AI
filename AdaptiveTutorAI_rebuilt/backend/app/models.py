from __future__ import annotations

from datetime import datetime
from typing import Any, Literal
from pydantic import BaseModel, Field

ConfidenceLabel = Literal["Low", "Medium", "High"]

class RegisterRequest(BaseModel):
    name: str = Field(min_length=1)
    email: str = Field(min_length=3)
    password: str = Field(min_length=4)

class LoginRequest(BaseModel):
    email: str
    password: str

class StartSessionRequest(BaseModel):
    student_id: str
    topic_id: str

class HintRequest(BaseModel):
    student_id: str
    question_id: str
    hint_level: int = 1

class SubmitAnswerRequest(BaseModel):
    student_id: str
    session_id: str
    question_id: str
    answer: str
    response_time_seconds: float = 0.0
    hint_used: bool = False
    retry_count: int = 0

class StudentProfile(BaseModel):
    id: str
    name: str
    email: str
    created_at: str
    topic_mastery: dict[str, dict[str, float]]
    session_count: int = 0

class QuestionPayload(BaseModel):
    id: str
    topic_id: str
    topic_name: str
    concept_name: str
    cognitive_level: str
    question_type: str
    difficulty: str
    prompt: str
    options: list[str] = []
    answer: str
    distractors: list[str] = []
    hint: str
    explanation: str
    example: str = ""
    rubric: list[str] = []
    created_at: str

class SessionPayload(BaseModel):
    session_id: str
    student_id: str
    topic_id: str
    topic_name: str
    current_level: str
    current_concept_index: int
    turn_index: int
    completed: bool = False

class SubmitAnswerResponse(BaseModel):
    correctness: bool
    score: float
    inferred_confidence: ConfidenceLabel
    feedback: str
    explanation: str
    next_action: dict[str, Any]
    mastery: dict[str, float]
    weak_topics: list[str]
    recommendations: list[str]
    result_view: dict[str, Any]
    next_question: QuestionPayload | None = None

class DashboardResponse(BaseModel):
    profile: StudentProfile
    mastery_cards: list[dict[str, Any]]
    weak_topics: list[dict[str, Any]]
    recommendations: list[str]
    recent_activity: list[dict[str, Any]]
    confidence_trends: list[dict[str, Any]]
    progress: dict[str, Any]

class AnalyticsResponse(BaseModel):
    accuracy_trends: list[dict[str, Any]]
    mastery_trends: list[dict[str, Any]]
    weak_concepts: list[dict[str, Any]]
    learning_progress: dict[str, Any]
    confidence_distribution: list[dict[str, Any]]
