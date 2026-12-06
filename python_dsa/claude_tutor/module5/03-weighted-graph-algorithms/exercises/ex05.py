"""
Minimum Spanning Tree Cost — Level 3

Given `n` nodes (0..n-1) and a list of undirected weighted edges (u, v, w),
return the minimum total weight needed to connect ALL nodes into one tree (a
minimum spanning tree). If the graph is disconnected (cannot connect every node),
return -1. A single node with no edges costs 0.

Use Prim's algorithm — the same min-heap + `visited` engine as Dijkstra, but the
heap key is the EDGE WEIGHT that attaches a new node (not cost from a source).
Start at node 0 with weight 0; each time you finalize a node, add the weight that
pulled it in and push its unvisited neighbors' edge weights. If you finish having
visited fewer than n nodes, the graph is disconnected.

Examples:
  mst_cost(4, [(0,1,4),(0,2,1),(2,1,2),(1,3,1),(2,3,5)]) → 4     # edges 1 + 2 + 1
  mst_cost(3, [(0,1,1),(1,2,2),(0,2,3)])                 → 3     # edges 1 + 2
  mst_cost(4, [(0,1,1),(2,3,1)])                         → -1    # two components
  mst_cost(1, [])                                        → 0

Constraints:
  - 1 <= n <= 100_000, edge weights are non-negative
  - O(E log V) time
  - You will need: import heapq
"""

import heapq


def mst_cost(n: int, edges: list[tuple[int, int, int]]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", mst_cost(4, [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]), 4)
check("2 (triangle)", mst_cost(3, [(0, 1, 1), (1, 2, 2), (0, 2, 3)]), 3)
check("3 (disconnected)", mst_cost(4, [(0, 1, 1), (2, 3, 1)]), -1)
check("4 (edge: single node)", mst_cost(1, []), 0)
