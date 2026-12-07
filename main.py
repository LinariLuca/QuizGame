"""Console quiz game: choose a difficulty, answer 5 random questions, see the score and the right answers."""

import time

from quiz import LEVELS, load_questions, pick_questions, score


def ask_yes_no(prompt):
    """Keep asking until the user writes yes/y or no/n; returns True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("Please answer with yes/y or no/n 😡")


def ask_level():
    while True:
        level = input("Choose the difficulty (easy/medium/hard): ").strip().lower()
        if level in LEVELS:
            return level
        print("Please answer with easy / medium / hard 😡")


def play_round(questions):
    level = ask_level()
    picked = pick_questions(questions, level)
    answers = [input(f"{number}) {q['question']} ").strip() for number, q in enumerate(picked, start=1)]

    print(f"\n😎 You finished the game {level.upper()}, let me calculate the score...")
    time.sleep(1)
    results = score(picked, answers)
    for q, answer, ok in zip(picked, answers, results):
        print(("✅" if ok else "❌"), q["question"], "→", q["answer"] if not ok else answer)
    print(f"🤯 Your score: {sum(results)} out of {len(picked)}")


def main():
    questions = load_questions()
    print("Welcome to my quiz dear user 👻")
    try:
        while ask_yes_no("Do you want to play? "):
            play_round(questions)
            if not ask_yes_no("Play again? "):
                break
    except (EOFError, KeyboardInterrupt):  # Ctrl-D / Ctrl-C: leave quietly
        print()
    print("See you soon, I hope you will come back to try my game 🫠")


if __name__ == "__main__":
    main()
