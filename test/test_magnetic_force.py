import unittest

from algorithm.binary_search.magnetic_force import Solution


class TestMagneticForce(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_examples(self):
        self.assertEqual(3, self.solution.max_distance([1, 2, 3, 4, 7], 3))
        self.assertEqual(999999999, self.solution.max_distance([5, 4, 3, 2, 1, 1000000000], 2))

    def test_all_baskets_used(self):
        self.assertEqual(2, self.solution.max_distance([9, 1, 5, 3], 4))

    def test_two_balls_use_full_range(self):
        self.assertEqual(999999999, self.solution.max_distance([1000000000, 1], 2))

    def test_even_spacing_and_greedy_skip(self):
        self.assertEqual(3, self.solution.max_distance([1, 2, 4, 8, 9], 3))


if __name__ == "__main__":
    unittest.main()
