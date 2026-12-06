"""
Superbull — Maximum XOR Spanning Tree — Level 5  (USACO Silver caliber)

There are N teams, and team i has an id `ids[i]`. ANY two teams can play, and the
score of a game between teams u and v is `ids[u] ^ ids[v]` (bitwise XOR). The
tournament plays exactly N-1 games and must keep every team connected into a
single bracket (a spanning tree). Return the MAXIMUM possible total score.

This is a MAXIMUM spanning tree on a COMPLETE graph. Use Prim with two twists:
  1. Max-heap via negation: push (-weight, node), and un-negate on pop.
  2. No explicit edge list: when you finalize node u, loop over every other node v
     and compute the edge weight ids[u] ^ ids[v] ON THE FLY. Keep a
     best_edge[v] array (start at float('-inf')) and only push into v when you
     find a heavier edge, so the heap stays small.

Examples:
  max_tournament_score([4, 5, 3])    → 13    # games 4^3=7 and 5^3=6
  max_tournament_score([1, 2, 3, 4]) → 18
  max_tournament_score([10, 20])     → 30    # single game 10^20
  max_tournament_score([7])          → 0     # one team, no games

Constraints:
  - 1 <= N <= 2000, 0 <= ids[i] < 2**30
  - O(N**2 log N) time (complete graph)
  - You will need: import heapq
"""

import heapq


def max_tournament_score(ids: list[int]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", max_tournament_score([4, 5, 3]), 13)
check("2", max_tournament_score([1, 2, 3, 4]), 18)
check("3 (edge: single game)", max_tournament_score([10, 20]), 30)
check("4 (edge: one team)", max_tournament_score([7]), 0)
check("5", max_tournament_score([0, 7, 1, 6]), 20)
