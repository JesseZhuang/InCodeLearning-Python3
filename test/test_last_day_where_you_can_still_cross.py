import unittest

from algorithm.graph.last_day_where_you_can_still_cross import Solution


class TestLastDayWhereYouCanStillCross(unittest.TestCase):
    def setUp(self):
        self.solutions = [Solution().latestDayToCrossBfs, Solution().latestDayToCrossUnionFind]

    def test_example1(self):
        cells = [[1, 1], [2, 1], [1, 2], [2, 2]]
        for solution in self.solutions:
            self.assertEqual(2, solution(2, 2, cells))

    def test_example2(self):
        cells = [[1, 1], [1, 2], [2, 1], [2, 2]]
        for solution in self.solutions:
            self.assertEqual(1, solution(2, 2, cells))

    def test_example3(self):
        cells = [
            [1, 2],
            [2, 1],
            [3, 3],
            [2, 2],
            [1, 1],
            [1, 3],
            [2, 3],
            [3, 2],
            [3, 1],
        ]
        for solution in self.solutions:
            self.assertEqual(3, solution(3, 3, cells))

    def test_last_open_top_cell(self):
        cells = [[1, 1], [1, 2], [1, 3], [2, 1], [2, 2], [2, 3]]
        for solution in self.solutions:
            self.assertEqual(2, solution(2, 3, cells))


if __name__ == "__main__":
    unittest.main()
