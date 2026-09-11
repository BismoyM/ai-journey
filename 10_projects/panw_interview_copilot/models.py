"""Data models for the PANW Interview Copilot v0.1."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class Domain(str, Enum):
    NETWORKING_FUNDAMENTALS = "networking_fundamentals"
    ROUTING = "routing"
    VPN = "vpn"
    NETWORKING_FEATURES = "networking_features"
    SASE_SDWAN = "sase_sdwan"
    QA_SYSTEM_TESTING = "qa_system_testing"
    PYTHON_AUTOMATION = "python_automation"
    AI = "ai"


class Difficulty(str, Enum):
    CORE = "CORE"          # senior-level baseline
    ADVANCED = "ADVANCED"  # staff-level depth
    EXPERT = "EXPERT"      # architecture / edge-case / debugging depth


@dataclass(frozen=True)
class Question:
    question_id: str
    domain: Domain
    difficulty: Difficulty
    prompt: str
    expected_concepts: tuple[str, ...]  # lowercase keywords/phrases we look for
    follow_up: str | None = None


@dataclass
class EvaluationResult:
    correct_concepts: list[str]
    missing_concepts: list[str]
    incorrect_signals: list[str]
    score: float  # 0.0 - 1.0, fraction of expected concepts hit


@dataclass
class DomainStats:
    asked: int = 0
    total_score: float = 0.0
    weak: bool = False

    @property
    def average_score(self) -> float:
        return self.total_score / self.asked if self.asked else 0.0


@dataclass
class CopilotState:
    asked_question_ids: list[str] = field(default_factory=list)
    domain_stats: dict[str, DomainStats] = field(default_factory=dict)
    current_difficulty: str = Difficulty.CORE.value
    history: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "asked_question_ids": self.asked_question_ids,
            "domain_stats": {
                domain: {
                    "asked": stats.asked,
                    "total_score": stats.total_score,
                    "weak": stats.weak,
                }
                for domain, stats in self.domain_stats.items()
            },
            "current_difficulty": self.current_difficulty,
            "history": self.history,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "CopilotState":
        domain_stats = {
            domain: DomainStats(**stats)
            for domain, stats in data.get("domain_stats", {}).items()
        }
        return cls(
            asked_question_ids=list(data.get("asked_question_ids", [])),
            domain_stats=domain_stats,
            current_difficulty=data.get("current_difficulty", Difficulty.CORE.value),
            history=list(data.get("history", [])),
        )
