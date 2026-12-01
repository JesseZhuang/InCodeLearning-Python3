from collections import deque


class Solution:
    """Breadth-first generation by appending the next digit."""

    def sequentialDigits(self, low: int, high: int) -> list[int]:
        result = []
        queue = deque(range(1, 10))

        # Each of at most 45 sequential-digit prefixes is enqueued once: O(D^2) time.
        # The queue holds at most one level of the generation tree: O(D) auxiliary space.
        while queue:
            number = queue.popleft()
            if number > high:
                continue
            if number >= low:
                result.append(number)

            last_digit = number % 10
            if last_digit < 9:
                queue.append(number * 10 + last_digit + 1)

        return result


class Solution2:
    """Enumerate contiguous substrings of the fixed digit sequence."""

    def sequentialDigits(self, low: int, high: int) -> list[int]:
        digits = "123456789"
        result = []

        # There are at most 36 candidate substrings (O(D^2)); values use O(1) extra space.
        for length in range(2, len(digits) + 1):
            number = int(digits[:length])
            for start in range(10 - length):
                if low <= number <= high:
                    result.append(number)

                # Slide one position: remove the leading digit and append the next one.
                leading_digit = start + 1
                number = (number - leading_digit * 10 ** (length - 1)) * 10
                number += leading_digit + length

        return result
