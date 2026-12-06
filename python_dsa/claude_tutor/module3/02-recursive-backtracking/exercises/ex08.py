"""
Wormhole Pairings — Level 5

There are n wormholes on a plane (n even), each at an integer coordinate
(x, y), given as a list `holes`. You pair the wormholes into n/2 unordered pairs;
stepping into one wormhole instantly teleports you to its partner. A cow placed at
a wormhole is teleported to its partner, then WALKS RIGHT along the same row (same
y) until she reaches the next wormhole to her right, where she is teleported
again, and so on. She is "trapped" if this process never ends (she cycles
forever). Count how many pairings cause the cow to be trapped starting from AT
LEAST ONE wormhole. Return an int. (This is USACO "Wormhole".)

Suggested decomposition:
  1. Precompute `right[i]` = the index of the nearest wormhole strictly to the
     right of hole i on the same row (same y, larger x, smallest gap), or -1 if
     none exists.
  2. Enumerate every perfect matching of the n holes (the pairing template from
     ex06), storing each as a `partner` array.
  3. For a given pairing, test "is some start trapped?" by simulating from each
     start: repeatedly teleport (go to partner[current]) then walk right (go to
     right[that]); keep a set of the (current, partner) teleports you make — if
     one repeats you are trapped; if you ever reach a hole with no wormhole to its
     right, that start escapes. Count the pairing if any start is trapped.

Examples:
  count_trapping_pairings([(0,0),(0,1),(1,0),(1,1)]) → 2
  count_trapping_pairings([(0,0),(2,0)])             → 1
  count_trapping_pairings([(0,0),(0,5)])             → 0   (different rows)
  count_trapping_pairings([(0,0),(1,0),(2,0),(3,0)]) → 2

Constraints:
  - n = len(holes) is even, 2 <= n <= 12
  - coordinates are integers; no two holes share a coordinate
  - combine the matching backtracking (ex06) with the cycle walk (ex07)
"""


def count_trapping_pairings(holes: list[tuple[int, int]]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (unit square)", count_trapping_pairings([(0, 0), (0, 1), (1, 0), (1, 1)]), 2)
check("2 (two on a row trap)", count_trapping_pairings([(0, 0), (2, 0)]), 1)
check("3 (different rows, no trap)", count_trapping_pairings([(0, 0), (0, 5)]), 0)
check("4 (four on one row)",
      count_trapping_pairings([(0, 0), (1, 0), (2, 0), (3, 0)]), 2)
