import unittest

from algorithm.stack.make_the_string_great import Solution


class TestMakeTheStringGreat(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_single_character_is_unchanged(self):
        self.assertEqual("a", self.solution.makeGood("a"))

    def test_opposite_case_pair_is_removed(self):
        self.assertEqual("", self.solution.makeGood("aA"))

    def test_repeated_cancellations_cascade(self):
        self.assertEqual("", self.solution.makeGood("abBAcC"))

    def test_same_case_letters_are_not_removed(self):
        self.assertEqual("aaBB", self.solution.makeGood("aaBB"))

    def test_standard_example_removes_adjacent_pair(self):
        self.assertEqual("leetcode", self.solution.makeGood("leEeetcode"))
