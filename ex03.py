"""
k-th Largest Element — Level 3

Given a list of integers and an integer k (1 <= k <= len(nums)), return the k-th
largest value. Note this is the k-th largest by RANK, so duplicates count: in
[7, 7, 7] the 2nd largest is 7.

Do it with a size-k MIN-heap: push each value, and whenever the heap grows past
size k, pop the smallest. The heap then always holds the k largest values seen so
far, and its root h[0] — the smallest of those k — is the k-th largest overall.
This is O(n log k), cheaper than sorting when k is small.

Examples:
  kth_largest([3, 2, 1, 5, 6, 4], 2)             → 5
  kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4)    → 4
  kth_largest([1], 1)                            → 1
  kth_largest([7, 7, 7], 2)                      → 7

Constraints:
  - 1 <= k <= len(nums) <= 100_000
  - O(n log k) time
"""

import heapq


def kth_largest(nums: list[int], k: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", kth_largest([3, 2, 1, 5, 6, 4], 2), 5)
check("2", kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4)
check("3 (edge: single)", kth_largest([1], 1), 1)
check("4 (duplicates count)", kth_largest([7, 7, 7], 2), 7)
