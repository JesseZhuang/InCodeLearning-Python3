"""test LeetCode 63 Unique Paths II"""
import unittest

from algorithm.dp.unique_paths_ii import Solution, Solution2


class TestUniquePathsII(unittest.TestCase):
    def setUp(self):
        self.solutions = [Solution(), Solution2()]

    def check(self, expected, grid):
        for sol in self.solutions:
            self.assertEqual(expected, sol.uniquePathsWithObstacles([r[:] for r in grid]))

    def test_example1(self):
        self.check(2, [[0, 0, 0], [0, 1, 0], [0, 0, 0]])

    def test_example2(self):
        self.check(1, [[0, 1], [0, 0]])

    def test_single_open(self):
        self.check(1, [[0]])

    def test_single_blocked(self):
        self.check(0, [[1]])

    def test_start_blocked(self):
        self.check(0, [[1, 0], [0, 0]])

    def test_end_blocked(self):
        self.check(0, [[0, 0], [0, 1]])

    def test_single_row_with_obstacle(self):
        self.check(0, [[0, 1, 0]])

    def test_single_column(self):
        self.check(1, [[0], [0], [0]])

    def test_wall(self):
        self.check(0, [[0, 0], [1, 1], [0, 0]])

    def test_no_obstacles_large(self):
        self.check(601080390, [[0] * 17 for _ in range(17)])  # C(32,16)

    def test_obstacle_middle_large(self):
        grid = [[0] * 17 for _ in range(17)]
        grid[8][8] = 1
        self.check(601080390 - 12870 * 12870, grid)  # minus paths through center


if __name__ == '__main__':
    unittest.main()
