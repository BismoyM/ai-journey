"""Simple CLI loop for the PANW Interview Copilot v0.1."""

from engine import InterviewEngine


def main() -> None:
    engine = InterviewEngine()
    print("=== PANW Interview Copilot v0.1 ===")
    print("Type your answer, or 'quit' to stop.\n")

    while True:
        question = engine.next_question()
        if question is None:
            print("No more questions left in the bank. Nice work.")
            break

        print(f"[{question.domain.value} | {question.difficulty.value}] {question.question_id}")
        print(question.prompt)
        answer = input("\nYour answer: ").strip()
        if answer.lower() == "quit":
            break

        result = engine.submit_answer(question, answer)
        print(f"\nScore: {result.score:.2f}")
        if result.correct_concepts:
            print(f"Hit: {', '.join(result.correct_concepts)}")
        if result.missing_concepts:
            print(f"Missing: {', '.join(result.missing_concepts)}")
        follow_up = engine.follow_up_for(question)
        if follow_up:
            print(f"\nFollow-up: {follow_up}")
        print(f"Current difficulty: {engine.state.current_difficulty}")
        print(f"Weak domains: {engine.weak_domains() or 'none yet'}")
        print("-" * 60)

        engine.save()


if __name__ == "__main__":
    main()
