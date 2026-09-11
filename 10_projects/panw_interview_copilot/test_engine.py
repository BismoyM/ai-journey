"""Pytest coverage for the PANW Interview Copilot engine (v0.1)."""

import json

import pytest

from engine import AnswerEvaluator, InterviewEngine
from models import CopilotState, Difficulty
from question_bank import QUESTIONS, question_by_id


@pytest.fixture
def state_path(tmp_path):
    return tmp_path / "copilot_state.json"


@pytest.fixture
def engine(state_path):
    return InterviewEngine(state_path=state_path)


def test_new_engine_starts_at_core_difficulty_with_no_history(engine):
    assert engine.state.current_difficulty == Difficulty.CORE.value
    assert engine.state.asked_question_ids == []
    assert engine.state.history == []


def test_next_question_returns_unused_question_at_current_difficulty(engine):
    q = engine.next_question()
    assert q is not None
    assert q.question_id not in engine.state.asked_question_ids
    assert q.difficulty == Difficulty.CORE


def test_strong_answer_identifies_correct_concepts_and_high_score():
    q = question_by_id("net-02")
    answer = (
        "TCP is connection-oriented with retransmission and ordering "
        "guarantees; UDP is connectionless. I'd insist on UDP-specific "
        "coverage for real-time VoIP traffic where packet loss is tolerated."
    )
    result = AnswerEvaluator.evaluate(q, answer)
    assert result.score > 0.8
    assert "connection-oriented" in result.correct_concepts
    assert "connectionless" in result.correct_concepts
    assert result.missing_concepts == [] or len(result.missing_concepts) <= 1


def test_weak_answer_has_low_score_and_missing_concepts():
    q = question_by_id("net-02")
    answer = "TCP and UDP are both network protocols."
    result = AnswerEvaluator.evaluate(q, answer)
    assert result.score < 0.3
    assert len(result.missing_concepts) > 0


def test_submit_answer_records_history_and_marks_asked(engine):
    q = engine.next_question()
    result = engine.submit_answer(q, "a decent answer with some keywords")
    assert q.question_id in engine.state.asked_question_ids
    assert len(engine.state.history) == 1
    assert engine.state.history[0]["question_id"] == q.question_id
    assert engine.state.history[0]["score"] == result.score


def test_domain_marked_weak_after_low_scoring_answer(engine):
    q = question_by_id("net-02")
    engine.submit_answer(q, "no idea, just guessing here")
    stats = engine.state.domain_stats[q.domain.value]
    assert stats.weak is True
    assert stats.asked == 1


def test_weak_domain_questions_are_prioritized(engine):
    # Force networking_fundamentals to be weak.
    weak_q = question_by_id("net-02")
    engine.submit_answer(weak_q, "no idea")
    assert "networking_fundamentals" in engine.weak_domains()

    next_q = engine.next_question()
    assert next_q is not None
    assert next_q.domain.value == "networking_fundamentals"


def test_difficulty_escalates_after_strong_answer(engine):
    q = question_by_id("net-02")
    strong_answer = (
        "connection-oriented, connectionless, retransmission, ordering, "
        "real-time, voip, packet loss"
    )
    engine.submit_answer(q, strong_answer)
    assert engine.state.current_difficulty == Difficulty.ADVANCED.value


def test_difficulty_de_escalates_after_very_weak_answer(engine):
    # First push to ADVANCED.
    q1 = question_by_id("net-02")
    engine.submit_answer(
        q1,
        "connection-oriented connectionless retransmission ordering "
        "real-time voip packet loss",
    )
    assert engine.state.current_difficulty == Difficulty.ADVANCED.value

    q2 = engine.next_question()
    assert q2.difficulty == Difficulty.ADVANCED
    engine.submit_answer(q2, "not sure honestly")
    assert engine.state.current_difficulty == Difficulty.CORE.value


def test_next_question_returns_none_once_bank_exhausted(engine):
    for q in QUESTIONS:
        # bypass difficulty filtering by submitting every question directly
        engine.submit_answer(q, "some generic answer")
    assert engine.next_question() is None


def test_state_persists_to_disk(engine, state_path):
    q = engine.next_question()
    engine.submit_answer(q, "connection-oriented answer")
    engine.save()

    assert state_path.exists()
    data = json.loads(state_path.read_text())
    assert data["asked_question_ids"] == [q.question_id]


def test_state_recovers_from_disk(state_path):
    engine1 = InterviewEngine(state_path=state_path)
    q = engine1.next_question()
    engine1.submit_answer(q, "connection-oriented answer")
    engine1.save()

    engine2 = InterviewEngine(state_path=state_path)
    assert engine2.state.asked_question_ids == [q.question_id]
    assert engine2.state.history == engine1.state.history
    # The recovered engine must not re-ask the same question.
    next_q = engine2.next_question()
    assert next_q is None or next_q.question_id != q.question_id


def test_copilot_state_round_trip_serialization():
    state = CopilotState()
    state.asked_question_ids.append("net-01")
    state.current_difficulty = Difficulty.ADVANCED.value
    state.history.append({"question_id": "net-01", "score": 0.9})

    data = state.to_dict()
    restored = CopilotState.from_dict(data)

    assert restored.asked_question_ids == ["net-01"]
    assert restored.current_difficulty == Difficulty.ADVANCED.value
    assert restored.history == [{"question_id": "net-01", "score": 0.9}]
