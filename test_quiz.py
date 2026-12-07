import unittest

from quiz import LEVELS, is_correct, load_questions, normalize, pick_questions, score


class QuizTest(unittest.TestCase):
    def test_every_level_has_enough_valid_unique_questions(self):
        data = load_questions()
        for level in LEVELS:
            texts = [q["question"] for q in data[level]]
            self.assertGreaterEqual(len(texts), 5, level)
            self.assertEqual(len(texts), len(set(texts)), f"duplicate question in {level}")
            for q in data[level]:
                self.assertTrue(q["question"].strip() and q["answer"].strip(), q)

    def test_pick_gives_five_different_questions_without_touching_the_data(self):
        data = load_questions()
        before = [q["question"] for q in data["easy"]]
        picked = pick_questions(data, "easy")
        self.assertEqual(len(picked), 5)
        self.assertEqual(len({q["question"] for q in picked}), 5)
        self.assertEqual([q["question"] for q in data["easy"]], before)

    def test_unknown_level_is_refused(self):
        with self.assertRaises(ValueError):
            pick_questions(load_questions(), "impossible")

    def test_case_punctuation_articles_and_number_words_are_forgiven(self):
        self.assertTrue(is_correct("paris.", "Paris"))
        self.assertTrue(is_correct("7", "Seven"))
        self.assertTrue(is_correct("the pacific ocean", "Pacific Ocean"))
        self.assertTrue(is_correct("  Carbon   dioxide ", "Carbon Dioxide"))

    def test_wrong_answers_stay_wrong(self):
        self.assertFalse(is_correct("", "Paris"))
        self.assertFalse(is_correct("Rome", "Paris"))
        self.assertFalse(is_correct("1913", "1912"))
        self.assertFalse(is_correct("Mass", "Mars"))
        self.assertFalse(is_correct("Unit Central Processing", "Central Processing Unit"))  # word order matters

    def test_long_answers_tolerate_one_typo(self):
        self.assertTrue(is_correct("Leonardo da Vinc", "Leonardo da Vinci"))
        self.assertTrue(is_correct("Alexander Flemming", "Alexander Fleming"))

    def test_score_follows_the_order_of_the_questions(self):
        qs = [{"question": "a", "answer": "Paris"}, {"question": "b", "answer": "Rome"}]
        self.assertEqual(score(qs, ["paris", "madrid"]), [True, False])

    def test_normalize(self):
        self.assertEqual(normalize("The Seven!"), "7")


if __name__ == "__main__":
    unittest.main()
