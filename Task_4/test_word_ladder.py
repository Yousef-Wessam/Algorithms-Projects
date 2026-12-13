import unittest
from main import word_ladder, one_letter_apart

class TestWordLadder(unittest.TestCase):
    def setUp(self):
        self.words = {"cat", "cot", "cog", "dog", "dot", "dat"}

    def test_finds_shortest_path(self):
        path = word_ladder("cat", "dog", self.words)
        self.assertIsNotNone(path)
        self.assertEqual(path[0], "cat")
        self.assertEqual(path[-1], "dog")
        self.assertEqual(len(path) - 1, 3)
        self.assertTrue(all(one_letter_apart(a, b) for a, b in zip(path, path[1:])))

    def test_start_equals_target(self):
        self.assertEqual(word_ladder("cat", "cat", self.words), ["cat"])

    def test_no_path(self):
        self.assertIsNone(word_ladder("cat", "zzz", self.words))

    def test_different_lengths(self):
        self.assertIsNone(word_ladder("cat", "dogs", self.words))

    def test_one_letter_apart(self):
        self.assertTrue(one_letter_apart("cat", "cot"))
        self.assertFalse(one_letter_apart("cat", "dog"))

if __name__ == "__main__":
    unittest.main()
