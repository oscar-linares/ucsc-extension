"""
Split Array — Smallest Largest Sum — Level 4

Given a list of non-negative integers `nums` and an integer `k`, split `nums`
into exactly `k` NON-EMPTY, CONTIGUOUS subarrays. Among all such splits, minimize
the largest subarray sum. Return that minimized largest sum.

Binary search on the answer, where the answer is a candidate "cap" on any
subarray's sum. The predicate is a GREEDY grouping scan: walk left to right,
keep adding to the current group until it would exceed `cap`, then start a new
group; feasible if you use <= k groups. A larger cap needs fewer groups, so the
predicate is monotone. Bound the search with cap in [max(nums), sum(nums)].

Examples:
  split_array_min_largest([7, 2, 5, 10, 8], 2) → 18   # [7,2,5] | [10,8]
  split_array_min_largest([1, 2, 3, 4, 5], 2)  → 9    # [1,2,3] | [4,5]
  split_array_min_largest([1, 4, 4], 3)        → 4    # each element alone
  split_array_min_largest([1, 2, 3, 4, 5], 1)  → 15   # one group = whole sum

Constraints:
  - 1 <= k <= len(nums) <= 1000, 0 <= nums[i] <= 10**6
  - O(n log(sum)) time
"""


def split_array_min_largest(nums: list[int], k: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", split_array_min_largest([7, 2, 5, 10, 8], 2), 18)
check("2", split_array_min_largest([1, 2, 3, 4, 5], 2), 9)
check("3 (each alone)", split_array_min_largest([1, 4, 4], 3), 4)
check("4 (edge: k=1 whole sum)", split_array_min_largest([1, 2, 3, 4, 5], 1), 15)
check("5 (edge: single element)", split_array_min_largest([10], 1), 10)
