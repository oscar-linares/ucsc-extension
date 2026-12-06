"""
Find Insert Position — Level 2

Given a sorted list of distinct integers and a target value, return the index
where the target should be inserted to keep the list sorted.

If the target is already present, return its current index (i.e., do not
shift it — return the position of the existing element).

Use bisect_left to solve this in O(log n).

Examples:
  find_insert_position([1, 3, 5, 7, 9], 6)  → 3  (between 5 and 7)
  find_insert_position([1, 3, 5, 7, 9], 5)  → 2  (already in list)
  find_insert_position([1, 3, 5, 7, 9], 0)  → 0  (before everything)
  find_insert_position([1, 3, 5, 7, 9], 10) → 5  (after everything)

Constraints:
  - arr is sorted in ascending order with no duplicates
  - len(arr) can be 0
  - target is an integer; it may or may not be present in arr
"""

import bisect


def find_insert_position(arr: list[int], target: int) -> int:
    # your solution here

    return bisect.bisect_left(arr, target)




# --- tests ---
if find_insert_position([1, 3, 5, 7, 9], 6) == 3:
    print('1. success')
else:
    print('1. failure')

if find_insert_position([1, 3, 5, 7, 9], 5) == 2:
    print('2. success')
else:
    print('2. failure')

if find_insert_position([1, 3, 5, 7, 9], 0) == 0:
    print('3. success')
else:
    print('3. failure')

if find_insert_position([1, 3, 5, 7, 9], 10) == 5:
    print('4. success')
else:
    print('4. failure')

if find_insert_position([], 5) == 0:
    print('5. success')
else:
    print('5. failure')

if find_insert_position([1, 3, 5, 7, 9], 1) == 0:
    print('6. success')
else:
    print('6. failure')

if find_insert_position([1, 3, 5, 7, 9], 9) == 4:
    print('7. success')
else:
    print('7. failure')


