"""
Previous Greater Element — Level 3

Given a list of integers, return a list where position i holds the nearest element
to the LEFT of nums[i] that is strictly greater than nums[i], or -1 if none.

This is the mirror of Next Greater Element, and it is even simpler in one respect:
the answer for index i is just whatever survives on TOP of a decreasing stack
after you pop everything <= nums[i]. Use <= so an equal earlier value is not
reported as "greater". Push i after reading the survivor.

Examples:
  previous_greater([2, 1, 3]) → [-1, 2, -1]
  previous_greater([1, 2, 3]) → [-1, -1, -1]
  previous_greater([3, 2, 1]) → [-1, 3, 2]
  previous_greater([2, 2, 3]) → [-1, -1, -1]   # equal value is not strictly greater

Constraints:
  - len(nums) <= 100_000
  - O(n) time
"""


def previous_greater(nums: list[int]) -> list[int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", previous_greater([2, 1, 3]), [-1, 2, -1])
check("2 (increasing)", previous_greater([1, 2, 3]), [-1, -1, -1])
check("3 (decreasing)", previous_greater([3, 2, 1]), [-1, 3, 2])
check("4 (equal not greater)", previous_greater([2, 2, 3]), [-1, -1, -1])
check("5 (edge: empty)", previous_greater([]), [])
