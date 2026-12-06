"""
Perfect Matchings — Level 4

Given an even integer n, return every way to split the numbers 0, 1, ..., n-1 into
n/2 unordered pairs (a "perfect matching"). Return a list of matchings; each
matching is a list of (a, b) tuples with a < b.

The trick that avoids generating the same matching twice: at each step find the
SMALLEST still-unpaired number and pair it with each later unpaired number in
turn (choose both directions of the partner link, recurse, then unchoose both).
The base case is "nothing is unpaired". Produce matchings in the order this
recipe yields them, so pair_matchings(4) is
[[(0,1),(2,3)], [(0,2),(1,3)], [(0,3),(1,2)]].

For n == 0 there is exactly one matching, the empty one ([[]]).

Examples:
  pair_matchings(0) → [[]]
  pair_matchings(2) → [[(0, 1)]]
  pair_matchings(4) → [[(0,1),(2,3)], [(0,2),(1,3)], [(0,3),(1,2)]]
  len(pair_matchings(6)) → 15

Constraints:
  - n is even, 0 <= n <= 10
  - use recursive backtracking on a `partner` array (partner[i] == -1 means free)
"""


def pair_matchings(n: int) -> list[list[tuple[int, int]]]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (edge: n=0)", pair_matchings(0), [[]])
check("2 (n=2)", pair_matchings(2), [[(0, 1)]])
check("3 (n=4)", pair_matchings(4),
      [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]])
check("4 (count for n=6 is 5!! = 15)", len(pair_matchings(6) or []), 15)
