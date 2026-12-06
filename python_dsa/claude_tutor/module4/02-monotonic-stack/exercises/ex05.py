"""
Sum of Next-Greater Distances — Level 4

Given a list of integers, for each element that HAS a strictly-greater element to
its right, add the distance (in indices) from that element to its nearest such
greater element. Elements with no greater element to their right contribute 0.
Return the total sum of these distances.

This is one monotonic-stack pass (next-greater-to-the-right), but instead of
storing each distance in a result array you accumulate them into a single running
total: when you pop index j because nums[i] > nums[j], add i - j. It is the
bridge to the two-pass "both sides" problem: master the single-direction sum
first.

Examples:
  sum_next_greater_distances([2, 1, 3])    → 3    # 2->idx2 (dist 2), 1->idx2 (dist 1)
  sum_next_greater_distances([3, 2, 1])    → 0    # nothing greater to the right
  sum_next_greater_distances([1, 2, 3])    → 2    # 1->1, 2->1
  sum_next_greater_distances([1, 3, 2, 4]) → 4    # 1->1, 3->2, 2->1

Constraints:
  - len(nums) <= 100_000
  - "nearest" greater element only; strictly greater
  - O(n) time
"""


def sum_next_greater_distances(nums: list[int]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", sum_next_greater_distances([2, 1, 3]), 3)
check("2 (none greater)", sum_next_greater_distances([3, 2, 1]), 0)
check("3 (increasing)", sum_next_greater_distances([1, 2, 3]), 2)
check("4", sum_next_greater_distances([1, 3, 2, 4]), 4)
check("5 (edge: empty)", sum_next_greater_distances([]), 0)
