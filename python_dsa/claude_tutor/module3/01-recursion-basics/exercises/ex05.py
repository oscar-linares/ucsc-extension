"""
Climbing Stairs — Level 3

You are climbing a staircase of n steps. Each move you take either 1 step or 2
steps. Return how many DISTINCT ordered ways you can climb to the top.

This is your first tree recursion: from the bottom, your first move is either a
1-step (leaving n-1 to climb) or a 2-step (leaving n-2). Those two groups of
ways never overlap, so the total is the SUM of the two recursive results.

Base cases: n == 0 is one complete way (you have arrived); n < 0 means you
overshot, which is not a valid way, so it contributes 0.

Examples:
  count_stairs(0) → 1
  count_stairs(1) → 1
  count_stairs(2) → 2    (1+1, or 2)
  count_stairs(3) → 3    (1+1+1, 1+2, 2+1)
  count_stairs(4) → 5
  count_stairs(5) → 8

Constraints:
  - 0 <= n <= 30
  - use tree recursion (two recursive calls, summed)
  - the answer follows the Fibonacci pattern
"""


def count_stairs(n: int) -> int:
    # your solution here
    if n == 0:
        return 1
    elif n < 0:
        return 0
    else:
        return count_stairs(n-1) + count_stairs(n-2)


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (base: n=0)", count_stairs(0), 1)
check("2 (n=1)", count_stairs(1), 1)
check("3 (n=2)", count_stairs(2), 2)
check("4 (n=3)", count_stairs(3), 3)
check("5 (n=4)", count_stairs(4), 5)
check("6 (n=5)", count_stairs(5), 8)
check("7 (n=10)", count_stairs(10), 89)
