"""
Find Maximum — Level 1

Given a list of at least one integer, return the maximum value.
You may NOT use Python's built-in max() function.
Iterate through the list once, keeping track of the largest value seen so far.

Examples:
  find_max([3, 1, 4, 1, 5, 9]) → 9
  find_max([-5, -3, -1, -4])   → -1
  find_max([42])               → 42

Constraints:
  - len(nums) >= 1 (the list is never empty)
  - Elements can be negative
  - Expected complexity: O(n) — a single pass through the list
"""


def find_max(nums: list[int]) -> int:
    # your solution here
    assert len(nums) > 0, "Input list must contain at least one integer."
    max_num = float('-inf')
    for n in nums:
        if n > max_num:
            max_num = n

    return max_num


# --- tests ---
if find_max([3, 1, 4, 1, 5, 9]) == 9:
   print('1. success')
else:
   print('1. failure')

if find_max([-5, -3, -1, -4]) == -1:
   print('2. success')
else:
   print('2. failure')    

if find_max([42]) == 42:  # edge case: single-element list
   print('3. success')
else:
   print('3. failure')    

