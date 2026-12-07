"""LeetCode 63 Unique Paths II, medium"""
from typing import List


class Solution:
    """1D rolling DP"""

    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        n = len(obstacleGrid[0])
        dp = [0] * n  # space O(n)
        dp[0] = 1
        for row in obstacleGrid:  # outer O(m)
            for j in range(n):  # inner O(n), together O(m*n)
                if row[j] == 1:
                    dp[j] = 0
                elif j > 0:
                    dp[j] += dp[j - 1]
        return dp[-1]


class Solution2:
    """2D DP, does not mutate input"""

    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        dp = [[0] * (n + 1) for _ in range(m + 1)]  # space O(m*n)
        dp[0][1] = 1
        for i in range(1, m + 1):  # outer O(m)
            for j in range(1, n + 1):  # inner O(n), together O(m*n)
                if obstacleGrid[i - 1][j - 1] == 0:
                    dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
        return dp[m][n]
