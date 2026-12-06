"""
k Largest — Level 2

Given a list of integers and an integer k, return the k largest values in
DESCENDING order. If k is 0 return an empty list; if k exceeds the list length,
return all values sorted descending.

heapq only builds MIN-heaps, so use the negation trick: push -x for every x, pop
the (negated) minimum, and negate it back. Guard k against the list length.

Examples:
  k_largest([5, 1, 3, 2, 4], 2) → [5, 4]
  k_largest([5, 1, 3, 2, 4], 0) → []
  k_largest([7], 3)             → [7]
  k_largest([1, 2, 3, 4], 4)    → [4, 3, 2, 1]

Constraints:
  - 0 <= k, len(nums) <= 100_000
  - O(n + k log n) time
"""

import heapq


def k_largest(nums: list[int], k: int) -> list[int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", k_largest([5, 1, 3, 2, 4], 2), [5, 4])
check("2 (edge: k=0)", k_largest([5, 1, 3, 2, 4], 0), [])
check("3 (edge: single)", k_largest([7], 3), [7])
check("4 (k = len)", k_largest([1, 2, 3, 4], 4), [4, 3, 2, 1])
