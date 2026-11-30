import unittest

from algorithm.jzstruct.list_node import ListNode
from algorithm.list.odd_even_linked_list import Solution


def build(values):
    dummy = ListNode(0)
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def to_list(head, max_nodes):
    values = []
    while head:
        if len(values) >= max_nodes:
            raise AssertionError("result contains a cycle or extra nodes")
        values.append(head.val)
        head = head.next
    return values


class TestOddEvenLinkedList(unittest.TestCase):
    def setUp(self):
        self.solutions = [Solution()]

    def verify(self, values, expected):
        for solution in self.solutions:
            result = solution.oddEvenList(build(values))
            self.assertEqual(expected, to_list(result, len(values)))

    def test_example_one_odd_length(self):
        self.verify([1, 2, 3, 4, 5], [1, 3, 5, 2, 4])

    def test_example_two_even_length(self):
        self.verify([2, 1, 3, 5, 6, 4, 7], [2, 3, 6, 7, 1, 5, 4])

    def test_empty_list(self):
        self.verify([], [])

    def test_single_node(self):
        self.verify([42], [42])

    def test_two_nodes(self):
        self.verify([1, 2], [1, 2])

    def test_even_length_and_duplicate_negative_values(self):
        self.verify([-2, 7, -2, 7, 4, 4], [-2, -2, 4, 7, 7, 4])


if __name__ == "__main__":
    unittest.main()
