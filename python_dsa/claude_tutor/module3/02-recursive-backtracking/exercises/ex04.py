"""
Permutations — Level 3

Given a list of distinct items, return every permutation (every ordering that uses
all the items exactly once), as a list of lists.

Order MATTERS here, so [1,2,3] and [1,3,2] are different answers. Use the
used-tracking template: a parallel `taken` list of booleans marks which items are
already in the current arrangement; loop over all indices from 0 and skip taken
ones. Return the permutations in the order this template produces them (iterating
indices 0..n-1 at each level), so permutations([1,2,3]) begins with [1,2,3],
[1,3,2], [2,1,3], ...

Remember to record a COPY of the current arrangement (current[:]) at the base
case, and to undo BOTH the append and the taken flag when you unchoose.

Examples:
  permutations([1, 2, 3]) → [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
  permutations([])        → [[]]
  permutations([1])       → [[1]]

Constraints:
  - 0 <= len(items) <= 7, items are distinct
  - use recursive backtracking with a `taken` list
"""


def permutations(items: list) -> list[list]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (three items)", permutations([1, 2, 3]),
      [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])
check("2 (edge: empty)", permutations([]), [[]])
check("3 (edge: single)", permutations([1]), [[1]])
