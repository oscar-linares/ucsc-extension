"""
House Robber — Level 2

A row of houses holds `nums[i]` dollars in house i. You cannot rob two ADJACENT
houses (an alarm links neighbors). Return the maximum total you can rob.
An empty list returns 0.

At each house you either SKIP it (keep the best from houses before it) or TAKE it
(its money plus the best from two houses back). Let dp[i] = best from houses
0..i; then dp[i] = max(dp[i-1], nums[i] + dp[i-2]). You can carry just the last
two values instead of a full table.

Examples:
  house_robber([2, 7, 9, 3, 1]) → 12    # 2 + 9 + 1
  house_robber([1, 2, 3, 1])    → 4     # 1 + 3
  house_robber([5])             → 5
  house_robber([])              → 0

Constraints:
  - 0 <= len(nums) <= 100_000, nums[i] >= 0
  - O(n) time
"""


def house_robber(nums: list[int]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", house_robber([2, 7, 9, 3, 1]), 12)
check("2", house_robber([1, 2, 3, 1]), 4)
check("3 (edge: single house)", house_robber([5]), 5)
check("4 (edge: empty)", house_robber([]), 0)
check("5 (take the ends)", house_robber([2, 1, 1, 2]), 4)
