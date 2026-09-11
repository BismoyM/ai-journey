"""Transition tests for Tutor Engine v0.1."""

import json

import pytest

from engine import TutorEngine
from models import TutorStatus


def make_engine(tmp_path, max_attempts=3):
    return TutorEngine(state_path=tmp_path / "state.json", max_attempts=max_attempts)


def test_new_lesson(tmp_path):
    tutor = make_engine(tmp_path)
    assert tutor.state.status == TutorStatus.LEARNING
    assert tutor.state.concept_id == "what_is_machine_learning"
    assert tutor.state.attempts == 0


def test_correct_answer_mastered(tmp_path):
    tutor = make_engine(tmp_path)
    status = tutor.evaluate_answer("after the examples and answers")
    assert status == TutorStatus.MASTERED
    assert tutor.state.confidence == 1.0


def test_partial_answer(tmp_path):
    tutor = make_engine(tmp_path)
    status = tutor.evaluate_answer("after")
    assert status == TutorStatus.PARTIAL
    assert tutor.state.confidence == 0.5


def test_incorrect_answer_needs_review(tmp_path):
    tutor = make_engine(tmp_path)
    status = tutor.evaluate_answer("before the examples")
    assert status == TutorStatus.NEEDS_REVIEW
    assert tutor.state.attempts == 1


def test_retry_returns_to_learning(tmp_path):
    tutor = make_engine(tmp_path)
    tutor.evaluate_answer("before")
    tutor.retry()
    assert tutor.state.status == TutorStatus.LEARNING
    assert tutor.state.attempts == 1


def test_maximum_retry_handling(tmp_path):
    tutor = make_engine(tmp_path, max_attempts=2)
    tutor.evaluate_answer("before")
    tutor.evaluate_answer("still before")
    assert tutor.state.status == TutorStatus.NEEDS_REVIEW
    with pytest.raises(RuntimeError, match="Maximum attempts"):
        tutor.retry()


def test_progression_to_next_concept(tmp_path):
    tutor = make_engine(tmp_path)
    tutor.evaluate_answer("after the examples and answers")
    next_concept = tutor.advance()
    assert next_concept is not None
    assert next_concept.concept_id == "data"
    assert tutor.state.attempts == 0
    assert tutor.state.status == TutorStatus.LEARNING


def test_state_persistence_and_recovery(tmp_path):
    state_path = tmp_path / "state.json"
    tutor = TutorEngine(state_path=state_path)
    tutor.evaluate_answer("after")
    recovered = TutorEngine(state_path=state_path)
    assert recovered.state.status == TutorStatus.PARTIAL
    assert recovered.state.attempts == 1
    payload = json.loads(state_path.read_text(encoding="utf-8"))
    assert payload["concept_id"] == "what_is_machine_learning"
