"""
Rotate Left — Level 1

Given a list and a non-negative integer k, return a NEW list rotated left
by k positions. A left rotation by k means the first k elements are moved
to the end of the list, and everything else shifts forward.

The original list must not be modified. If k equals the length of the list,
the result is identical to the original.

Examples:
  rotate_left([1, 2, 3, 4, 5], 2) → [3, 4, 5, 1, 2]
  rotate_left([1, 2, 3], 0)       → [1, 2, 3]
  rotate_left([1, 2, 3], 3)       → [1, 2, 3]
  rotate_left(['a', 'b', 'c', 'd'], 1) → ['b', 'c', 'd', 'a']

Constraints:
  - 0 <= k <= len(lst)
  - lst may contain any type of element
  - Return a new list; do not modify the original
"""


def rotate_left(lst: list, k: int) -> list:
    # your solution here
    front_ls = lst[k:]
    back_ls = lst[:k]
    print(back_ls + front_ls)

    return back_ls + front_ls


# --- tests ---
if rotate_left([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]:
    print('1. success')
else:
    print('1. failure')

if rotate_left([1, 2, 3], 0) == [1, 2, 3]:  # edge case: k=0, no rotation
    print('2. success')
else:
    print('2. failure')

if rotate_left([1, 2, 3], 3) == [1, 2, 3]:  # edge case: k=len(lst), full rotation
    print('3. success')
else:
    print('3. failure')

if rotate_left(['a', 'b', 'c', 'd'], 1) == ['b', 'c', 'd', 'a']:
    print('4. success')
else:
    print('4. failure')

if rotate_left([42], 0) == [42]:  # edge case: single-element list
    print('5. success')
else:
    print('5. failure')

if rotate_left([1, 2, 3, 4, 5], 5) == [1, 2, 3, 4, 5]:  # edge case: k equals length
    print('6. success')
else:
    print('6. failure')

