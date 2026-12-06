"""
Students in Range — Level 3

You have a list of student test scores (not necessarily sorted) and a series
of range queries. For each query (lo, hi), return the count of scores that
fall in the closed interval [lo, hi] (both endpoints inclusive).

Approach: sort the scores list ONCE, then answer each query in O(log n)
using bisect. Do not use a linear scan for each query.

Examples:
  scores  = [60, 65, 70, 75, 80, 85, 90, 95, 100]
  queries = [(70, 85), (90, 100), (50, 60)]
  students_in_range(scores, queries) → [4, 3, 1]

  Explanation (scores already sorted in this example):
    (70, 85): 70, 75, 80, 85           → 4 students
    (90, 100): 90, 95, 100             → 3 students
    (50, 60): 60                       → 1 student

Constraints:
  - scores may arrive in any order; sort them before querying
  - Each query is a tuple (lo, hi) with lo <= hi
  - scores may be empty; an empty list should return 0 for every query
  - scores may contain duplicates
"""

import bisect


def students_in_range(scores: list[int], queries: list[tuple[int, int]]) -> list[int]:
    # your solution here
    scores.sort()

    score_counts = []

    for query in queries:
        lo = query[0]
        hi = query[1]

        lo_idx = bisect.bisect_left(scores, lo)
        hi_idx = bisect.bisect_right(scores, hi) - 1

        # print('-' * 4, lo, hi, '-' * 4)
        # print(lo_idx)
        # print(hi_idx)

        score_count = int(hi_idx) - int(lo_idx) + 1

        score_counts.append(score_count)

    return score_counts


# --- tests ---
if students_in_range(
    [60, 65, 70, 75, 80, 85, 90, 95, 100],
    [(70, 85), (90, 100), (50, 60)],
) == [4, 3, 1]:
    print('1. success')
else:
    print('1. failure')


if students_in_range([1, 1, 1, 1], [(1, 1)]) == [4]:
    print('2. success')
else:
    print('2. failure')


if students_in_range([], [(0, 100)]) == [0]:
    print('3. success')
else:
    print('3. failure')


# Unsorted input — must still work after sorting
if students_in_range([90, 60, 80, 70], [(65, 85)]) == [2]:  # 70, 80
    print('4. success')
else:
    print('4. failure')


# Query with no matches
if students_in_range([10, 20, 30], [(40, 50)]) == [0]:
    print('5. success')
else:
    print('5. failure')


# Multiple queries on the same list
if students_in_range([1, 2, 3, 4, 5], [(1, 5), (2, 4), (3, 3)]) == [5, 3, 1]:
    print('6. success')
else:
    print('6. failure')


