"""
Present In All — Level 4

You are given a list of groups, where each group is a list of items. Return the
SET of items that appear in EVERY group (the intersection across all of them).
If no item is common to all groups, return an empty set. There is always at
least one group.

This extends two-set intersection to many sets. Start from the first group's set,
then intersect it with each remaining group in turn (`result &= set(g)`). Each
intersection can only shrink the result, so as soon as it empties you could stop.

Examples:
  present_in_all([[1, 2, 3], [2, 3, 4], [3, 2, 9]]) → {2, 3}
  present_in_all([[1, 2], [3, 4]])                  → set()
  present_in_all([[5, 6, 7]])                       → {5, 6, 7}
  present_in_all([[1, 2], [2, 2], [2, 3, 2]])       → {2}

Constraints:
  - 1 <= number of groups <= 1000
  - total items across all groups <= 100_000
  - all elements are hashable
"""


def present_in_all(groups: list[list]) -> set:
    # your solution here
    overlap_set = set(groups[0])

    for group in groups[1:]:
        group_set = set(group)
        overlap_set &= group_set

    return overlap_set



# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", present_in_all([[1, 2, 3], [2, 3, 4], [3, 2, 9]]), {2, 3})
check("2 (none shared)", present_in_all([[1, 2], [3, 4]]), set())
check("3 (single group)", present_in_all([[5, 6, 7]]), {5, 6, 7})
check("4 (dups)", present_in_all([[1, 2], [2, 2], [2, 3, 2]]), {2})
