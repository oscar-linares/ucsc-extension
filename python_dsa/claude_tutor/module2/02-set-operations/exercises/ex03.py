"""
Common Elements — Level 3

Given two lists, return the SET of elements that appear in BOTH lists. Duplicates
within either list are irrelevant — the result is a set of distinct values. If
the lists share nothing, return an empty set.

This is the set intersection operation (&). Convert each list to a set, then
intersect. The result is a set, not a list, so order does not matter.

Examples:
  common_elements([1, 2, 3], [2, 3, 4]) → {2, 3}
  common_elements([1, 2], [3, 4])       → set()
  common_elements([1, 1, 2], [2, 2, 1]) → {1, 2}
  common_elements([], [1])              → set()

Constraints:
  - len(a), len(b) <= 10_000
  - all elements are hashable
  - O(len(a) + len(b)) time
"""


def common_elements(a: list, b: list) -> set:
    # your solution here
    return set(a) & set(b)


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", common_elements([1, 2, 3], [2, 3, 4]), {2, 3})
check("2 (disjoint)", common_elements([1, 2], [3, 4]), set())
check("3 (dups in input)", common_elements([1, 1, 2], [2, 2, 1]), {1, 2})
check("4 (edge: empty)", common_elements([], [1]), set())
