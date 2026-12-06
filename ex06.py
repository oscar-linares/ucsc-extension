"""
Haybale Queries — Level 5 (USACO Bronze caliber)

Farmer John has N hay bales scattered in a field. Each bale has a size.
You are given Q queries; for each query (A, B), count how many bales have
size in the closed interval [A, B].

A naive solution checks every bale for every query in O(N * Q). With
N, Q ≤ 10^5 that is 10^10 operations — too slow. You MUST:
  1. Sort the bales list ONCE upfront in O(N log N).
  2. Answer each query in O(log N) using bisect.

Total complexity must be O(N log N + Q log N).

Examples:
  n=6, q=3
  bales   = [3, 1, 4, 1, 5, 9]
  queries = [(1, 5), (2, 8), (6, 9)]

  sorted bales: [1, 1, 3, 4, 5, 9]

  (1, 5): bisect_right(5)=5, bisect_left(1)=0  → 5   [1,1,3,4,5]
  (2, 8): bisect_right(8)=5, bisect_left(2)=2  → 3   [3,4,5]
  (6, 9): bisect_right(9)=6, bisect_left(6)=5  → 1   [9]

  → [5, 3, 1]

Constraints:
  - 1 ≤ N, Q ≤ 10^5
  - Bale sizes and query bounds are positive integers
  - Multiple bales can have the same size
  - A query may return 0 (no bales in range)
"""

import bisect


def haybale_queries(
    n: int,
    q: int,
    bales: list[int],
    queries: list[tuple[int, int]],
) -> list[int]:
    # your solution here

    bales.sort()

    bales_count = []

    for query in queries:
        lo = query[0]
        hi = query[1]

        lo_idx = bisect.bisect_left(bales, lo)
        hi_idx = bisect.bisect_right(bales, hi)

        bales_count.append(hi_idx - lo_idx)

    return bales_count


# --- tests ---

# Main example from the problem description
if haybale_queries(
    6, 3,
    [3, 1, 4, 1, 5, 9],
    [(1, 5), (2, 8), (6, 9)],
) == [5, 3, 1]:
    print('1. success')
else:
    print('1. failure')


# # All bales the same size
if haybale_queries(
    3, 1,
    [10, 10, 10],
    [(10, 10)],
) == [3]:
    print('2. success')
else:
    print('2. failure')


# Single bale; two queries
if haybale_queries(
    1, 2,
    [5],
    [(1, 4), (5, 10)],
) == [0, 1]:
    print('3. success')
else:
    print('3. failure')


# Query range that exactly spans all bales
if haybale_queries(
    5, 1,
    [2, 8, 4, 6, 10],
    [(1, 10)],
) == [5]:
    print('4. success')
else:
    print('4. failure')


# Multiple non-overlapping queries with gaps
if haybale_queries(
    6, 3,
    [1, 2, 5, 6, 9, 10],
    [(3, 4), (5, 7), (8, 10)],
) == [0, 2, 2]:
    print('5. success')
else:
    print('5. failure')


