"""
k Smallest — Level 1

Given a list of integers and an integer k, return the k smallest values in
ASCENDING order. If k is 0 return an empty list; if k is larger than the list,
return all values sorted ascending.

Use a heap: heapify the list, then heappop k times (guarding k against the list
length). Do NOT just call sorted(nums)[:k] — the point is to practice heapq.

Examples:
  k_smallest([5, 1, 3, 2, 4], 3) → [1, 2, 3]
  k_smallest([5, 1, 3, 2, 4], 0) → []
  k_smallest([9], 1)             → [9]
  k_smallest([3, 1, 2], 5)       → [1, 2, 3]   # k > len -> all

Constraints:
  - 0 <= k, len(nums) <= 100_000
  - O(n + k log n) time
"""

import heapq


def k_smallest(nums: list[int], k: int) -> list[int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", k_smallest([5, 1, 3, 2, 4], 3), [1, 2, 3])
check("2 (edge: k=0)", k_smallest([5, 1, 3, 2, 4], 0), [])
check("3 (edge: single)", k_smallest([9], 1), [9])
check("4 (k > len)", k_smallest([3, 1, 2], 5), [1, 2, 3])
