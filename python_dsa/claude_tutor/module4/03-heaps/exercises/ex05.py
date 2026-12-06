"""
Minimum Combine Cost — Level 4

You have a list of positive weights. You repeatedly combine two piles into one:
the cost of a combine is the sum of the two piles' weights, and the combined pile
(with that summed weight) goes back into the pool. You keep combining until a
single pile remains. Return the MINIMUM total cost. With 0 or 1 pile the cost is 0.

The greedy that minimizes total cost is: always combine the two SMALLEST piles.
A min-heap makes that cheap — pop the two smallest, add their sum to the cost,
and push the sum back so it can be combined again later. (This is the classic
Huffman / "connect ropes" heap simulation.)

Examples:
  min_combine_cost([1, 2, 3, 4]) → 19
      # 1+2=3 (cost 3) -> [3,3,4]; 3+3=6 (cost 9) -> [4,6]; 4+6=10 (cost 19)
  min_combine_cost([5])          → 0
  min_combine_cost([])           → 0
  min_combine_cost([4, 3, 2, 6]) → 29
  min_combine_cost([1, 1])       → 2

Constraints:
  - 0 <= len(weights) <= 100_000, weights are positive integers
  - O(n log n) time
"""

import heapq


def min_combine_cost(weights: list[int]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", min_combine_cost([1, 2, 3, 4]), 19)
check("2 (edge: single pile)", min_combine_cost([5]), 0)
check("3 (edge: empty)", min_combine_cost([]), 0)
check("4", min_combine_cost([4, 3, 2, 6]), 29)
check("5 (two piles)", min_combine_cost([1, 1]), 2)
