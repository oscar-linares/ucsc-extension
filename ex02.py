"""
First Duplicate — Level 2

Given a list of items, return the first item that has already been seen earlier
in the list — that is, the element whose SECOND occurrence appears earliest. If
no element repeats, return None.

The "seen set" pattern: walk left to right, keep a set of everything seen so far.
The first time you meet an element that is already in the set, that is your
answer. Membership testing in a set is O(1), so the whole scan is O(n).

Examples:
  first_duplicate([1, 2, 3, 2, 1]) → 2     # 2 repeats (index 3) before 1 (index 4)
  first_duplicate(['a', 'b', 'c']) → None
  first_duplicate([4, 4])          → 4
  first_duplicate([1, 2, 3, 1, 2]) → 1

Constraints:
  - len(items) <= 10_000
  - every element is hashable
  - O(n) time
"""


def first_duplicate(items: list):
    # your solution here
    seen_set = set()
    for item in items:
        if item in seen_set:
            return item
        else:
            seen_set.add(item)

    return None


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", first_duplicate([1, 2, 3, 2, 1]), 2)
check("2 (no dup)", first_duplicate(["a", "b", "c"]), None)
check("3 (immediate)", first_duplicate([4, 4]), 4)
check("4", first_duplicate([1, 2, 3, 1, 2]), 1)
