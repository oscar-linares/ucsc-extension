"""
Closest Value — Level 4

Given a sorted list of distinct integers and a target value, return the
element in the list that is closest to the target.

If two elements are equally close (one smaller, one larger), return the
SMALLER one.

Use bisect to find the insertion point, then check the one or two neighbors
around that point.

Examples:
  closest_value([1, 4, 7, 10, 13], 5)   → 4   (|4-5|=1, |7-5|=2 → 4 wins)
  closest_value([1, 4, 7, 10, 13], 6)   → 4   (|4-6|=2, |7-6|=1 → wait, 7 is closer)

Wait — re-check example 2:
  |4 - 6| = 2,  |7 - 6| = 1  → 7 is strictly closer → return 7

The tie-breaking rule only applies when BOTH candidates are EQUALLY distant.
  closest_value([1, 4, 7, 10, 13], 5)   → 4   (|4-5|=1 vs |7-5|=2 → 4 wins)
  closest_value([2, 6], 4)              → 2   (|2-4|=2, |6-4|=2 → tie → return smaller: 2)

More examples:
  closest_value([1, 4, 7, 10, 13], 0)   → 1   (below all elements)
  closest_value([1, 4, 7, 10, 13], 100) → 13  (above all elements)
  closest_value([5], 3)                 → 5   (only one element)

Constraints:
  - arr is sorted in ascending order with no duplicates
  - len(arr) >= 1 (guaranteed non-empty)
  - target may be smaller than arr[0] or larger than arr[-1]
"""

import bisect


def closest_value(arr: list[int], target: int) -> int:
    # your solution here

    i = bisect.bisect_left(arr, target)  

    if i == 0:
        # left_val = right_val = arr[i]
        return arr[i]
    elif i == len(arr):
        # left_val = right_val = arr[i-1]
        return arr[i-1]
    else:
        left_val = arr[i-1]
        right_val = arr[i]
        

    # print(left_val)
    # print(right_val)

    if right_val == target:
        return target
    else:
        right_diff = abs(right_val - target)
        left_diff = abs(left_val - target)

    if left_diff == right_diff:
        return left_val
    elif left_diff < right_diff:
        return left_val
    else:
        return right_val


# --- tests ---
if closest_value([1, 4, 7, 10, 13], 5) == 4:  # 4 is distance 1, 7 is distance 2
    print('1. success')
else:
    print('1. failure')

if closest_value([2, 6], 4) == 2:  # tie → return smaller
    print('2. success')
else:
    print('2. failure')

if closest_value([1, 4, 7, 10, 13], 0) == 1:  # below all elements
    print('3. success')
else:
    print('3. failure')

if closest_value([1, 4, 7, 10, 13], 100) == 13:  # above all elements
    print('4. success')
else:
    print('4. failure')

if closest_value([5], 3) == 5:  # single element
    print('5. success')
else:
    print('5. failure')

if closest_value([1, 4, 7, 10, 13], 7) == 7:  # exact match
    print('6. success')
else:
    print('6. failure')

if closest_value([1, 4, 7, 10, 13], 9) == 10:  # 10 is distance 1, 7 is distance 2
    print('7. success')
else:
    print('7. failure')

if closest_value([1, 4, 7, 10, 13], 6) == 7:  # 7 is distance 1, 4 is distance 2
    print('8. success')
else:
    print('8. failure')


