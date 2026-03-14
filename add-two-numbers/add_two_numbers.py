from __future__ import annotations
from typing import Optional
from dataclasses import dataclass, field


# Definition for singly-linked list.
@dataclass
class ListNode:
    val: int = field(default=0)
    next: ListNode | None = field(default=None)


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if l1 is None and l2 is None:
            return ListNode()

        if l1 is None and l2 is not None:
            return l2

        if l2 is None and l1 is not None:
            return l1

        assert l2 is not None and l1 is not None

        l1_start: ListNode = l1
        carry: int = 0
        while True:
            assert l1 is not None

            l1.val += carry + (l2.val if l2 else 0)
            if l1.val >= 10:
                l1.val, carry = l1.val - 10, 1
            else:
                carry = 0

            if l1.next is None:
                if carry == 0 and getattr(l2, "next", None) is None:
                    return l1_start
                l1.next = ListNode()
            l1 = l1.next
            l2 = l2.next if l2 else None


def make_llist(l: list[int]) -> ListNode:
    start: ListNode = ListNode()
    if not l:
        return start

    curr: ListNode = start
    for i, n in enumerate(l):
        curr.val = n
        if i == len(l) - 1:
            break
        curr.next = ListNode()
        curr = curr.next

    return start


# print(f"{make_llist([])=}")
# print(f"{make_llist([3])=}")
# print(f"{make_llist([3, 2])=}")
# print(f"{make_llist([3, 2, 1])=}")

# print(f"{Solution().addTwoNumbers(None, None)=}")
# print(f"{Solution().addTwoNumbers(make_llist([1]), None)=}")
# print(f"{Solution().addTwoNumbers(None, make_llist([1]))=}")
# print(f"{Solution().addTwoNumbers(make_llist([0]), make_llist([0]))=}")
# print(f"{Solution().addTwoNumbers(make_llist([1]), make_llist([1]))=}")
# print(f"{Solution().addTwoNumbers(make_llist([1]), make_llist([9]))=}")
# print(f"{Solution().addTwoNumbers(make_llist([2, 4, 3]), make_llist([5, 6, 4]))=}")
print(f"{Solution().addTwoNumbers(make_llist([0]), make_llist([7, 3]))=}")

