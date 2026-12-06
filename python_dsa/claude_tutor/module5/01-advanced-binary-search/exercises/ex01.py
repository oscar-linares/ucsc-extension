"""
Count Values in a Range — Level 1

Given a list of integers `nums` and two integers `a` and `b` (with a <= b),
return how many elements of `nums` lie in the CLOSED interval [a, b]
(i.e. a <= value <= b). The list is NOT guaranteed to be sorted, so sort it
first, then use two binary searches — do not scan the whole list per call.

Examples:
  count_in_range([1, 3, 3, 5, 7, 9], 3, 7) → 4
  count_in_range([1, 2, 3, 4, 5], 1, 5)    → 5
  count_in_range([1, 2, 3, 4, 5], 6, 10)   → 0
  count_in_range([], 0, 5)                 → 0

Constraints:
  - len(nums) <= 100_000
  - O(n log n) to sort, then O(log n) for the count
"""

import bisect


def count_in_range(nums: list[int], a: int, b: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", count_in_range([1, 3, 3, 5, 7, 9], 3, 7), 4)
check("2 (all in range)", count_in_range([1, 2, 3, 4, 5], 1, 5), 5)
check("3 (none in range)", count_in_range([1, 2, 3, 4, 5], 6, 10), 0)
check("4 (edge: empty list)", count_in_range([], 0, 5), 0)
check("5 (edge: single element hit)", count_in_range([5], 5, 5), 1)
