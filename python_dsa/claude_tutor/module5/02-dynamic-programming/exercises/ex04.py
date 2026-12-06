"""
Subset Sum — Level 3

Given a list of non-negative integers `nums` and an integer `target`, return True
if SOME subset of `nums` sums to exactly `target`, else False. The empty subset
sums to 0. A negative target is never reachable.

This is boolean 0-1 knapsack: dp[s] = "is sum s reachable using the items seen so
far?" Start with dp[0] = True, then for each number sweep the sums from HIGH to
LOW so that each number is used at most once (left-to-right would let you reuse
the same number).

Examples:
  subset_sum([3, 34, 4, 12, 5, 2], 9)  → True    # 4 + 5
  subset_sum([3, 34, 4, 12, 5, 2], 30) → False
  subset_sum([1, 2, 3], 0)             → True     # empty subset
  subset_sum([2, 4, 6], 5)             → False

Constraints:
  - 0 <= len(nums) <= 2000, 0 <= nums[i], 0 <= target <= 100_000
  - O(len(nums) * target) time
"""


def subset_sum(nums: list[int], target: int) -> bool:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", subset_sum([3, 34, 4, 12, 5, 2], 9), True)
check("2 (unreachable)", subset_sum([3, 34, 4, 12, 5, 2], 30), False)
check("3 (edge: target 0)", subset_sum([1, 2, 3], 0), True)
check("4 (edge: empty list, target 0)", subset_sum([], 0), True)
check("5 (edge: empty list, target 5)", subset_sum([], 5), False)
check("6 (parity blocks it)", subset_sum([2, 4, 6], 5), False)
check("7", subset_sum([2, 4, 6], 6), True)
