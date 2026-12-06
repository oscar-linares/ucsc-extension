"""
0-1 Knapsack — Level 4

You are given `weights` and `values` (same length, item i has weights[i] and
values[i]) and a bag `capacity`. Each item may be taken AT MOST ONCE. Return the
maximum total value whose total weight does not exceed `capacity`.

Use the 1-D knapsack table: dp[w] = best value achievable with capacity w. For
each item, sweep w from `capacity` down to the item's weight (RIGHT TO LEFT) so
the value dp[w - wt] you read still reflects earlier items only — otherwise you
would take the same item twice.

    dp[w] = max(dp[w], dp[w - wt] + val)

Examples:
  knapsack([2, 3, 4, 5], [3, 4, 5, 6], 10) → 13    # items of weight 2,3,5
  knapsack([2, 3, 4, 5], [3, 4, 5, 6], 5)  → 7     # weight 2 + weight 3
  knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7)  → 9     # weight 3 + weight 4
  knapsack([2, 3, 4, 5], [3, 4, 5, 6], 0)  → 0

Constraints:
  - 1 <= len(weights) == len(values) <= 1000
  - 0 <= capacity <= 10_000, weights[i] >= 1, values[i] >= 0
  - O(len(items) * capacity) time
"""


def knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", knapsack([2, 3, 4, 5], [3, 4, 5, 6], 10), 13)
check("2 (tight capacity)", knapsack([2, 3, 4, 5], [3, 4, 5, 6], 5), 7)
check("3", knapsack([1, 3, 4, 5], [1, 4, 5, 7], 7), 9)
check("4 (edge: zero capacity)", knapsack([2, 3, 4, 5], [3, 4, 5, 6], 0), 0)
check("5 (edge: item too heavy)", knapsack([10], [100], 5), 0)
