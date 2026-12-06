"""
Largest Island — Level 2

Given a grid of 0s (water) and 1s (land), return the size (number of cells) of the
largest island. An island is a maximal group of 1s connected up, down, left, or
right. If there is no land at all, return 0.

Same outer scan as counting islands, but instead of counting components, have each
flood fill RETURN its size (1 for the current cell plus the sizes of its recursive
calls) and keep the maximum over all islands.

Examples:
  largest_island([[1,0,1],
                  [1,0,0],
                  [1,1,0]]) → 4    (the left-side island has 4 cells)
  largest_island([[0,0],[0,0]]) → 0
  largest_island([[1,1],[0,1]]) → 3

Constraints:
  - 1 <= rows, cols <= 50
  - each cell is 0 or 1
  - use a size-returning flood fill + an outer scan
"""


def largest_island(grid: list[list[int]]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (biggest is 4)", largest_island([[1, 0, 1], [1, 0, 0], [1, 1, 0]]), 4)
check("2 (no land)", largest_island([[0, 0], [0, 0]]), 0)
check("3 (L-shape of 3)", largest_island([[1, 1], [0, 1]]), 3)
