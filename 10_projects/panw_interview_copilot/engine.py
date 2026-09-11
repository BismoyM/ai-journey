"""Deterministic interview engine for the PANW Interview Copilot v0.1.

Python code owns: question selection, weak-area tracking, difficulty
adaptation, and persistence. Answer evaluation is deterministic keyword
matching for now (see AnswerEvaluator); an LLMProvider can replace/augment
it later without touching this state machine.
"""

import json
from pathlib import Path

from llm_provider import LLMProvider
from models import CopilotState, Difficulty, DomainStats, EvaluationResult, Question
from question_bank import QUESTIONS

DEFAULT_STATE_PATH = Path(__file__).parent / "copilot_state.json"

# A domain is "weak" once its average score across asked questions drops
# below this threshold (and at least one question has been asked).
WEAK_THRESHOLD = 0.5

# Difficulty ladder used for adaptation.
DIFFICULTY_ORDER = (Difficulty.CORE, Difficulty.ADVANCED, Difficulty.EXPERT)


class AnswerEvaluator:
    """Deterministic keyword-based grading of a free-text answer."""

    @staticmethod
    def evaluate(question: Question, answer_text: str) -> EvaluationResult:
        answer_lower = answer_text.lower()
        correct = [c for c in question.expected_concepts if c in answer_lower]
        missing = [c for c in question.expected_concepts if c not in answer_lower]
        # v0.1 has no negative/incorrect-signal dictionary yet; kept as an
        # explicit empty list so the shape matches future LLM-based grading.
        incorrect: list[str] = []
        score = len(correct) / len(question.expected_concepts) if question.expected_concepts else 0.0
        return EvaluationResult(
            correct_concepts=correct,
            missing_concepts=missing,
            incorrect_signals=incorrect,
            score=score,
        )


class InterviewEngine:
    def __init__(
        self,
        state_path: Path | None = None,
        evaluator: AnswerEvaluator | None = None,
        llm_provider: LLMProvider | None = None,
    ):
        self.state_path = state_path or DEFAULT_STATE_PATH
        self.evaluator = evaluator or AnswerEvaluator()
        self.llm_provider = llm_provider  # unused in v0.1, wired for future use
        self.state = self._load_or_create_state()

    # ---------------- persistence ----------------

    def _load_or_create_state(self) -> CopilotState:
        if self.state_path.exists():
            data = json.loads(self.state_path.read_text())
            return CopilotState.from_dict(data)
        return CopilotState()

    def save(self) -> None:
        self.state_path.write_text(json.dumps(self.state.to_dict(), indent=2))

    # ---------------- question selection ----------------

    def _candidate_questions(self) -> tuple[Question, ...]:
        """Questions not yet asked, filtered to the current difficulty,
        preferring weak domains first."""
        unused = [q for q in QUESTIONS if q.question_id not in self.state.asked_question_ids]
        if not unused:
            return ()

        # Weak domains take priority regardless of difficulty -- we want to
        # re-probe a weak area before moving on, even if that means a
        # different difficulty question from that domain.
        weak_domains = {
            domain
            for domain, stats in self.state.domain_stats.items()
            if stats.weak
        }
        if weak_domains:
            weak_pool = [q for q in unused if q.domain.value in weak_domains]
            if weak_pool:
                return tuple(weak_pool)

        current_difficulty = Difficulty(self.state.current_difficulty)
        same_difficulty = [q for q in unused if q.difficulty == current_difficulty]
        return tuple(same_difficulty or unused)

    def next_question(self) -> Question | None:
        candidates = self._candidate_questions()
        return candidates[0] if candidates else None

    # ---------------- evaluation + tracking ----------------

    def submit_answer(self, question: Question, answer_text: str) -> EvaluationResult:
        result = self.evaluator.evaluate(question, answer_text)

        self.state.asked_question_ids.append(question.question_id)

        domain_key = question.domain.value
        stats = self.state.domain_stats.get(domain_key, DomainStats())
        stats.asked += 1
        stats.total_score += result.score
        stats.weak = stats.average_score < WEAK_THRESHOLD
        self.state.domain_stats[domain_key] = stats

        self.state.history.append(
            {
                "question_id": question.question_id,
                "domain": domain_key,
                "difficulty": question.difficulty.value,
                "score": result.score,
                "correct_concepts": result.correct_concepts,
                "missing_concepts": result.missing_concepts,
            }
        )

        self._adapt_difficulty(result.score)
        return result

    def _adapt_difficulty(self, last_score: float) -> None:
        current = Difficulty(self.state.current_difficulty)
        idx = DIFFICULTY_ORDER.index(current)

        if last_score >= 0.75 and idx < len(DIFFICULTY_ORDER) - 1:
            self.state.current_difficulty = DIFFICULTY_ORDER[idx + 1].value
        elif last_score < 0.35 and idx > 0:
            self.state.current_difficulty = DIFFICULTY_ORDER[idx - 1].value
        # otherwise: stay at current difficulty

    def follow_up_for(self, question: Question) -> str | None:
        return question.follow_up

    def weak_domains(self) -> list[str]:
        return [d for d, s in self.state.domain_stats.items() if s.weak]
