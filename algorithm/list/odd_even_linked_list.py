"""LeetCode 328, medium, tags: linked list."""

from typing import Optional

from algorithm.jzstruct.list_node import ListNode


class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """Group nodes by 1-based position with O(n) time and O(1) extra space."""
        if not head or not head.next:
            return head

        odd_tail = head
        even_head = even_tail = head.next
        while even_tail and even_tail.next:
            odd_tail.next = even_tail.next
            odd_tail = odd_tail.next
            even_tail.next = odd_tail.next
            even_tail = even_tail.next

        odd_tail.next = even_head
        return head
