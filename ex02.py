"""
Count Islands — Level 2

Given a grid of 0s (water) and 1s (land), return how many islands it contains. An
island is a maximal group of 1s connected up, down, left, or right (not
diagonally).

This is the outer-scan pattern: walk every cell; each time you meet a land cell
that has not been visited, that is a new island — count it, then flood-fill from
it to mark all of its land so you never count the same island twice.

Examples:
  count_islands([[1,0,1],
                 [0,0,0],
                 [1,1,0]]) → 3
  count_islands([[0,0],[0,0]]) → 0
  count_islands([[1,1],[1,1]]) → 1
  count_islands([[1,0,1,0,1]]) → 3

Constraints:
  - 1 <= rows, cols <= 50
  - each cell is 0 or 1
  - use flood fill + an outer scan over all cells
"""


def count_islands(grid: list[list[int]]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (three islands)", count_islands([[1, 0, 1], [0, 0, 0], [1, 1, 0]]), 3)
check("2 (all water)", count_islands([[0, 0], [0, 0]]), 0)
check("3 (all one island)", count_islands([[1, 1], [1, 1]]), 1)
check("4 (single row)", count_islands([[1, 0, 1, 0, 1]]), 3)
