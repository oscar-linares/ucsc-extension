"""
Minimum Partition Difference — Level 4

Given a list of non-negative integers `nums`, split ALL of them into two groups so
the absolute difference between the two group sums is as small as possible. Return
that minimum difference.

Insight: if `total = sum(nums)`, one group has some sum `s` and the other has
`total - s`, so the difference is `|total - 2s|`. That shrinks as `s` approaches
`total // 2`. So find the LARGEST subset sum `s <= total // 2` that is actually
achievable — a boolean 0-1 knapsack over sums up to total // 2 — and return
`total - 2 * s`.

Examples:
  min_partition_diff([1, 2, 3, 9])          → 3    # {1,2,3} vs {9}: |6-9|
  min_partition_diff([1, 6, 11, 5])         → 1    # {11} vs {1,6,5}: |11-12|
  min_partition_diff([1, 2, 3, 4, 5, 6, 7]) → 0    # perfectly balanced
  min_partition_diff([8, 1])                → 7

Constraints:
  - 1 <= len(nums) <= 200, 0 <= nums[i] <= 1000
  - O(len(nums) * sum(nums)) time
"""


def min_partition_diff(nums: list[int]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", min_partition_diff([1, 2, 3, 9]), 3)
check("2", min_partition_diff([1, 6, 11, 5]), 1)
check("3 (perfect split)", min_partition_diff([1, 2, 3, 4, 5, 6, 7]), 0)
check("4 (equal pair)", min_partition_diff([2, 2]), 0)
check("5 (edge: single element)", min_partition_diff([1]), 1)
check("6", min_partition_diff([8, 1]), 7)
