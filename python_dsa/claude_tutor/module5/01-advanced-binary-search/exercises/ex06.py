"""
Slowest Eating Speed — Level 4

There are `piles` of bananas and `hours` hours before the guard returns. Each
hour you choose ONE pile and eat up to `speed` bananas from it; a pile of size p
takes ceil(p / speed) hours to finish (you cannot move to another pile mid-hour).
Return the SMALLEST integer eating `speed` that finishes every pile within
`hours` hours.

This is binary search on the answer with a real predicate: possible(speed) sums
ceil(pile / speed) over all piles and checks it is <= hours. Faster speeds are
always at least as good, so possible is monotone (False...False True...True).
Bound the search with speed in [1, max(piles)].

Examples:
  min_eating_speed([3, 6, 7, 11], 8)          → 4
  min_eating_speed([30, 11, 23, 4, 20], 5)    → 30
  min_eating_speed([30, 11, 23, 4, 20], 6)    → 23
  min_eating_speed([1], 1)                     → 1

Constraints:
  - 1 <= len(piles) <= 100_000, 1 <= piles[i] <= 10**9
  - len(piles) <= hours  (a valid speed always exists)
  - O(n log(max(piles))) time
  - You may compute ceil(p / s) as (p + s - 1) // s (integer math, no floats).
"""


def min_eating_speed(piles: list[int], hours: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", min_eating_speed([3, 6, 7, 11], 8), 4)
check("2 (one hour per pile)", min_eating_speed([30, 11, 23, 4, 20], 5), 30)
check("3", min_eating_speed([30, 11, 23, 4, 20], 6), 23)
check("4 (edge: single pile, single hour)", min_eating_speed([1], 1), 1)
check("5 (huge pile)", min_eating_speed([1000000000], 2), 500000000)
