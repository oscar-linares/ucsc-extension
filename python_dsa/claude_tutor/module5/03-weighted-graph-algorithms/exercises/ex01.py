"""
Build a Weighted Adjacency Map — Level 1

Given `n` nodes labeled 0..n-1 and a list of undirected weighted edges (each a
tuple (u, v, w)), build and return the adjacency map as a DICT OF DICTS:
graph[u][v] == w and graph[v][u] == w for every edge. Every node 0..n-1 must
appear as a key, even nodes with no edges (their value is an empty dict).

Assume there are no duplicate edges between the same pair of nodes.

Examples:
  build_adjacency(3, [(0, 1, 4), (0, 2, 1), (2, 1, 2)])
      → {0: {1: 4, 2: 1}, 1: {0: 4, 2: 2}, 2: {0: 1, 1: 2}}
  build_adjacency(1, [])
      → {0: {}}

Constraints:
  - 1 <= n <= 100_000, 0 <= len(edges) <= 200_000
  - O(n + len(edges)) time
"""


def build_adjacency(n: int, edges: list[tuple[int, int, int]]) -> dict:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check(
    "1",
    build_adjacency(3, [(0, 1, 4), (0, 2, 1), (2, 1, 2)]),
    {0: {1: 4, 2: 1}, 1: {0: 4, 2: 2}, 2: {0: 1, 1: 2}},
)
check("2 (edge: single isolated node)", build_adjacency(1, []), {0: {}})
check(
    "3 (isolated node present)",
    build_adjacency(3, [(0, 1, 5)]),
    {0: {1: 5}, 1: {0: 5}, 2: {}},
)
