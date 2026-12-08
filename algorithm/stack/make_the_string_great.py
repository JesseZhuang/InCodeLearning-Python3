"""LeetCode 1544, easy, tags: string, stack."""


class Solution:
    def makeGood(self, s: str) -> str:
        stack: list[str] = []
        for char in s:  # O(n): each character is pushed once and popped at most once
            if stack and abs(ord(stack[-1]) - ord(char)) == 32:
                stack.pop()
            else:
                stack.append(char)
        return "".join(stack)  # Time O(n), Space O(n)
