"""
Earliest Conflict — Level 3

Given a list of (start, end) time intervals, find the first overlapping pair
when the intervals are processed in order of start time. Return a tuple of
their indices in the ORIGINAL input list, (i, j) where i < j in the original
list (the interval with the smaller original index listed first).

Two intervals overlap if the start of the later one is strictly less than the
end of the earlier one: later_start < earlier_end.

If no two intervals overlap, return None.

Examples:
  earliest_conflict([(0,5),(3,8),(10,15)]) → (0, 1)
      Sorted by start: (0,5), (3,8), (10,15). 3 < 5 → overlap. Original
      indices: 0 and 1.

  earliest_conflict([(0,5),(6,10),(11,15)]) → None
      No pair overlaps.

  earliest_conflict([(5,10),(0,3),(2,7)]) → (1, 2)
      Original indices: idx0=(5,10), idx1=(0,3), idx2=(2,7).
      Sorted by start: (0,3,idx=1), (2,7,idx=2), (5,10,idx=0).
      Check (0,3) vs (2,7): 2 < 3 → overlap! Original indices: 1 and 2.
      Return (1, 2) since 1 < 2.

Constraints:
  - All intervals have end > start (positive duration).
  - Start and end values are non-negative integers.
  - The list may be empty or have a single interval (both return None).
"""


def earliest_conflict(intervals: list[tuple]) -> tuple | None:
    # your solution here
    intervals_sorted = sorted(intervals, key = lambda x: x[0])
    
    # for every interval, there is overlap if the end of the first interval is greater than or equal than the first element of the next interval
    for i in range(1, len(intervals_sorted)):
        # print(intervals_sorted[i-1][1], intervals_sorted[i][0])
        if intervals_sorted[i-1][1] > intervals_sorted[i][0]:
            # print(intervals.index(intervals_sorted[i-1]), intervals.index(intervals_sorted[i]))
            return (intervals.index(intervals_sorted[i-1]), intervals.index(intervals_sorted[i]))


# --- tests ---

# Intervals 0 and 1 overlap: [0,5) and [3,8) share time 3–5
if earliest_conflict([(0, 5), (3, 8), (10, 15)]) == (0, 1):
    print('1. success')
else:
    print('1. failure')


# No overlaps
if earliest_conflict([(0, 5), (6, 10), (11, 15)]) is None:
    print('2. success')
else:
    print('2. failure')


# After sorting by start: (0,3,idx1),(2,7,idx2),(5,10,idx0). First overlap: idx1 and idx2
if earliest_conflict([(5, 10), (0, 3), (2, 7)]) == (1, 2):
    print('3. success')
else:
    print('3. failure')


# Empty list → no conflict
if earliest_conflict([]) is None:
    print('4. success')
else:
    print('4. failure')


# Single interval → no conflict
if earliest_conflict([(1, 5)]) is None:
    print('5. success')
else:
    print('5. failure')


# Adjacent (touching at a point) but NOT overlapping: end == next start is not an overlap
if earliest_conflict([(0, 5), (5, 10)]) is None:
    print('6. success')
else:
    print('6. failure')


# Three-way pile-up — earliest conflict is between the first two sorted intervals
if earliest_conflict([(1, 10), (2, 8), (3, 6)]) == (0, 1):
    print('7. success')
else:
    print('7. failure')


