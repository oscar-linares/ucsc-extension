"""
Cheapest Path Cost — Level 2

Given `n` nodes (0..n-1), a list of undirected weighted edges (u, v, w), a
`source`, and a `target`, return the minimum total cost of a path from source to
target, or -1 if the target is unreachable. The cost from a node to itself is 0.

Build the dict-of-dicts adjacency map, then run Dijkstra: a min-heap of
(cost_so_far, node) and a `visited` set. Skip a node the moment you pop it a
second time (lazy deletion); the FIRST time you pop a node its cost is final, so
you may return as soon as you pop the target.

Examples (edges = [(0,1,4),(0,2,1),(2,1,2),(1,3,1),(2,3,5)], n = 5):
  cheapest_path_cost(5, edges, 0, 3) → 4     # 0 ->2 ->1 ->3 = 1+2+1
  cheapest_path_cost(5, edges, 0, 0) → 0
  cheapest_path_cost(5, edges, 0, 4) → -1    # node 4 is isolated

Constraints:
  - 1 <= n <= 100_000, edge weights are non-negative
  - O(E log V) time
  - You will need: import heapq
"""

import heapq


def cheapest_path_cost(
    n: int, edges: list[tuple[int, int, int]], source: int, target: int
) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


E = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
check("1", cheapest_path_cost(5, E, 0, 3), 4)
check("2 (edge: source == target)", cheapest_path_cost(5, E, 0, 0), 0)
check("3 (unreachable)", cheapest_path_cost(5, E, 0, 4), -1)
