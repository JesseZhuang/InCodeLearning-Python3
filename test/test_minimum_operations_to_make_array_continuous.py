import unittest

from algorithm.array.minimum_operations_to_make_array_continuous import Solution, Solution2


class TestMinimumOperationsToMakeArrayContinuous(unittest.TestCase):
    def setUp(self):
        self.solutions = [Solution(), Solution2()]

    def test_leetcode_examples(self):
        examples = [
            ([4, 2, 5, 3], 0),
            ([1, 2, 3, 5, 6], 1),
            ([1, 10, 100, 1000], 3),
        ]
        for solution in self.solutions:
            for nums, expected in examples:
                with self.subTest(solution=type(solution).__name__, nums=nums):
                    self.assertEqual(solution.minOperations(nums), expected)

    def test_duplicate_values_require_replacements(self):
        for solution in self.solutions:
            self.assertEqual(solution.minOperations([1, 2, 2, 3]), 1)

    def test_all_values_equal(self):
        for solution in self.solutions:
            self.assertEqual(solution.minOperations([5, 5, 5, 5]), 3)

    def test_single_value_is_already_continuous(self):
        for solution in self.solutions:
            self.assertEqual(solution.minOperations([1_000_000_000]), 0)

    def test_values_near_constraint_limit(self):
        for solution in self.solutions:
            self.assertEqual(
                solution.minOperations([999_999_999, 1_000_000_000, 1, 2]), 2
            )

    def test_large_gaps(self):
        for solution in self.solutions:
            self.assertEqual(solution.minOperations([10, 20, 30, 40, 50]), 4)


if __name__ == '__main__':
    unittest.main()
