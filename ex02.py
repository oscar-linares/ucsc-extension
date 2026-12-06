"""
Search Range — Level 2

Given a sorted list of integers (which may contain duplicates) and a target
value, return a tuple (first_index, last_index) representing the first and
last positions where the target appears.

If the target is not present in the list, return (-1, -1).

Use bisect to solve this efficiently in O(log n).

Examples:
  search_range([1, 3, 3, 3, 5, 7], 3) → (1, 3)
  search_range([1, 2, 3], 4)          → (-1, -1)
  search_range([5], 5)                → (0, 0)

Constraints:
  - arr is sorted in ascending order; duplicates are allowed
  - len(arr) can be 0
  - Return (-1, -1) if target is absent
"""

import bisect


def search_range(arr: list[int], target: int) -> tuple[int, int]:
    # your solution here
    left_index = bisect.bisect_left(arr, target)
    right_index = bisect.bisect_right(arr, target)

    if left_index > (len(arr) - 1):
        return (-1, -1)
    else:
        return(left_index, right_index - 1)

# --- tests ---
if search_range([1, 3, 3, 3, 5, 7], 3) == (1, 3):
    print('1. success')
else:
    print('1. failure')

if search_range([1, 2, 3], 4) == (-1, -1):
    print('2. success')
else:
    print('2. failure')

if search_range([5], 5) == (0, 0):
    print('3. success')
else:
    print('3. failure')

if search_range([1, 1, 1, 1], 1) == (0, 3):
    print('4. success')
else:
    print('4. failure')

if search_range([], 7) == (-1, -1):
    print('5. success')
else:
    print('5. failure')

if search_range([1, 2, 3, 4, 5], 1) == (0, 0):
    print('6. success')
else:
    print('6. failure')

if search_range([1, 2, 3, 4, 5], 5) == (4, 4):
    print('7. success')
else:
    print('7. failure')


