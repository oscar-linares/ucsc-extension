"""
Count Grid Paths with Obstacles — Level 4

You are given a grid of 0s and 1s. A 0 is an open cell; a 1 is a blocked cell.
Count the distinct paths from the top-left cell (0, 0) to the bottom-right cell
moving only DOWN or RIGHT, never stepping on a blocked cell. Return an int.

This adds one wrinkle to plain grid path counting: instead of shrinking row/col
counts, recurse on explicit (row, col) coordinates so you can inspect each cell.
A branch that goes off the grid OR lands on a blocked cell is a dead end and
contributes 0 to the sum. Reaching the bottom-right cell is one path. If the
start or the goal cell is itself blocked, the answer is 0.

Examples:
  count_paths([[0,0,0],[0,1,0],[0,0,0]]) → 2    (center blocked)
  count_paths([[0,0],[0,0]])             → 2
  count_paths([[0,1],[0,0]])             → 1
  count_paths([[0]])                     → 1
  count_paths([[0,1],[1,0]])             → 0    (no way through)

Constraints:
  - 1 <= number of rows, cols <= 12
  - grid[r][c] is 0 (open) or 1 (blocked)
  - use recursion; a blocked or off-grid branch returns 0
"""


def count_paths(grid: list[list[int]]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (center blocked)", count_paths([[0, 0, 0], [0, 1, 0], [0, 0, 0]]), 2)
check("2 (clear 2x2)", count_paths([[0, 0], [0, 0]]), 2)
check("3 (one blocked)", count_paths([[0, 1], [0, 0]]), 1)
check("4 (edge: 1x1)", count_paths([[0]]), 1)
check("5 (no path)", count_paths([[0, 1], [1, 0]]), 0)
check("6 (row blocked but for a gap)", count_paths([[0, 0, 0], [1, 1, 0], [0, 0, 0]]), 1)
