"""
Range Count Queries — Level 2

You are given an unsorted list of integers `nums` and a list of `queries`,
where each query is a tuple (a, b) asking: how many elements of `nums` lie in
the closed interval [a, b]? Return a list of answers, one per query, in order.

The point: sort `nums` exactly ONCE up front, then answer each query in
O(log n) with two binary searches — never re-sort or re-scan per query.

Examples:
  range_count_queries([3, 1, 4, 1, 5, 9], [(1, 5), (4, 4), (10, 20)]) → [5, 1, 0]
  range_count_queries([2, 2, 2], [(2, 2), (0, 1)])                    → [3, 0]
  range_count_queries([1, 2, 3], [])                                  → []

Constraints:
  - len(nums) <= 100_000, len(queries) <= 100_000
  - O(n log n) to sort once, then O(log n) per query
"""

import bisect


def range_count_queries(nums: list[int], queries: list[tuple[int, int]]) -> list[int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", range_count_queries([3, 1, 4, 1, 5, 9], [(1, 5), (4, 4), (10, 20)]), [5, 1, 0])
check("2 (duplicates)", range_count_queries([2, 2, 2], [(2, 2), (0, 1)]), [3, 0])
check("3 (edge: no queries)", range_count_queries([1, 2, 3], []), [])
check("4", range_count_queries([10, 20, 30, 40], [(15, 35), (0, 100), (41, 50)]), [2, 4, 0])
