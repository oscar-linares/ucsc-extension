"""
Count Grid Paths — Level 3

Given a grid with `rows` rows and `cols` columns, count how many distinct paths
go from the top-left cell to the bottom-right cell if you may only move DOWN or
RIGHT one cell at a time. Return an int.

This is stair-climbing in two dimensions: from any cell every path either steps
down or steps right, so the paths through a cell are (paths from the cell below)
+ (paths from the cell to the right). When only one row OR one column remains,
there is exactly one straight path left — that is the base case.

Examples:
  count_grid_paths(1, 1) → 1    (already at the goal)
  count_grid_paths(2, 2) → 2    (down-right or right-down)
  count_grid_paths(3, 3) → 6
  count_grid_paths(3, 7) → 28
  count_grid_paths(1, 5) → 1    (single row: one straight path)

Constraints:
  - 1 <= rows, cols <= 12
  - use tree recursion (sum the down branch and the right branch)
"""


def count_grid_paths(rows: int, cols: int) -> int:
    # your solution here 
    # rows and cols represent the reminder rows or columns, once there is only one remaining row or col
    # the only option is to move across the corresponding col or row
    if rows == 1 or cols == 1:
      return 1
    elif rows < 1 or cols > 12:
      return 0
    else:
      return count_grid_paths(rows-1, cols) + count_grid_paths(rows, cols-1)


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (base: 1x1)", count_grid_paths(1, 1), 1)
check("2 (2x2)", count_grid_paths(2, 2), 2)
check("3 (3x3)", count_grid_paths(3, 3), 6)
check("4 (3x7)", count_grid_paths(3, 7), 28)
check("5 (edge: single row)", count_grid_paths(1, 5), 1)
check("6 (4x4)", count_grid_paths(4, 4), 20)
