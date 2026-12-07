"""
Quiz logic (no input() and no print()), so it can be tested and reused by other interfaces.

Questions are stored in question_game.json as {"easy": [...], "medium": [...], "hard": [...]},
where every question is {"question": str, "answer": str}.
"""

import difflib
import json
import random
import re
from pathlib import Path

LEVELS = ("easy", "medium", "hard")
QUESTIONS_PER_GAME = 5
# The file is looked up next to this script, so the game works from any folder.
DEFAULT_QUESTIONS_FILE = Path(__file__).with_name("question_game.json")

NUMBER_WORDS = {
    "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6",
    "seven": "7", "eight": "8", "nine": "9", "ten": "10", "eleven": "11", "twelve": "12",
}
ARTICLES = {"the", "a", "an"}


def load_questions(path=DEFAULT_QUESTIONS_FILE):
    """Read the question file and return {level: [question dicts]}."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def pick_questions(questions, level, count=QUESTIONS_PER_GAME):
    """Return `count` random questions of the given level (fewer if the level has fewer).

    random.sample works on a copy, so the loaded data is never reordered.
    """
    if level not in LEVELS:
        raise ValueError(f"Level must be one of {', '.join(LEVELS)}")
    available = questions[level]
    return random.sample(available, min(count, len(available)))


def normalize(text):
    """Make two answers comparable: lower case, no punctuation, no articles, numbers as digits."""
    words = re.findall(r"[\w']+", text.lower())
    words = [NUMBER_WORDS.get(word, word) for word in words if word not in ARTICLES]
    return " ".join(words)


def is_correct(user_answer, right_answer):
    """True if the answers match after normalising.

    A small typo is forgiven only for long answers: "Leonardo da Vinc" passes, but short
    answers and numbers must be exact, otherwise "Mars" and "Mass" (or 1912 and 1913) would match.
    """
    given, expected = normalize(user_answer), normalize(right_answer)
    if not given:
        return False
    if given == expected:
        return True
    if len(expected) >= 8 and not any(ch.isdigit() for ch in expected):
        return difflib.SequenceMatcher(None, given, expected).ratio() >= 0.9
    return False


def score(questions, answers):
    """Compare the user's answers with the questions, in order. Returns a list of True/False."""
    return [is_correct(answer, q["answer"]) for q, answer in zip(questions, answers)]
