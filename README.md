# 🧠 Quiz Game in Python

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/downloads/)

A **command-line quiz game** in Python. Choose a difficulty (**easy**, **medium** or **hard**), answer 5 random questions taken from a JSON file, and get your score together with the right answers.

---

## 🚀 Features

- ✅ 5 random questions every game, from three difficulty levels
- ✅ Questions and answers stored in a JSON file (easy to extend)
- ✅ Forgiving answer check: capital letters, punctuation, "the/a/an" and numbers written as words (`7` = `Seven`) are accepted; long answers also tolerate a small typo
- ✅ At the end you see which answers were right and the correct solution of the wrong ones
- ✅ Play again without restarting
- ✅ Game logic separated from the console (`quiz.py`) and covered by tests

---

## 📂 Project Structure

- **main.py** – Console interface: starts the game
- **quiz.py** – Questions, random choice and answer checking (no `input`/`print`)
- **question_game.json** – All questions and answers
- **test_quiz.py** – Automated tests

---

## ⚙️ Requirements

- Python 3.8+

No external libraries: only the standard library.

---

## 💡 How to Run

1. Clone this repository: `git clone https://github.com/LinariLuca/QuizGame.git`
2. `cd QuizGame`
3. `python3 main.py`
4. Answer the questions and try to get 5 out of 5

To run the tests: `python3 -m unittest -v`

To add questions, edit `question_game.json`: every entry is `{"question": "...", "answer": "..."}` under `easy`, `medium` or `hard`.

---

## 📌 Future work / possible improvements

1. A graphical interface
2. Save the best scores
3. More categories and languages

---

## 📬 Contact & Collaboration

For questions, suggestions, or collaborations on this or **other larger projects**, feel free to reach out:

📧 **luca.linari@gmail.com**
