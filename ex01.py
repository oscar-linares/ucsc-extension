"""
Count Unique — Level 1

Given a list of items, return the number of DISTINCT items it contains.
Duplicates are counted once. An empty list has zero distinct items.

Examples:
  count_unique([1, 2, 2, 3, 3, 3]) → 3
  count_unique([])                 → 0
  count_unique(['a', 'a', 'a'])    → 1
  count_unique([5])                → 1

Constraints:
  - len(items) <= 10_000
  - every element is hashable
  - O(n) time
"""


def count_unique(items: list) -> int:
    # your solution here
    return len(set(items))


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", count_unique([1, 2, 2, 3, 3, 3]), 3)
check("2 (edge: empty)", count_unique([]), 0)
check("3 (all same)", count_unique(["a", "a", "a"]), 1)
check("4 (edge: single)", count_unique([5]), 1)
