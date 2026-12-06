"""
Missing Items — Level 3

You are given two lists: `required` (everything you need) and `have` (everything
you currently possess). Return the SET of required items that you do NOT have.
If you have everything required, return an empty set.

This is the set difference operation (-). `set(required) - set(have)` keeps the
elements of the first set that are not in the second. Note the direction matters:
required minus have, not the other way around.

Examples:
  missing_items([1, 2, 3], [2])        → {1, 3}
  missing_items(['a', 'b'], ['a', 'b']) → set()
  missing_items([], [1])               → set()
  missing_items([1, 1, 2], [2])        → {1}

Constraints:
  - len(required), len(have) <= 10_000
  - all elements are hashable
  - O(len(required) + len(have)) time
"""


def missing_items(required: list, have: list) -> set:
    # your solution here
    return set(required) - set(have)


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", missing_items([1, 2, 3], [2]), {1, 3})
check("2 (nothing missing)", missing_items(["a", "b"], ["a", "b"]), set())
check("3 (edge: empty required)", missing_items([], [1]), set())
check("4 (dups)", missing_items([1, 1, 2], [2]), {1})
