"""Small, explicit data models for Tutor Engine v0.1."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class TutorStatus(str, Enum):
    NEW = "NEW"
    LEARNING = "LEARNING"
    PARTIAL = "PARTIAL"
    MASTERED = "MASTERED"
    NEEDS_REVIEW = "NEEDS_REVIEW"


@dataclass(frozen=True)
class Question:
    prompt: str
    accepted_signals: tuple[str, ...]


@dataclass(frozen=True)
class Concept:
    concept_id: str
    title: str
    explanation: str
    question: Question
    visual_path: str | None = None


@dataclass(frozen=True)
class Lesson:
    day: int
    title: str
    concepts: tuple[Concept, ...]

    def concept_at(self, index: int) -> Concept:
        return self.concepts[index]


@dataclass
class TutorState:
    day: int
    concept_index: int
    concept_id: str
    attempts: int = 0
    confidence: float = 0.0
    status: TutorStatus = TutorStatus.NEW
    history: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "day": self.day,
            "concept_index": self.concept_index,
            "concept_id": self.concept_id,
            "attempts": self.attempts,
            "confidence": self.confidence,
            "status": self.status.value,
            "history": self.history,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "TutorState":
        return cls(
            day=int(data["day"]),
            concept_index=int(data["concept_index"]),
            concept_id=str(data["concept_id"]),
            attempts=int(data["attempts"]),
            confidence=float(data["confidence"]),
            status=TutorStatus(data["status"]),
            history=list(data.get("history", [])),
        )
