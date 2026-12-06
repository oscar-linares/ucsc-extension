"""
Hub Station — Level 5

A factory has n stations numbered 1..n connected by directed conveyor belts. Each
belt is a pair (a, b) meaning boxes can move directly from station a to station b.
A station s is a "hub" if every station in the factory (including s) is reachable
from s by following belts. Return the smallest-numbered hub, or -1 if none exists.

This is the USACO "Factory" pattern (Bronze): run a BFS from each station and check
whether it reaches all n stations. Build the adjacency dict once, then reuse the
BFS-with-visited template from the previous exercise for each candidate start.
With n small, "BFS from every node" is fast enough.

Examples:
  hub_station(3, [(1, 2), (1, 3)])           → 1    # 1 reaches 1,2,3
  hub_station(3, [(1, 2), (2, 3), (3, 1)])   → 1    # cycle: every node reaches all
  hub_station(2, [])                         → -1   # neither reaches the other
  hub_station(1, [])                         → 1    # the lone station reaches "all"
  hub_station(4, [(1, 2), (2, 3), (2, 4)])   → 1

Constraints:
  - 1 <= n <= 1000
  - edges are directed; there may be cycles
  - O(n * (n + e)) time is acceptable
"""

from collections import deque


def hub_station(n: int, edges: list[tuple[int, int]]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", hub_station(3, [(1, 2), (1, 3)]), 1)
check("2 (cycle)", hub_station(3, [(1, 2), (2, 3), (3, 1)]), 1)
check("3 (no hub)", hub_station(2, []), -1)
check("4 (edge: single station)", hub_station(1, []), 1)
check("5 (branching)", hub_station(4, [(1, 2), (2, 3), (2, 4)]), 1)
