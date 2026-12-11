"""
Hopscotch Jumps — Level 5

You are given a grid of values (ints or single characters). A frog starts on the
top-left cell (0, 0) and wants to reach the bottom-right cell (R-1, C-1). From a
cell at (r, c) the frog may jump to ANY cell (nr, nc) that is strictly farther
down AND strictly farther right (nr > r and nc > c), but ONLY if that landing
cell holds a DIFFERENT value than the cell it jumps from. Count the number of
distinct jump sequences that reach the bottom-right cell. Return an int.

This is the USACO "Hopscotch" shape scaled down. From each cell, sum the paths
reachable from every legal landing cell (a double loop over strictly-greater
rows and columns), keeping only landings whose value differs. The base case is
arriving at the bottom-right cell, which counts as one completed path. A cell
from which no legal jump can eventually reach the goal contributes 0.

Examples:
  count_hop_paths([[1]])                          → 1   (start is already the goal)
  count_hop_paths([[1, 2], [3, 1]])               → 0   (goal has the start's value)
  count_hop_paths([[1, 2], [2, 3]])               → 1   (1 -> 3 directly)
  count_hop_paths([[1,2,3],[4,5,6],[7,8,1]])      → 1
  count_hop_paths([["A","B","B"],
                   ["B","A","B"],
                   ["B","B","A"]])                → 0

Constraints:
  - 1 <= R, C <= 8
  - values compare with ==
  - use tree recursion; sum over all legal landing cells
"""


def count_hop_paths(grid: list[list]) -> int:
    # your solution here
    R, C  = len(grid), len(grid[0])

    
    def jump(r, c):
        total = 0
        
        # base case: last bottom-right cell
        if r == R - 1 and c == C - 1:
            return 1
        # contraints
        elif (r >= R) or (c >= C):
            return 0
        # recursive loop
        else:
        # jump has to be strictly further down or right, hence why the loop starts at r+1 and c+1
            for nr in range(r+1, R):
                for nc in range(c+1, C):
                    if grid[nr][nc] != grid[r][c]:
                        total += jump(nr, nc)
            
            return total
                
    # start from the top right
    return jump(0, 0)

# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (edge: 1x1)", count_hop_paths([[1]]), 1)
check("2 (goal same value as start)", count_hop_paths([[1, 2], [3, 1]]), 0)
check("3 (one direct jump)", count_hop_paths([[1, 2], [2, 3]]), 1)
check("4 (3x3 ints)", count_hop_paths([[1, 2, 3], [4, 5, 6], [7, 8, 1]]), 1)
check("5 (diagonal same, blocked)", count_hop_paths([["A", "B", "B"], ["B", "A", "B"], ["B", "B", "A"]]), 0)
