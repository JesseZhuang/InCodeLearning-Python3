"""Tests for LeetCode 502. IPO."""

import unittest

from algorithm.heap.ipo import Solution


class TestIPO(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_example1_unlocks_projects_with_first_profit(self):
        self.assertEqual(
            4,
            self.solution.findMaximizedCapital(2, 0, [1, 2, 3], [0, 1, 1]),
        )

    def test_example2(self):
        self.assertEqual(
            6,
            self.solution.findMaximizedCapital(3, 0, [1, 2, 3], [0, 1, 2]),
        )

    def test_no_project_is_affordable(self):
        self.assertEqual(
            0,
            self.solution.findMaximizedCapital(2, 0, [5, 10], [3, 5]),
        )

    def test_choose_highest_profit_among_affordable_projects(self):
        self.assertEqual(
            7,
            self.solution.findMaximizedCapital(2, 2, [1, 2, 3], [0, 1, 2]),
        )

    def test_k_can_exceed_number_of_projects(self):
        self.assertEqual(
            3,
            self.solution.findMaximizedCapital(5, 0, [1, 2], [0, 0]),
        )


if __name__ == "__main__":
    unittest.main()
