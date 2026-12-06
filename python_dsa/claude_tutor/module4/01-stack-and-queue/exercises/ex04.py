"""
Elimination Circle — Level 3

n people numbered 1..n stand in a circle. Starting the count at person 1, you
count off k people; the k-th person is removed from the circle. Counting then
resumes from the next person, again removing every k-th person, until nobody is
left. Return the list of people in the ORDER they are removed.

This is a queue problem: model the circle with a collections.deque. To count off
k people, move the first k-1 to the back (they survive this round), then the
person now at the front is the k-th — remove them. Repeat until the deque is
empty. (deque.rotate(-(k-1)) does the "move k-1 to the back" step in one call.)

Examples:
  elimination_order(5, 2) → [2, 4, 1, 5, 3]
  elimination_order(1, 3) → [1]
  elimination_order(3, 1) → [1, 2, 3]   # k=1 removes the current front each time

Constraints:
  - 1 <= n <= 5000, 1 <= k <= 1000
  - use collections.deque (front/back ops are O(1))
"""

from collections import deque


def elimination_order(n: int, k: int) -> list[int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", elimination_order(5, 2), [2, 4, 1, 5, 3])
check("2 (edge: single person)", elimination_order(1, 3), [1])
check("3 (k=1 removes front)", elimination_order(3, 1), [1, 2, 3])
check("4", elimination_order(6, 3), [3, 6, 4, 2, 5, 1])
