"""Tiny CLI for manually exercising Tutor Engine v0.1."""

from engine import TutorEngine


def main() -> None:
    tutor = TutorEngine()
    concept = tutor.current_concept()
    print(f"Day {tutor.state.day}: {concept.title}")
    print(f"Visual: {concept.visual_path or 'none'}")
    print(concept.explanation)
    print(f"\nQuestion: {concept.question.prompt}")
    answer = input("> ")
    status = tutor.evaluate_answer(answer)
    print(f"\nStatus: {status.value}")
    print(f"Attempts: {tutor.state.attempts}/{tutor.max_attempts}")


if __name__ == "__main__":
    main()
