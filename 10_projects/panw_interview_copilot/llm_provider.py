"""LLM provider interface for future AI-based answer grading.

v0.1 does NOT require an LLM. The engine works fully deterministically
with keyword-based evaluation (see engine.AnswerEvaluator). This module
only defines the interface/contract so a real provider (Claude, OpenAI,
local model, etc.) can be plugged in later WITHOUT changing engine.py's
state machine.

Python code remains the source of truth for state; an LLMProvider, if
supplied, only assists with judging free-text answers.
"""

from typing import Protocol

from models import EvaluationResult, Question


class LLMProvider(Protocol):
    """Contract for a pluggable AI answer grader.

    Any real implementation (e.g. wrapping the Claude API) must accept the
    question and the candidate's raw answer, and return an EvaluationResult
    equivalent to what the deterministic evaluator produces, so the engine
    can treat both interchangeably.
    """

    def evaluate(self, question: Question, answer_text: str) -> EvaluationResult:
        ...


class NullLLMProvider:
    """Placeholder provider used when no LLM is configured.

    Always raises -- this makes it explicit/impossible to silently fall
    back to "AI grading" that doesn't actually exist yet. The engine
    defaults to the deterministic AnswerEvaluator instead of this class.
    """

    def evaluate(self, question: Question, answer_text: str) -> EvaluationResult:
        raise NotImplementedError(
            "No LLM provider configured yet. This is a v0.1 interface "
            "placeholder -- wire up a real provider (e.g. Claude) here "
            "in a future version."
        )
