"""
Shortest Distances to All Nodes — Level 3

Given `n` nodes (0..n-1), a list of undirected weighted edges (u, v, w), and a
`source`, return a dict mapping each REACHABLE node to its shortest-path cost from
the source. Nodes that cannot be reached are simply omitted from the dict (the
source itself maps to 0).

This is one full Dijkstra sweep: do not stop early at a target — run until the
heap empties, finalizing each node the first time it is popped. The finalized
`dist` dict IS your answer.

Examples (edges = [(0,1,4),(0,2,1),(2,1,2),(1,3,1),(2,3,5)], n = 5):
  shortest_distances(5, edges, 0) → {0: 0, 2: 1, 1: 3, 3: 4}
      # node 4 is isolated, so it is omitted
  shortest_distances(5, edges, 4) → {4: 0}

Dict EQUALITY ignores key order, so returning {0:0, 1:3, 2:1, 3:4} also passes.

Constraints:
  - 1 <= n <= 100_000, edge weights are non-negative
  - O(E log V) time
  - You will need: import heapq
"""

import heapq


def shortest_distances(
    n: int, edges: list[tuple[int, int, int]], source: int
) -> dict:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


E = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
check("1", shortest_distances(5, E, 0), {0: 0, 2: 1, 1: 3, 3: 4})
check("2 (isolated source)", shortest_distances(5, E, 4), {4: 0})
check("3 (from node 3)", shortest_distances(5, E, 3), {3: 0, 1: 1, 2: 3, 0: 4})
