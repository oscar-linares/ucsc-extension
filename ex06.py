"""
Maximum Shared — Level 5

You are given a list of groups, where each group is a list of items. Consider
every PAIR of distinct groups and count how many items they have in common.
Return the largest such count over all pairs. If there are fewer than two
groups, no pair exists, so return 0.

This is the USACO "Guess the Animal" pattern: turn each group into a set, then
for every pair (i, j) measure len(set_i & set_j) and keep the maximum. With G
groups this is O(G^2) pairs, each intersection costing the size of the smaller
set — fine for the constraints below.

Examples:
  max_shared([[1, 2, 3], [2, 3, 4], [3, 4, 5]]) → 2   # {2,3} and {3,4} each size 2
  max_shared([[1, 2], [3, 4]])                  → 0   # disjoint
  max_shared([[1, 2, 3]])                       → 0   # only one group, no pair
  max_shared([[1, 1, 2], [2, 2, 1], [5]])       → 2   # {1,2} & {1,2} = {1,2}

Constraints:
  - 0 <= number of groups <= 500
  - each group has <= 1000 items, all hashable
  - O(G^2 * average_group_size) time is acceptable
"""


def max_shared(groups: list[list]) -> int:
    # your solution here
    max_count = 0

    for i in range(len(groups)-1):
        for j in range(i + 1, len(groups)):
            overlap_set = set(groups[i]) & set(groups[j])
            curr_count = len(overlap_set)
            if curr_count > max_count:
                max_count = curr_count
    
    return max_count


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", max_shared([[1, 2, 3], [2, 3, 4], [3, 4, 5]]), 2)
check("2 (disjoint)", max_shared([[1, 2], [3, 4]]), 0)
check("3 (single group)", max_shared([[1, 2, 3]]), 0)
check("4 (dups in input)", max_shared([[1, 1, 2], [2, 2, 1], [5]]), 2)
