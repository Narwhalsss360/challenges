from random import randint
from typing import Generator, List, Literal, Any


def in_order(a: List[int], b: List[int]) -> Generator[int, Any, None]:
    i, j = 0, 0
    while True:
        if i == len(a) and j == len(b):
            return
        if i == len(a):
            yield b[j]
            j += 1
        elif j == len(b):
            yield a[i]
            i += 1
        elif a[i] <= b[j]:
            yield a[i]
            i += 1
        else:
            yield b[j]
            j += 1


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        n: int = len(nums1) + len(nums2)
        m, dual = n // 2, (n % 2 == 0)

        in_order_iter = iter(in_order(nums1, nums2))
        if m == 0:
            return next(in_order_iter)

        last: int | None = None
        for _ in range(m):
            last = next(in_order_iter)
        assert last is not None

        if dual:
            return (last + next(in_order_iter)) / 2

        return next(in_order_iter)


test_lists: list[tuple[list[int], list[int]]] = [
    ([1], []),
    ([], [1]),
    ([1], [2]),
    ([1, 2], [3]),
    ([1], [2, 3]),
    ([1, 3], [2]),
    ([1, 2, 3], [4]),
    ([1, 2], [3, 4]),
    ([1], [2, 3, 4]),
    ([1, 4], [2, 3]),
    ([1, 3, 4], [2]),
    ([1, 3], [2, 4]),
    ([1, 2, 3], [4]),
    ([1, 2], [3, 4]),
    ([1, 2, 3], [4, 5]),
    ([1, 2], [3, 4, 5]),
    ([1], [2, 3, 4, 5]),
    ([1, 4], [2, 3, 5]),
    ([1, 3, 4], [2, 5]),
    ([1, 3], [2, 4, 5]),
    ([1, 2, 3], [4, 5]),
    ([1, 2], [3, 4, 5]),
    ([1, 2, 3, 5], [4]),
    ([1, 2, 5], [3, 4]),
    ([1, 5], [2, 3, 4]),
    ([1, 4, 5], [2, 3]),
    ([1, 3, 4, 5], [2]),
    ([1, 3, 5], [2, 4]),
    ([1, 2, 3, 5], [4]),
    ([1, 2, 5], [3, 4]),
    ([1, 2, 3], [4, 5, 6]),
    ([1, 2], [3, 4, 5, 6]),
    ([1], [2, 3, 4, 5, 6]),
    ([1, 4], [2, 3, 5, 6]),
    ([1, 3, 4], [2, 5, 6]),
    ([1, 3], [2, 4, 5, 6]),
    ([1, 2, 3], [4, 5, 6]),
    ([1, 2], [3, 4, 5, 6]),
    ([1, 2, 3, 5, 6], [4]),
    ([1, 2, 5, 6], [3, 4]),
    ([1, 5, 6], [2, 3, 4]),
    ([1, 4, 5, 6], [2, 3]),
    ([1, 3, 4, 5, 6], [2]),
    ([1, 3, 5, 6], [2, 4]),
    ([1, 2, 3, 5, 6], [4]),
    ([1, 2, 5, 6], [3, 4]),
    (list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000)))), list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000))))),
    (list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000)))), list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000))))),
    (list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000)))), list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000))))),
    (list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000)))), list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000))))),
    (list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000)))), list(sorted(randint(-10000, 10000) for i in range(randint(0, 5000))))),
]


for a, b in test_lists:
    print(f"{(a, b)} -> {list(in_order(a, b))}, ", end="")
    print(Solution().findMedianSortedArrays(a, b))

# print(f"{list(in_order([], []))=}")
# print(f"{list(in_order([1], []))=}")
# print(f"{list(in_order([], [1]))=}")
# print(f"{list(in_order([1], [2]))=}")
# print(f"{list(in_order([1, 2], [3]))=}")
# print(f"{list(in_order([1], [2, 3]))=}")
# print(f"{list(in_order([1, 3], [2]))=}")
# print(f"{list(in_order([1, 2, 3], [4]))=}")
# print(f"{list(in_order([1, 2], [3, 4]))=}")
# print(f"{list(in_order([1], [2, 3, 4]))=}")
# print(f"{list(in_order([1, 4], [2, 3]))=}")
# print(f"{list(in_order([1, 3, 4], [2]))=}")
# print(f"{list(in_order([1, 3], [2, 4]))=}")
# print(f"{list(in_order([1, 2, 3], [4]))=}")
# print(f"{list(in_order([1, 2], [3, 4]))=}")
# print(f"{Solution().findMedianSortedArrays([1, 3], [])=}")
# print(f"{Solution().findMedianSortedArrays([1, 3], [2])=}")
# print(f"{Solution().findMedianSortedArrays([1, 2, 3], [])=}")
# print(f"{Solution().findMedianSortedArrays([1, 3], [2, 4])=}")
# print(f"{Solution().findMedianSortedArrays([1, 2], [3, 4])=}")
# print(f"{Solution().findMedianSortedArrays([1, 3, 5], [2, 4])=}")
# print(f"{Solution().findMedianSortedArrays([0, 0, 0, 0, 0], [-1, 0, 0, 0, 0, 0, 1])=}")
# print(f"{Solution().findMedianSortedArrays([1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17])=}")
# print(f"{Solution().findMedianSortedArrays([1, 2, 3, 4, 5], [6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17])=}")



