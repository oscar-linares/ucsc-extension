"""
Climbing Stairs — Level 1

You are climbing a staircase with `n` steps. Each move you take either 1 step or
2 steps. Return the number of DISTINCT ways to reach the top (step n).
Define n = 0 as 1 way (you are already there).

To reach step i, your last move came from step i-1 or step i-2, so
    ways(i) = ways(i-1) + ways(i-2)
with base cases ways(0) = ways(1) = 1. Fill a table bottom-up.

Examples:
  climbing_stairs(2)  → 2     # (1,1) or (2)
  climbing_stairs(3)  → 3     # (1,1,1),(1,2),(2,1)
  climbing_stairs(4)  → 5
  climbing_stairs(0)  → 1

Constraints:
  - 0 <= n <= 10_000
  - O(n) time
"""


def climbing_stairs(n: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (edge: zero steps)", climbing_stairs(0), 1)
check("2 (edge: one step)", climbing_stairs(1), 1)
check("3", climbing_stairs(2), 2)
check("4", climbing_stairs(3), 3)
check("5", climbing_stairs(4), 5)
check("6", climbing_stairs(10), 89)
