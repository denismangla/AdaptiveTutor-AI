from __future__ import annotations

import json
import hashlib
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from .config import DATA_DIR, STATE_FILE
from .curriculum import get_program, get_topics, default_topic

def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()

def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def default_topic_mastery() -> dict[str, dict[str, float]]:
    mastery: dict[str, dict[str, float]] = {}
    for topic in get_topics():
        mastery[topic["id"]] = {
            "Recognition": 35.0,
            "Understanding": 30.0,
            "Application": 20.0,
            "Debugging": 15.0,
        }
    return mastery

def default_profile(student_id: str, name: str, email: str, password_hash: str) -> dict[str, Any]:
    return {
        "id": student_id,
        "name": name,
        "email": email,
        "password_hash": password_hash,
        "created_at": utc_now(),
        "topic_mastery": default_topic_mastery(),
        "session_count": 0,
        "current_topic": default_topic(),
        "session_history": [],
        "question_history": [],
        "attempt_history": [],
        "login_count": 0,
    }

class Store:
    def __init__(self, state_path: Path = STATE_FILE) -> None:
        self.state_path = state_path
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        self._state = self._load()

    def _load(self) -> dict[str, Any]:
        if self.state_path.exists():
            try:
                return json.loads(self.state_path.read_text(encoding="utf-8"))
            except Exception:
                pass
        seed = {
            "program": get_program(),
            "students": {},
            "sessions": {},
            "question_bank": {},
            "attempt_log": [],
        }
        self._save(seed)
        return seed

    def _save(self, state: dict[str, Any]) -> None:
        self.state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")

    @property
    def state(self) -> dict[str, Any]:
        return self._state

    def save(self) -> None:
        self._save(self._state)

    def get_student(self, student_id: str) -> dict[str, Any] | None:
        return self._state["students"].get(student_id)

    def get_student_by_email(self, email: str) -> dict[str, Any] | None:
        email = email.lower().strip()
        for student in self._state["students"].values():
            if student["email"].lower().strip() == email:
                return student
        return None

    def add_student(self, student: dict[str, Any]) -> None:
        self._state["students"][student["id"]] = student
        self.save()

    def update_student(self, student: dict[str, Any]) -> None:
        self._state["students"][student["id"]] = student
        self.save()

    def create_session(self, session: dict[str, Any]) -> None:
        self._state["sessions"][session["session_id"]] = session
        self.save()

    def get_session(self, session_id: str) -> dict[str, Any] | None:
        return self._state["sessions"].get(session_id)

    def update_session(self, session: dict[str, Any]) -> None:
        self._state["sessions"][session["session_id"]] = session
        self.save()

    def register_question(self, question: dict[str, Any]) -> None:
        self._state["question_bank"][question["id"]] = question
        self.save()

    def record_attempt(self, attempt: dict[str, Any]) -> None:
        self._state["attempt_log"].append(attempt)
        self.save()
