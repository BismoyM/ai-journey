"""Day 1 content used by Tutor Engine v0.1.

The engine owns state and transitions. This file owns lesson content.
"""

from models import Concept, Lesson, Question


DAY_01 = Lesson(
    day=1,
    title="Hello, AI",
    concepts=(
        Concept(
            concept_id="what_is_machine_learning",
            title="What is machine learning?",
            explanation=(
                "Machine learning studies examples with known answers, finds "
                "patterns, and creates a model that can make a prediction "
                "for a new example."
            ),
            question=Question(
                prompt=(
                    "In the machine-learning flow, does the model/rule appear "
                    "before the examples, or after the examples and answers?"
                ),
                accepted_signals=("after", "examples and answers"),
            ),
            visual_path=(
                "02_ml_foundations/day01_iris_hello_ai/visuals/"
                "00_what_is_ml.png"
            ),
        ),
        Concept(
            concept_id="data",
            title="Data",
            explanation=(
                "Data is the information given to the computer, such as "
                "failed retries and country for a login."
            ),
            question=Question(
                prompt="What are the two pieces of data in a login record?",
                accepted_signals=("failed retries", "foreign country"),
            ),
        ),
    ),
)
