"""
Binary Search — Level 1

Given a sorted list of distinct integers and a target value, return the INDEX
of the target in the list. If the target is not present, return -1.

You MUST implement this using the manual lo/hi/mid template. Do NOT use
bisect, list.index(), or the `in` operator.

Examples:
  binary_search([1, 3, 5, 7, 9], 7) → 3
  binary_search([1, 3, 5, 7, 9], 4) → -1

Constraints:
  - arr is sorted in ascending order with no duplicates
  - len(arr) can be 0 (empty list)
  - All values fit in a standard Python int
"""


def binary_search(arr: list[int], target: int) -> int:
    # your solution here
    lo = 0
    hi = len(arr) - 1

    arr.sort()

    # binary search: for a sorted list split in the middel, check if the target equal mids, if so return value
    while hi >= lo:

        mid = (lo + hi) // 2
        # print(arr[mid])

        if arr[mid] == target:
            return mid
        elif target < arr[mid]:
            hi = mid - 1
        else:
            lo = mid + 1

    return -1


# --- tests ---
if binary_search([1, 3, 5, 7, 9], 7) == 3:
    print('1. success')
else:
    print('1. failure')

if binary_search([1, 3, 5, 7, 9], 4) == -1:
    print('2. success')
else:
    print('2. failure')

if binary_search([], 5) == -1:
    print('3. success')
else:
    print('3. failure')

if binary_search([42], 42) == 0:
    print('4. success')
else:
    print('4. failure')

if binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1) == 0:
    print('5. success')
else:
    print('5. failure')

if binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10) == 9:
    print('6. success')
else:
    print('6. failure')


