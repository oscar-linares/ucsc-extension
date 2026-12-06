"""
Next Greater Element — Level 1

Given a list of integers, return a list of the same length where position i holds
the nearest element to the RIGHT of nums[i] that is strictly greater than nums[i].
If no such element exists, put -1 at that position.

This is the canonical monotonic-stack scan: keep a stack of indices whose values
are decreasing, and when the current value is bigger than the top of the stack,
that current value is the "next greater" for the popped index.

Examples:
  next_greater([2, 1, 3]) → [3, 3, -1]
  next_greater([5, 4, 3]) → [-1, -1, -1]
  next_greater([1, 2, 3]) → [2, 3, -1]
  next_greater([2, 2, 3]) → [3, 3, -1]   # equal values do not count as "greater"

Constraints:
  - len(nums) <= 100_000
  - O(n) time (each index pushed and popped at most once)
"""


def next_greater(nums: list[int]) -> list[int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", next_greater([2, 1, 3]), [3, 3, -1])
check("2 (strictly decreasing)", next_greater([5, 4, 3]), [-1, -1, -1])
check("3 (increasing)", next_greater([1, 2, 3]), [2, 3, -1])
check("4 (edge: empty)", next_greater([]), [])
check("5 (equal not greater)", next_greater([2, 2, 3]), [3, 3, -1])
