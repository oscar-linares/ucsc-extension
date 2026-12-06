"""
Unique Grid Paths — Level 2

A robot starts at the top-left corner of a grid with `m` rows and `n` columns and
wants to reach the bottom-right corner. It may only move RIGHT or DOWN one cell at
a time. Return the number of distinct paths.

A cell is entered from the cell above or the cell to its left, so
    dp[i][j] = dp[i-1][j] + dp[i][j-1]
The entire top row and left column have exactly 1 path (a straight line). Fill a
2-D table row by row.

Examples:
  unique_paths(3, 3) → 6
  unique_paths(2, 3) → 3
  unique_paths(1, 1) → 1
  unique_paths(3, 7) → 28

Constraints:
  - 1 <= m, n <= 100
  - O(m * n) time
"""


def unique_paths(m: int, n: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", unique_paths(3, 3), 6)
check("2", unique_paths(2, 3), 3)
check("3 (edge: 1x1)", unique_paths(1, 1), 1)
check("4", unique_paths(3, 7), 28)
check("5 (edge: single row)", unique_paths(1, 10), 1)
check("6", unique_paths(3, 2), 3)
