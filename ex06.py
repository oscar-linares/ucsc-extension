"""
Two-Colorable Graph — Level 4

You are given n nodes labeled 0..n-1 and a list of undirected edges. Return True if
the graph is bipartite: you can color every node one of two colors so that no edge
connects two nodes of the same color. (Equivalently: the group can be split into
two teams with every edge going between the teams.)

Flood each component while assigning colors: give the start color 0, and give each
neighbor the OPPOSITE color of the node you came from (1 - c). Use a color map that
doubles as the visited set. If you ever reach an already-colored neighbor whose
color equals the current node's color, an edge joins two same-colored nodes, so
return False. Every component must be checked (loop over all nodes).

Examples:
  is_bipartite(4, [(0,1),(1,2),(2,3),(3,0)]) → True   (4-cycle: colorable)
  is_bipartite(3, [(0,1),(1,2),(2,0)])       → False  (triangle: odd cycle)
  is_bipartite(2, [(0,1)])                    → True
  is_bipartite(5, [(0,1),(2,3),(3,4),(4,2)])  → False  (component 2-3-4 is a triangle)
  is_bipartite(3, [])                          → True   (no edges)

Constraints:
  - 1 <= n <= 1000
  - edges are undirected; nodes are 0..n-1
  - use flood fill that assigns alternating colors and detects a clash
"""


def is_bipartite(n: int, edges: list[tuple[int, int]]) -> bool:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (even cycle)", is_bipartite(4, [(0, 1), (1, 2), (2, 3), (3, 0)]), True)
check("2 (triangle)", is_bipartite(3, [(0, 1), (1, 2), (2, 0)]), False)
check("3 (single edge)", is_bipartite(2, [(0, 1)]), True)
check("4 (triangle in a component)",
      is_bipartite(5, [(0, 1), (2, 3), (3, 4), (4, 2)]), False)
check("5 (no edges)", is_bipartite(3, []), True)
