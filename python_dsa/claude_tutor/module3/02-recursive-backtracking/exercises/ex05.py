"""
Count Valid Line-Ups — Level 3

You are arranging `items` (distinct labels) in a line. You are given a list of
`adjacent_pairs`, each a 2-tuple (a, b) meaning "a and b must stand next to each
other" (in either order). Count how many of the arrangements (permutations of all
items) satisfy EVERY adjacency requirement. Return an int.

This is the USACO "Lineup" shape scaled down. Generate every permutation with the
used-tracking template, and at the base case check the rule: build a
value -> position map, {v: i for i, v in enumerate(current)}, and require
abs(pos[a] - pos[b]) == 1 for every required pair. Increment a nonlocal counter
on each arrangement that passes.

Examples:
  count_valid_lineups(['A','B','C'], [('A','B')])             → 4
  count_valid_lineups(['A','B','C','D'], [('A','B'),('C','D')]) → 8
  count_valid_lineups(['A','B'], [])                          → 2
  count_valid_lineups(['A','B','C'], [('A','B'),('B','C'),('A','C')]) → 0
  count_valid_lineups(['A','B','C','D'], [('A','B'),('B','C')]) → 4

Constraints:
  - 1 <= len(items) <= 7, items are distinct
  - every label in adjacent_pairs appears in items
  - use recursive backtracking (permutations) + a nonlocal counter
"""


def count_valid_lineups(items: list, adjacent_pairs: list[tuple]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (one pair, 3 items)", count_valid_lineups(["A", "B", "C"], [("A", "B")]), 4)
check("2 (two disjoint pairs)",
      count_valid_lineups(["A", "B", "C", "D"], [("A", "B"), ("C", "D")]), 8)
check("3 (no constraints)", count_valid_lineups(["A", "B"], []), 2)
check("4 (impossible: all mutually adjacent)",
      count_valid_lineups(["A", "B", "C"], [("A", "B"), ("B", "C"), ("A", "C")]), 0)
check("5 (chain A-B-C block)",
      count_valid_lineups(["A", "B", "C", "D"], [("A", "B"), ("B", "C")]), 4)
