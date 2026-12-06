"""
Combinations — Level 2

Given a list of distinct items and an integer k, return every combination of
exactly k items. A combination is a selection where ORDER DOES NOT MATTER, so
[1, 2] and [2, 1] count as the same combination and should appear only once.

Return the combinations as a list of lists, in the natural start-index order:
always pick items left-to-right, advancing the start position so no item is
reused and no group is produced in two orders. With items [1,2,3,4] and k=2 this
gives [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]].

Edge cases: k == 0 yields one empty combination [[]]; if k is larger than the
number of items, there are no combinations ([]).

Examples:
  combinations([1, 2, 3, 4], 2) → [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
  combinations([1, 2, 3], 0)    → [[]]
  combinations([1, 2, 3], 3)    → [[1, 2, 3]]
  combinations([1, 2], 3)       → []

Constraints:
  - 0 <= k, 0 <= len(items) <= 10, items are distinct
  - use recursive backtracking with a `start` index
"""


def combinations(items: list, k: int) -> list[list]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (choose 2 of 4)", combinations([1, 2, 3, 4], 2),
      [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]])
check("2 (edge: k=0)", combinations([1, 2, 3], 0), [[]])
check("3 (k == n)", combinations([1, 2, 3], 3), [[1, 2, 3]])
check("4 (edge: k > n)", combinations([1, 2], 3), [])
