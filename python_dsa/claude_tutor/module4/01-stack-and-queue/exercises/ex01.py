"""
Reverse With a Stack — Level 1

Given a list, return a NEW list with the same elements in reverse order. You must
build it using a stack: push every element onto a list, then pop them all off.
(Pushing then popping reverses the order — that is the LIFO property.)

Do NOT use slicing (items[::-1]), reversed(), or list.reverse().

Examples:
  reverse_with_stack([1, 2, 3]) → [3, 2, 1]
  reverse_with_stack([])        → []
  reverse_with_stack(['a', 'b']) → ['b', 'a']

Constraints:
  - len(items) <= 10_000
  - O(n) time
"""


def reverse_with_stack(items: list) -> list:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", reverse_with_stack([1, 2, 3]), [3, 2, 1])
check("2 (edge: empty)", reverse_with_stack([]), [])
check("3", reverse_with_stack(["a", "b"]), ["b", "a"])
check("4 (edge: single)", reverse_with_stack([7]), [7])
