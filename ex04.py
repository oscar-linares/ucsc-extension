"""
Merge k Sorted Lists — Level 3

You are given a list of lists, each already sorted in ascending order. Merge them
into a single ascending list and return it. Some inner lists may be empty; the
outer list may be empty.

Use a heap holding one "cursor" per non-empty list as a tuple
(value, list_index, element_index). Pop the smallest, append its value, then push
the next element from THAT SAME list. The list_index is a tie-breaker so equal
values never force a comparison of anything ambiguous, and the heap never holds
more than k items.

Examples:
  merge_sorted_lists([[1, 4, 5], [1, 3, 4], [2, 6]]) → [1, 1, 2, 3, 4, 4, 5, 6]
  merge_sorted_lists([])                             → []
  merge_sorted_lists([[]])                           → []
  merge_sorted_lists([[1], [0]])                     → [0, 1]

Constraints:
  - total number of elements across all lists <= 100_000
  - each inner list is sorted ascending
  - O(total log k) time, where k = number of lists
"""

import heapq


def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", merge_sorted_lists([[1, 4, 5], [1, 3, 4], [2, 6]]), [1, 1, 2, 3, 4, 4, 5, 6])
check("2 (edge: no lists)", merge_sorted_lists([]), [])
check("3 (edge: one empty list)", merge_sorted_lists([[]]), [])
check("4 (out of order fronts)", merge_sorted_lists([[1], [0]]), [0, 1])
check("5 (single list)", merge_sorted_lists([[1, 2, 3]]), [1, 2, 3])
