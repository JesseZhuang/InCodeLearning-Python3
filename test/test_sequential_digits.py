from unittest import TestCase

from algorithm.jzarray.sequential_digits import Solution, Solution2


class TestSequentialDigits(TestCase):
    def setUp(self):
        self.solutions = [Solution(), Solution2()]

    def test_sequential_digits(self):
        cases = [
            (100, 300, [123, 234]),
            (1000, 13000, [1234, 2345, 3456, 4567, 5678, 6789, 12345]),
            (234, 678, [234, 345, 456, 567, 678]),
            (10, 11, []),
            (12, 12, [12]),
            (123456789, 1000000000, [123456789]),
        ]
        for solution in self.solutions:
            for low, high, expected in cases:
                with self.subTest(solution=solution.__class__.__name__, low=low, high=high):
                    self.assertEqual(solution.sequentialDigits(low, high), expected)
