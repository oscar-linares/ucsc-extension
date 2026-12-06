"""
Region Size — Level 1

Given a grid (a list of lists of values) and a starting cell (r, c), return the
number of cells in the connected region that contains (r, c). Two cells belong to
the same region if they hold the SAME value and are adjacent up, down, left, or
right (not diagonally).

This is your first flood fill: mark the start visited, then recurse into each of
the four neighbors that is in bounds, holds the same value as the start, and has
not been visited. Return 1 (for the current cell) plus the sizes returned by the
recursive calls.

Examples:
  grid = [[1, 1, 0],
          [1, 0, 0],
          [0, 0, 1]]
  region_size(grid, 0, 0) → 3    (the three connected 1s in the top-left)
  region_size(grid, 2, 2) → 1    (the lone 1 in the bottom-right)
  region_size([[5]], 0, 0)       → 1
  region_size([[7, 7], [7, 7]], 0, 0) → 4

Constraints:
  - 1 <= rows, cols <= 50
  - (r, c) is always a valid cell
  - use recursive flood fill with a visited set or matrix
"""


def region_size(grid: list[list], r: int, c: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


g = [[1, 1, 0], [1, 0, 0], [0, 0, 1]]
check("1 (top-left blob)", region_size(g, 0, 0), 3)
check("2 (lone cell)", region_size(g, 2, 2), 1)
check("3 (edge: 1x1)", region_size([[5]], 0, 0), 1)
check("4 (whole grid one region)", region_size([[7, 7], [7, 7]], 0, 0), 4)
