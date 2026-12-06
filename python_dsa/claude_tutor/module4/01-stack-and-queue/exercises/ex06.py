"""
Count Reachable Stations — Level 4

You are given a directed graph as an adjacency dict: graph[u] is the list of nodes
you can move to directly from u. Given a start node, return how many nodes are
reachable from it, INCLUDING the start node itself.

This is BFS (Module 3) on a graph given as a dict (Module 2): a deque frontier
plus a visited set. Mark a node visited when you ENQUEUE it, so no node is queued
twice — that keeps it O(V + E) even when the graph has cycles or a node has
several incoming edges. A node may have no entry in the dict (a sink); use
graph.get(node, []) so that does not crash.

Examples:
  count_reachable({1: [2, 3], 2: [4], 3: [], 4: []}, 1) → 4   # 1,2,3,4
  count_reachable({1: [2], 2: [1]}, 1)                  → 2   # cycle, still 1 and 2
  count_reachable({1: [], 2: [3], 3: []}, 2)            → 2   # 2 and 3
  count_reachable({1: []}, 1)                           → 1

Constraints:
  - node ids are hashable; up to 10_000 nodes
  - graph may contain cycles
  - O(V + E) time
"""

from collections import deque


def count_reachable(graph: dict, start) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", count_reachable({1: [2, 3], 2: [4], 3: [], 4: []}, 1), 4)
check("2 (cycle)", count_reachable({1: [2], 2: [1]}, 1), 2)
check("3 (partial)", count_reachable({1: [], 2: [3], 3: []}, 2), 2)
check("4 (edge: lone node)", count_reachable({1: []}, 1), 1)
