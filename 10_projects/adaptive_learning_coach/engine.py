"""Tutor Engine v0.1: deterministic state machine with JSON persistence."""

import json
from pathlib import Path

from lesson_day01 import DAY_01
from models import Concept, Lesson, TutorState, TutorStatus


class AnswerEvaluator:
    """A small deterministic evaluator; an LLM can replace this later."""

    def evaluate(self, answer: str, concept: Concept) -> TutorStatus:
        normalized = " ".join(answer.lower().strip().split())
        if not normalized:
            return TutorStatus.NEEDS_REVIEW
        matches = sum(signal in normalized for signal in concept.question.accepted_signals)
        if matches == len(concept.question.accepted_signals):
            return TutorStatus.MASTERED
        if matches:
            return TutorStatus.PARTIAL
        return TutorStatus.NEEDS_REVIEW


class TutorEngine:
    def __init__(
        self,
        lesson: Lesson = DAY_01,
        state_path: str | Path = "tutor_state.json",
        max_attempts: int = 3,
    ):
        if max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")
        self.lesson = lesson
        self.state_path = Path(state_path)
        self.max_attempts = max_attempts
        self.evaluator = AnswerEvaluator()
        self.state = self._load_or_create_state()

    def current_concept(self) -> Concept:
        return self.lesson.concept_at(self.state.concept_index)

    def _new_state(self) -> TutorState:
        concept = self.lesson.concept_at(0)
        return TutorState(
            day=self.lesson.day,
            concept_index=0,
            concept_id=concept.concept_id,
            status=TutorStatus.LEARNING,
        )

    def _load_or_create_state(self) -> TutorState:
        if not self.state_path.exists():
            state = self._new_state()
            self.save(state)
            return state
        with self.state_path.open(encoding="utf-8") as file:
            state = TutorState.from_dict(json.load(file))
        expected = self.lesson.concept_at(state.concept_index).concept_id
        if state.concept_id != expected:
            raise ValueError("Persisted concept does not match lesson")
        return state

    def save(self, state: TutorState | None = None) -> None:
        current = state or self.state
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        with self.state_path.open("w", encoding="utf-8") as file:
            json.dump(current.to_dict(), file, indent=2)

    def evaluate_answer(self, answer: str) -> TutorStatus:
        if self.state.status == TutorStatus.MASTERED:
            return self.state.status

        result = self.evaluator.evaluate(answer, self.current_concept())
        self.state.attempts += 1
        if result == TutorStatus.MASTERED:
            self.state.status = TutorStatus.MASTERED
            self.state.confidence = 1.0
        elif result == TutorStatus.PARTIAL:
            self.state.status = TutorStatus.PARTIAL
            self.state.confidence = 0.5
        elif self.state.attempts >= self.max_attempts:
            self.state.status = TutorStatus.NEEDS_REVIEW
            self.state.confidence = 0.0
        else:
            self.state.status = TutorStatus.NEEDS_REVIEW
            self.state.confidence = 0.25

        self.state.history.append(
            {
                "concept_id": self.state.concept_id,
                "answer": answer,
                "result": self.state.status.value,
                "attempt": self.state.attempts,
            }
        )
        self.save()
        return self.state.status

    def retry(self) -> Concept:
        if self.state.status == TutorStatus.MASTERED:
            raise ValueError("Cannot retry a mastered concept")
        if self.state.attempts >= self.max_attempts:
            self.state.status = TutorStatus.NEEDS_REVIEW
            self.save()
            raise RuntimeError("Maximum attempts reached; concept needs review")
        self.state.status = TutorStatus.LEARNING
        self.save()
        return self.current_concept()

    def advance(self) -> Concept | None:
        if self.state.status != TutorStatus.MASTERED:
            raise ValueError("Master the current concept before advancing")
        next_index = self.state.concept_index + 1
        if next_index >= len(self.lesson.concepts):
            return None
        concept = self.lesson.concept_at(next_index)
        self.state.concept_index = next_index
        self.state.concept_id = concept.concept_id
        self.state.attempts = 0
        self.state.confidence = 0.0
        self.state.status = TutorStatus.LEARNING
        self.save()
        return concept
