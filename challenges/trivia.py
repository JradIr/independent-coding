from dataclasses import dataclass


@dataclass(frozen=True)
class TriviaQuestion:
    prompt: str
    expected_answer: str


TRIVIA_QUESTIONS: tuple[TriviaQuestion, ...] = (
    TriviaQuestion("What color is the sky?", "blue"),
    TriviaQuestion("What is 2+2?", "4"),
    TriviaQuestion("What color is the grass?", "green"),
)


def evaluate_answer(user_answer: str, expected_answer: str) -> bool:
    return user_answer.strip().casefold() == expected_answer.strip().casefold()


def run_trivia(questions: tuple[TriviaQuestion, ...]) -> int:
    score = 0
    for item in questions:
        user_answer = input(f"{item.prompt} ")
        if evaluate_answer(user_answer, item.expected_answer):
            score += 1
            print("Correct.")
        else:
            print(f"Incorrect. Expected: {item.expected_answer}")
    return score


def main() -> None:
    total = len(TRIVIA_QUESTIONS)
    score = run_trivia(TRIVIA_QUESTIONS)
    print(f"\nFinal Score: {score}/{total}")
    print("Complete the fifth green box.")


if __name__ == "__main__":
    main()
