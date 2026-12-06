"""
Count Connected Components — Level 3

You are given n nodes labeled 0..n-1 and a list of undirected edges (each a pair
(u, v)). Return the number of connected components — groups of nodes that can
reach one another through edges. A node with no edges is its own component.

This is the same flood-fill idea as counting islands, but the neighbors come from
an ADJACENCY MAP instead of grid directions. First build adj[node] = set of
neighbors (add both directions for each undirected edge). Then scan nodes 0..n-1;
each unvisited node starts a new component that you flood (using a visited set) to
absorb.

Examples:
  count_components(5, [(0,1),(1,2),(3,4)]) → 2    ({0,1,2} and {3,4})
  count_components(4, [])                   → 4    (four isolated nodes)
  count_components(3, [(0,1),(1,2),(0,2)])  → 1    (a triangle: all connected)
  count_components(1, [])                   → 1
  count_components(6, [(0,1),(2,3),(3,4),(4,2)]) → 3

Constraints:
  - 1 <= n <= 1000
  - edges are undirected; nodes are 0..n-1
  - use flood fill on an adjacency map + an outer scan over all nodes
"""


def count_components(n: int, edges: list[tuple[int, int]]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (two groups)", count_components(5, [(0, 1), (1, 2), (3, 4)]), 2)
check("2 (all isolated)", count_components(4, []), 4)
check("3 (triangle)", count_components(3, [(0, 1), (1, 2), (0, 2)]), 1)
check("4 (edge: single node)", count_components(1, []), 1)
check("5 (edge + cycle + isolated)",
      count_components(6, [(0, 1), (2, 3), (3, 4), (4, 2)]), 3)
