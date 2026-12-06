from bisect import bisect_left


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        unique_nums = sorted(set(nums))
        right = 0
        max_window = 0

        # Sorting costs O(n log n); the right pointer advances at most n times,
        # so the scan is O(n). The deduplicated list uses O(n) extra space.
        for left, start in enumerate(unique_nums):
            while right < len(unique_nums) and unique_nums[right] - start < n:
                right += 1
            max_window = max(max_window, right - left)

        return n - max_window


class Solution2:
    def minOperations(self, nums: list[int]) -> int:
        n = len(nums)
        unique_nums = sorted(set(nums))
        max_window = 0

        # Sorting plus n binary searches costs O(n log n); the unique list uses
        # O(n) extra space.
        for left, start in enumerate(unique_nums):
            right = bisect_left(unique_nums, start + n)
            max_window = max(max_window, right - left)

        return n - max_window
