# PANW Interview Copilot v0.1

Small, deterministic CLI tool to prep for a Senior Staff SQA Engineer
(SASE/SD-WAN) interview. Built to support prep, not replace it.

## Flow

```
next_question() -> Question
        |
    (you answer)
        |
submit_answer(question, answer_text)
        |
   AnswerEvaluator (keyword match)
        |
   correct / missing concepts + score
        |
   domain_stats updated -> weak-domain flag
        |
   difficulty adapts (CORE -> ADVANCED -> EXPERT, or back down)
        |
   history + state persisted to copilot_state.json
```

## Design

- `models.py` -- Domain/Difficulty enums, Question, EvaluationResult,
  DomainStats, CopilotState (JSON-serializable).
- `question_bank.py` -- senior-staff-level questions across all 8 JD
  domains (Networking Fundamentals, Routing, VPN, Networking Features,
  SASE/SD-WAN, QA/System Testing, Python Automation, AI).
- `engine.py` -- `InterviewEngine`: owns question selection, weak-area
  tracking, difficulty adaptation, and persistence. `AnswerEvaluator` is
  deterministic keyword matching -- no LLM required for v0.1.
- `llm_provider.py` -- `LLMProvider` Protocol interface (unimplemented
  `NullLLMProvider` stub) so a real AI grader can be wired in later
  without touching the state machine.
- `cli.py` -- minimal `input()`-based loop.
- `test_engine.py` -- pytest coverage for selection, scoring, weak-area
  tracking, difficulty adaptation, persistence, and recovery.

Python code is the sole source of truth for state, transitions, and
persistence. Any future LLM only grades free-text answers.

## Run

```
uv run python 10_projects/panw_interview_copilot/cli.py
uv run pytest 10_projects/panw_interview_copilot -q
```
