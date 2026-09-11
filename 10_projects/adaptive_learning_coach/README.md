# Adaptive AI Learning Coach — Tutor Engine v0.1

This small project supports the learning journey; it does not replace the
roadmap. The roadmap decides **what** to learn. This engine decides **how** to
continue one lesson based on explicit Python state.

## Flow

```text
lesson → concept → explanation/question → answer
                                      ↓
                            deterministic evaluator
                                      ↓
                   MASTERED / PARTIAL / NEEDS_REVIEW
                                      ↓
                         retry or advance to next concept
```

The v0.1 evaluator is deliberately deterministic. A later LLM may generate
explanations and evaluate nuanced answers, but Python will continue to own
state, retries, transitions, and persistence.

## Run

```bash
uv run python 10_projects/adaptive_learning_coach/run_tutor.py
uv run pytest 10_projects/adaptive_learning_coach/test_engine.py -q
```

Progress is persisted in `tutor_state.json`. It starts at the current Day 1
concept, `what_is_machine_learning`, with status `LEARNING`.
