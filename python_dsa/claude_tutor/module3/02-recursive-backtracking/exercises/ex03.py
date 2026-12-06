"""
Count Subsets With a Given Sum — Level 2

Given a list of non-negative integers and a target, count how many subsets of the
list have elements summing to exactly `target`. The empty subset has sum 0.
Elements at different positions are distinct choices even if their values are
equal (so [1, 1] has two different single-element subsets, both with sum 1).
Return an int (the count), not the subsets themselves.

The pattern: walk the items with an include/exclude decision at each index
(recurse skipping items[i], then recurse taking it), and increment a counter each
time a complete choice reaches the target. Use `nonlocal` to update the counter.

Examples:
  count_subsets_with_sum([2, 3, 5, 7], 10) → 2    ({3,7} and {2,3,5})
  count_subsets_with_sum([1, 1, 1], 2)     → 3    (any two of the three 1s)
  count_subsets_with_sum([], 0)            → 1    (the empty subset)
  count_subsets_with_sum([5], 5)           → 1
  count_subsets_with_sum([1, 2, 3], 7)     → 0    (max possible sum is 6)

Constraints:
  - 0 <= len(items) <= 20, values are non-negative ints
  - use recursive backtracking (include/exclude) with a nonlocal counter
"""


def count_subsets_with_sum(items: list[int], target: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (two subsets)", count_subsets_with_sum([2, 3, 5, 7], 10), 2)
check("2 (equal values distinct)", count_subsets_with_sum([1, 1, 1], 2), 3)
check("3 (edge: empty list, target 0)", count_subsets_with_sum([], 0), 1)
check("4 (single element hit)", count_subsets_with_sum([5], 5), 1)
check("5 (unreachable target)", count_subsets_with_sum([1, 2, 3], 7), 0)
check("6 (zeros are optional)", count_subsets_with_sum([0, 0, 3], 3), 4)
