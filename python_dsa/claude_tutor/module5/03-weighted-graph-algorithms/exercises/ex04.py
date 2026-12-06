"""
Cheapest Route, Fewest Stops — Level 4  (USACO Silver caliber)

Given `n` cities (0..n-1) and a list of undirected roads (u, v, cost), find the
route from `source` to `target` that FIRST minimizes total cost, and AMONG all
minimum-cost routes prefers the one with the FEWEST roads used (fewest hops).
Return a tuple (cost, hops), or (-1, -1) if the target is unreachable. A city to
itself is (0, 0).

Run Dijkstra with a heap of (cost, hops, node). Because tuples compare
element-by-element, the heap pops the smallest cost first and breaks ties by the
smallest hops automatically — you do not write any tie-break logic yourself. Push
(cost + edge_cost, hops + 1, neighbor).

Examples (edges = [(0,1,1),(1,2,1),(0,2,2),(2,3,1),(0,3,4)], n = 5):
  cheapest_fewest(5, edges, 0, 3) → (3, 2)   # 0 ->2 ->3 costs 3 in 2 hops
                                             # (0 ->1 ->2 ->3 also costs 3 but 3 hops)
  cheapest_fewest(5, edges, 0, 2) → (2, 1)   # direct 0 ->2 beats 0 ->1 ->2
  cheapest_fewest(5, edges, 0, 4) → (-1, -1) # node 4 is isolated

Constraints:
  - 1 <= n <= 100_000, edge costs are non-negative
  - O(E log V) time
  - You will need: import heapq
"""

import heapq


def cheapest_fewest(
    n: int, edges: list[tuple[int, int, int]], source: int, target: int
) -> tuple[int, int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


E = [(0, 1, 1), (1, 2, 1), (0, 2, 2), (2, 3, 1), (0, 3, 4)]
check("1 (tie broken by fewer hops)", cheapest_fewest(5, E, 0, 3), (3, 2))
check("2", cheapest_fewest(5, E, 0, 2), (2, 1))
check("3 (edge: source == target)", cheapest_fewest(5, E, 0, 0), (0, 0))
check("4 (unreachable)", cheapest_fewest(5, E, 0, 4), (-1, -1))
