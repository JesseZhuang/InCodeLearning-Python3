"""LeetCode 343. Integer Break."""


class Solution:
    """Greedy split into threes: O(n) time and O(1) extra space."""

    def integerBreak(self, n: int) -> int:
        if n <= 3:
            return n - 1

        product = 1
        while n > 4:  # O(n) iterations, taking one factor of 3 each time
            product *= 3
            n -= 3
        return product * n


class Solution2:
    """Bottom-up dynamic programming: O(n^2) time and O(n) extra space."""

    def integerBreak(self, n: int) -> int:
        best = [0] * (n + 1)
        best[1] = 1
        for total in range(2, n + 1):  # O(n)
            for first in range(1, total):  # O(n), together O(n^2)
                best[total] = max(best[total], first * max(total - first, best[total - first]))
        return best[n]
