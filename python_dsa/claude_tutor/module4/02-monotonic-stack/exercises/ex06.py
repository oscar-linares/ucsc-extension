"""
Total Reach Distance — Level 5

Given a list of heights, compute for EVERY element the distance to its nearest
strictly-greater element on the RIGHT plus the distance to its nearest
strictly-greater element on the LEFT, and return the grand total over all
elements. An element with no greater neighbor on a given side contributes 0 for
that side. "Distance" is the difference of indices (always positive).

This is the USACO-Silver "Frisbee" shape: you cannot get both sides in one scan,
so run the monotonic-stack scan TWICE — once left-to-right accumulating right-side
gaps (i - j on each pop), once right-to-left accumulating left-side gaps (j - i on
each pop) — into one running total.

Examples:
  total_reach_distance([2, 1, 3])       → 4
      # right: 2->idx2(2), 1->idx2(1), 3->0  = 3
      # left:  2->0, 1->idx0(1), 3->0        = 1
  total_reach_distance([3, 1, 2])       → 4
  total_reach_distance([1, 2, 3])       → 2
  total_reach_distance([5, 4, 3, 2, 1]) → 4

Constraints:
  - len(heights) <= 100_000
  - strictly greater; nearest neighbor on each side
  - O(n) time (two linear passes)
"""


def total_reach_distance(heights: list[int]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", total_reach_distance([2, 1, 3]), 4)
check("2", total_reach_distance([3, 1, 2]), 4)
check("3 (increasing)", total_reach_distance([1, 2, 3]), 2)
check("4 (decreasing)", total_reach_distance([5, 4, 3, 2, 1]), 4)
check("5 (edge: empty)", total_reach_distance([]), 0)
check("6 (edge: single)", total_reach_distance([7]), 0)
