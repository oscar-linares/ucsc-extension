"""
Autocomplete: k-th Word With a Prefix — Level 3

Given a list of lowercase words `words`, a `prefix`, and a 1-indexed integer `k`,
return the k-th word (in SORTED order) that starts with `prefix`. If fewer than
`k` words start with the prefix, return None.

Sort the words once, binary-search to the start of the prefix block, then step
forward by k-1. You must GUARD the result: after stepping, the index may run past
the end of the list, or land on a word that no longer starts with the prefix.

Examples:
  autocomplete(["aa", "ab", "abc", "abd", "b"], "ab", 1) → "ab"
  autocomplete(["aa", "ab", "abc", "abd", "b"], "ab", 2) → "abc"
  autocomplete(["aa", "ab", "abc", "abd", "b"], "ab", 4) → None
  autocomplete(["aa", "ab", "abc", "abd", "b"], "a", 4)  → "abd"

Constraints:
  - len(words) <= 100_000, k >= 1
  - O(n log n) to sort, then O(log n) per lookup
"""

import bisect


def autocomplete(words: list[str], prefix: str, k: int):
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


base = ["aa", "ab", "abc", "abd", "b"]  # already sorted
check("1", autocomplete(base, "ab", 1), "ab")
check("2", autocomplete(base, "ab", 2), "abc")
check("3", autocomplete(base, "ab", 3), "abd")
check("4 (k past block)", autocomplete(base, "ab", 4), None)
check("5 (broad prefix)", autocomplete(base, "a", 4), "abd")
check("6 (k past block)", autocomplete(base, "a", 5), None)
check("7 (no match at all)", autocomplete(base, "z", 1), None)
