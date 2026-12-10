"""Tests for LeetCode 343. Integer Break."""

import unittest

from algorithm.dp.integer_break import Solution, Solution2


class TestIntegerBreak(unittest.TestCase):
    def setUp(self):
        self.solutions = [Solution(), Solution2()]

    def test_small_values_and_remainder_cases(self):
        expected = {2: 1, 3: 2, 4: 4, 5: 6, 7: 12, 8: 18}
        for solution in self.solutions:
            for n, product in expected.items():
                with self.subTest(solution=solution.__class__.__name__, n=n):
                    self.assertEqual(solution.integerBreak(n), product)

    def test_examples_and_maximum_constraint(self):
        expected = {10: 36, 58: 1549681956}
        for solution in self.solutions:
            for n, product in expected.items():
                with self.subTest(solution=solution.__class__.__name__, n=n):
                    self.assertEqual(solution.integerBreak(n), product)


if __name__ == "__main__":
    unittest.main()
