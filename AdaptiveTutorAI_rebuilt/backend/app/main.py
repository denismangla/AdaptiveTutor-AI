from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .engine import AdaptiveTutorEngine
from .models import (
    AnalyticsResponse,
    DashboardResponse,
    HintRequest,
    LoginRequest,
    RegisterRequest,
    StartSessionRequest,
    SubmitAnswerRequest,
    SubmitAnswerResponse,
    StudentProfile,
)

engine = AdaptiveTutorEngine()

app = FastAPI(title="AdaptiveTutor AI API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "AdaptiveTutor AI"}

@app.post("/api/auth/register", response_model=StudentProfile)
def register(payload: RegisterRequest) -> dict:
    try:
        return engine.register(payload.name, payload.email, payload.password)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.post("/api/auth/login", response_model=StudentProfile)
def login(payload: LoginRequest) -> dict:
    try:
        return engine.login(payload.email, payload.password)
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc))

@app.get("/api/curriculum")
def curriculum() -> dict:
    return {
        "program": engine.store.state["program"],
        "topics": engine.list_topics(),
    }

@app.get("/api/topics")
def topics() -> list[dict]:
    return engine.list_topics()

@app.get("/api/topics/{topic_id}")
def topic_overview(topic_id: str) -> dict:
    try:
        return engine.topic_overview(topic_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Topic not found.")

@app.post("/api/sessions/start")
def start_session(payload: StartSessionRequest) -> dict:
    try:
        return engine.start_session(payload.student_id, payload.topic_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.get("/api/sessions/{session_id}")
def session(session_id: str) -> dict:
    try:
        return engine.get_session(session_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

@app.post("/api/sessions/{session_id}/hint")
def hint(session_id: str, payload: HintRequest) -> dict:
    try:
        return engine.hint(payload.student_id, session_id, payload.question_id, payload.hint_level)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.post("/api/sessions/{session_id}/submit", response_model=SubmitAnswerResponse)
def submit(session_id: str, payload: SubmitAnswerRequest) -> dict:
    try:
        return engine.submit_answer(
            student_id=payload.student_id,
            session_id=session_id,
            question_id=payload.question_id,
            answer=payload.answer,
            response_time_seconds=payload.response_time_seconds,
            hint_used=payload.hint_used,
            retry_count=payload.retry_count,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.get("/api/dashboard/{student_id}", response_model=DashboardResponse)
def dashboard(student_id: str) -> dict:
    try:
        return engine.get_dashboard(student_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

@app.get("/api/analytics/{student_id}", response_model=AnalyticsResponse)
def analytics(student_id: str) -> dict:
    try:
        return engine.get_analytics(student_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
