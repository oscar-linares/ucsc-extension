"""
Snow Boots — Level 5  (USACO Silver caliber)

Farmer John must cross a walkway of N tiles numbered 0..N-1. Tile t has snow of
depth `tiles[t]` (tile 0, the start, always has depth 0). He owns B pairs of
boots, given in order; boot b is a pair (depth_tolerance, max_step): he may only
STAND on a tile whose snow depth is <= depth_tolerance, and from a tile he may
STEP FORWARD up to `max_step` tiles at once.

Rules of the crossing:
  - He starts on tile 0 wearing boot 0.
  - Wearing boot b on a reachable tile t (with tiles[t] <= tolerance), he can:
      1) step forward to any tile in t+1 .. t+max_step whose depth <= tolerance;
      2) switch to a LATER boot nb (nb > b) WITHOUT moving, allowed only if that
         boot can stand on the current tile (boots[nb][0] >= tiles[t]).
  - Boots can only be switched forward (0, 1, 2, ...), never back.

Return the SMALLEST boot index b such that tile N-1 is reachable while wearing
boot b. If the last tile is never reachable with any boot, return -1.

Use a 2-D STATE table dp[b][t] = "reachable on tile t wearing boot b?" From each
True cell, fan out along BOTH axes: forward on tiles (move 1) and up to later
boots at the same tile (move 2). Fill with b as the outer loop, t as the inner.

Examples:
  min_boot_index([0, 2, 5, 1, 3, 0], [(1, 1), (3, 2), (5, 3)]) → 1
  min_boot_index([0, 0, 0, 0], [(0, 3), (5, 1)])               → 0
  min_boot_index([0, 9, 0], [(0, 1), (3, 1), (9, 2)])          → 2
  min_boot_index([0, 9, 0], [(0, 1), (3, 1)])                  → -1

Constraints:
  - 1 <= N <= 250, 1 <= B <= 250
  - tiles[0] == 0; depths and tolerances are >= 0; max_step >= 1
  - O(B * N * (B + N)) time is fine at these sizes
"""


def min_boot_index(tiles: list[int], boots: list[tuple[int, int]]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", min_boot_index([0, 2, 5, 1, 3, 0], [(1, 1), (3, 2), (5, 3)]), 1)
check("2 (first boot suffices)", min_boot_index([0, 0, 0, 0], [(0, 3), (5, 1)]), 0)
check("3 (must reach boot 2)", min_boot_index([0, 9, 0], [(0, 1), (3, 1), (9, 2)]), 2)
check("4 (impossible)", min_boot_index([0, 9, 0], [(0, 1), (3, 1)]), -1)
