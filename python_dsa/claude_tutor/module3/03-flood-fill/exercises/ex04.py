"""
Count Regions of Any Color — Level 3

Given a grid of arbitrary values (ints or characters), return how many maximal
regions it contains. A region is a group of cells that all hold the SAME value and
are connected up, down, left, or right. Unlike counting islands, every value
counts — the whole grid is partitioned into regions.

The wrinkle over island counting: a region is defined by "equal to my neighbor",
not "equal to 1". Start a new region at every unvisited cell (whatever its value),
and when you flood, recurse only into neighbors that share THIS region's value
(grid[nr][nc] == grid[r][c]).

Examples:
  count_regions([[1,1,2],
                 [1,2,2],
                 [3,3,2]]) → 3    (the 1s, the 2s, the 3s)
  count_regions([[5]]) → 1
  count_regions([["A","B"],
                 ["B","A"]]) → 4  (four singletons; equal values touch only diagonally)
  count_regions([[1,1],[1,1]]) → 1

Constraints:
  - 1 <= rows, cols <= 50
  - values compare with ==
  - use flood fill (same-value neighbors) + an outer scan over every cell
"""


def count_regions(grid: list[list]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (three values)", count_regions([[1, 1, 2], [1, 2, 2], [3, 3, 2]]), 3)
check("2 (edge: 1x1)", count_regions([[5]]), 1)
check("3 (checkerboard)", count_regions([["A", "B"], ["B", "A"]]), 4)
check("4 (single region)", count_regions([[1, 1], [1, 1]]), 1)
