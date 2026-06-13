from __future__ import annotations

import json
import random
from copy import deepcopy
from datetime import datetime, timezone
from typing import Any

import requests

from .config import settings
from .curriculum import CognitiveLevels, get_concept, get_topic
from .question_memory import QuestionMemory, question_hash

class OllamaClient:
    def __init__(self, base_url: str | None = None, model: str | None = None, timeout: float | None = None) -> None:
        self.base_url = base_url or settings.ollama_base_url
        self.model = model or settings.ollama_model
        self.timeout = timeout or settings.request_timeout_seconds
        self.available = self._probe()

    def _probe(self) -> bool:
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=2.5)
            return response.ok
        except Exception:
            return False

    def chat_json(self, messages: list[dict[str, str]], temperature: float = 0.2) -> dict[str, Any] | None:
        if not self.available:
            return None
        payload = {"model": self.model, "messages": messages, "stream": False, "format": "json", "options": {"temperature": temperature}}
        try:
            response = requests.post(f"{self.base_url}/api/chat", json=payload, timeout=self.timeout)
            response.raise_for_status()
            content = response.json().get("message", {}).get("content", "")
            if not content:
                return None
            return json.loads(content)
        except Exception:
            self.available = False
            return None

def _now() -> str:
    return datetime.now(timezone.utc).isoformat()

def _mcq_options(correct: str, distractors: list[str], variation: int = 0) -> list[str]:
    pool = [correct] + [d for d in distractors if d and d != correct]
    while len(pool) < 4:
        pool.append(f"Alternative interpretation {len(pool)}")
    pool = pool[:4]
    random.Random(variation + sum(ord(c) for c in correct)).shuffle(pool)
    if correct not in pool:
        pool[0] = correct
    return pool

class AIService:
    def __init__(self, client: OllamaClient | None = None, question_memory: QuestionMemory | None = None) -> None:
        self.client = client or OllamaClient()
        self.question_memory = question_memory or QuestionMemory(threshold=settings.duplicate_similarity_threshold)

    def _structured_messages(self, system: str, request: dict[str, Any]) -> list[dict[str, str]]:
        return [
            {"role": "system", "content": system},
            {"role": "user", "content": json.dumps(request, indent=2)},
        ]

    def _fallback_question(self, request: dict[str, Any], variation: int = 0) -> dict[str, Any]:
        topic_id = request["topic_id"]
        topic = get_topic(topic_id)
        concept = request["concept"]
        cognitive_level = request["cognitive_level"]
        question_type = request["question_type"]
        details = get_concept(topic_id, cognitive_level, request.get("concept_index", 0))
        key_points = details.get("key_points", [])
        misconceptions = details.get("misconceptions", [])
        examples = details.get("examples", [])
        correct_answer = key_points[0] if key_points else f"{concept} supports {topic['name']}."

        if question_type == "mcq":
            options = _mcq_options(
                correct_answer,
                [
                    misconceptions[0] if misconceptions else f"{concept} is unrelated to {topic['name']}.",
                    f"{concept} is only used when the answer is unknown.",
                    f"{topic['name']} never uses {concept}.",
                ],
                variation,
            )
            return {
                "id": f"q-{question_hash(request)}-{variation}",
                "topic_id": topic_id,
                "topic_name": topic["name"],
                "concept_name": concept,
                "cognitive_level": cognitive_level,
                "question_type": "mcq",
                "difficulty": request.get("difficulty", topic["difficulty"]),
                "prompt": f"Which option best describes {concept} in the context of {topic['name']}?",
                "options": options,
                "answer": correct_answer,
                "distractors": [opt for opt in options if opt != correct_answer],
                "hint": f"Focus on the core role of {concept} rather than the misleading wording.",
                "explanation": f"{concept} matters because it helps you reason about {topic['name']} at the {cognitive_level.lower()} level.",
                "example": examples[0] if examples else f"For example, {concept.lower()} appears in {topic['name'].lower()} tasks.",
                "rubric": [f"Recognize {concept}", "Choose the most accurate description"],
                "created_at": _now(),
            }

        if question_type == "true_false":
            is_true = variation % 2 == 0
            statement = f"{concept} is essential in {topic['name']}."
            correct = "True" if is_true else "False"
            if not is_true:
                statement = f"{concept} is not relevant to {topic['name']}."
            return {
                "id": f"q-{question_hash(request)}-{variation}",
                "topic_id": topic_id,
                "topic_name": topic["name"],
                "concept_name": concept,
                "cognitive_level": cognitive_level,
                "question_type": "true_false",
                "difficulty": request.get("difficulty", topic["difficulty"]),
                "prompt": f"True or False: {statement}",
                "options": ["True", "False"],
                "answer": correct,
                "distractors": ["False" if correct == "True" else "True"],
                "hint": f"Check whether the statement matches the function of {concept}.",
                "explanation": f"{concept} belongs here because it supports {topic['name']}.",
                "example": examples[0] if examples else f"Think of a simple case where {concept} shows up in {topic['name']}.",
                "rubric": [f"Identify whether {concept} fits {topic['name']}"],
                "created_at": _now(),
            }

        if question_type == "short_answer":
            prompt_map = {
                "Recognition": f"In one line, what is {concept}?",
                "Understanding": f"Explain {concept} in one sentence.",
                "Application": f"How would you apply {concept} in a real programming task?",
                "Debugging": f"What common mistake happens when using {concept}, and how would you fix it?",
            }
            return {
                "id": f"q-{question_hash(request)}-{variation}",
                "topic_id": topic_id,
                "topic_name": topic["name"],
                "concept_name": concept,
                "cognitive_level": cognitive_level,
                "question_type": "short_answer",
                "difficulty": request.get("difficulty", topic["difficulty"]),
                "prompt": prompt_map.get(cognitive_level, f"Explain {concept} in one sentence."),
                "options": [],
                "answer": correct_answer,
                "distractors": [],
                "hint": f"Keep your answer focused on the role of {concept} in {topic['name']}.",
                "explanation": f"{concept} helps you understand {topic['name']} at the {cognitive_level.lower()} level.",
                "example": examples[0] if examples else f"Example: {concept} is used in {topic['name'].lower()}.",
                "rubric": [f"Name {concept}", f"Mention {key_points[0] if key_points else 'a core idea'}"],
                "created_at": _now(),
            }

        if question_type == "scenario":
            prompt = f"A learner needs to solve a practical {topic['name'].lower()} task. Which approach using {concept} is best?"
            return {
                "id": f"q-{question_hash(request)}-{variation}",
                "topic_id": topic_id,
                "topic_name": topic["name"],
                "concept_name": concept,
                "cognitive_level": cognitive_level,
                "question_type": "scenario",
                "difficulty": request.get("difficulty", topic["difficulty"]),
                "prompt": prompt,
                "options": [],
                "answer": correct_answer,
                "distractors": [],
                "hint": f"Think about the workflow, not just the definition, of {concept}.",
                "explanation": f"In practice, {concept} is used to solve the task in a structured way.",
                "example": examples[0] if examples else f"Example: use {concept} when solving {topic['name'].lower()} problems.",
                "rubric": [f"Apply {concept} in context", "Describe a useful approach"],
                "created_at": _now(),
            }

        prompt = f"Analyze the code-related mistake below and explain how {concept} should be used correctly in {topic['name']}."
        code_snippet = "for i in range(len(arr)):\n    print(arr[i + 1])"
        return {
            "id": f"q-{question_hash(request)}-{variation}",
            "topic_id": topic_id,
            "topic_name": topic["name"],
            "concept_name": concept,
            "cognitive_level": cognitive_level,
            "question_type": "code_analysis",
            "difficulty": request.get("difficulty", topic["difficulty"]),
            "prompt": f"{prompt}\n\n{code_snippet}",
            "options": [],
            "answer": correct_answer,
            "distractors": [],
            "hint": f"Look for an error that appears when the code steps through elements of {topic['name']}.",
            "explanation": f"The code breaks because it ignores safe access rules for the data structure concept.",
            "example": examples[0] if examples else f"Example: inspect index boundaries before accessing values in {topic['name'].lower()}.",
            "rubric": [f"Identify the bug", f"Connect the fix to {concept}"],
            "created_at": _now(),
        }

    def generate_question(self, request: dict[str, Any], topic_state: dict[str, Any] | None = None) -> dict[str, Any]:
        history = []
        if topic_state is not None:
            history = topic_state.setdefault("question_history", [])
        local_request = deepcopy(request)
        variation = 0

        for _ in range(4):
            payload = None
            if self.client.available:
                payload = self.client.chat_json(self._structured_messages(
                    "You generate only educational JSON for programming tutoring. Return a single JSON object with keys: topic_id, concept_name, cognitive_level, question_type, prompt, options, answer, distractors, hint, explanation, example, rubric. Do not choose curriculum or learning path.",
                    local_request,
                ), temperature=0.2)
                if isinstance(payload, dict):
                    payload = self._normalize_payload(payload, local_request)
            if not payload:
                payload = self._fallback_question(local_request, variation=variation)

            if topic_state is not None and self.question_memory.is_duplicate(history, payload):
                variation += 1
                local_request["variation"] = variation
                continue

            payload.setdefault("created_at", _now())
            payload["question_hash"] = question_hash(payload)
            if topic_state is not None:
                self.question_memory.record(history, payload)
            return payload

        fallback = self._fallback_question(local_request, variation=variation)
        fallback["question_hash"] = question_hash(fallback)
        if topic_state is not None:
            self.question_memory.record(history, fallback)
        return fallback

    def _normalize_payload(self, payload: dict[str, Any], request: dict[str, Any]) -> dict[str, Any]:
        topic_id = request["topic_id"]
        topic = get_topic(topic_id)
        concept = request["concept"]
        cognitive_level = request["cognitive_level"]
        qtype = payload.get("question_type") or request["question_type"]
        prompt = str(payload.get("prompt") or "").strip()
        answer = str(payload.get("answer") or "").strip()
        options = payload.get("options") or []
        distractors = payload.get("distractors") or []
        hint = str(payload.get("hint") or "").strip()
        explanation = str(payload.get("explanation") or "").strip()
        example = str(payload.get("example") or "").strip()
        rubric = payload.get("rubric") or []
        if not prompt or not answer:
            return {}
        if qtype == "mcq" and len(options) < 4:
            return {}
        return {
            "id": payload.get("id") or f"q-{question_hash(request)}",
            "topic_id": topic_id,
            "topic_name": topic["name"],
            "concept_name": concept,
            "cognitive_level": cognitive_level,
            "question_type": qtype,
            "difficulty": request.get("difficulty", topic["difficulty"]),
            "prompt": prompt,
            "options": options,
            "answer": answer,
            "distractors": distractors,
            "hint": hint or f"Focus on the key role of {concept}.",
            "explanation": explanation or f"{concept} helps with {topic['name']}.",
            "example": example or "",
            "rubric": rubric if isinstance(rubric, list) else [],
            "created_at": payload.get("created_at") or _now(),
        }

    def generate_hint(self, question: dict[str, Any], intensity: str = "medium") -> str:
        if self.client.available:
            payload = self.client.chat_json(self._structured_messages(
                "You write a short tutoring hint that nudges the learner toward the answer without revealing it.",
                {
                    "question": question.get("prompt", ""),
                    "concept": question.get("concept_name", ""),
                    "topic": question.get("topic_name", ""),
                    "intensity": intensity,
                },
            ), temperature=0.2)
            if isinstance(payload, dict) and payload.get("hint"):
                return str(payload["hint"])
        concept = question.get("concept_name", "the concept")
        if intensity == "high":
            return f"Break the problem into steps and compare each step with the definition of {concept}."
        if question.get("question_type") == "mcq":
            return "Eliminate distractors that contradict the definition or behavior of the concept."
        if question.get("question_type") == "code_analysis":
            return f"Trace the code line by line and watch where {concept} is misused."
        return f"Think about how {concept} behaves in the topic and answer in one clear sentence."

    def generate_explanation(self, question: dict[str, Any], depth: str = "standard") -> str:
        if self.client.available:
            payload = self.client.chat_json(self._structured_messages(
                "You write a concise explanation for a programming education answer. Explain why the correct answer is right and, for multiple-choice items, why the distractors are wrong.",
                {
                    "question": question.get("prompt", ""),
                    "correct_answer": question.get("answer", ""),
                    "options": question.get("options", []),
                    "topic": question.get("topic_name", ""),
                    "concept": question.get("concept_name", ""),
                    "depth": depth,
                },
            ), temperature=0.2)
            if isinstance(payload, dict) and payload.get("explanation"):
                return str(payload["explanation"])
        concept = question.get("concept_name", "This concept")
        topic = question.get("topic_name", "the topic")
        if depth == "deep":
            return f"{concept} is the right focus because it directly supports {topic}. Review the definition, the worked example, and the common mistake pattern before moving on."
        return f"{concept} is correct because it directly supports {topic}."

    def generate_example(self, question: dict[str, Any]) -> str:
        example = question.get("example")
        if example:
            return str(example)
        return f"For example, use {question.get('concept_name', 'the concept')} in a simple {question.get('topic_name', 'topic').lower()} task."

    def generate_feedback(self, question: dict[str, Any], evaluation: dict[str, Any]) -> str:
        if self.client.available:
            payload = self.client.chat_json(self._structured_messages(
                "You write motivational tutoring feedback in one short paragraph.",
                {
                    "question": question.get("prompt", ""),
                    "correct": evaluation.get("correct"),
                    "score": evaluation.get("score"),
                    "concept": question.get("concept_name", ""),
                    "topic": question.get("topic_name", ""),
                },
            ), temperature=0.2)
            if isinstance(payload, dict) and payload.get("feedback"):
                return str(payload["feedback"])
        if evaluation.get("correct"):
            return f"Nice work on {question.get('concept_name', 'this concept')}. Continue to a slightly harder question."
        return f"Review {question.get('concept_name', 'this concept')} and try again with the hint."
