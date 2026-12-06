"""
First Word With a Prefix — Level 2

Given a list of lowercase words `words` and a `prefix` string, return the index
(in SORTED order) of the first word that starts with `prefix`, or -1 if no word
does. Sort the words first, then binary-search for the start of the prefix block
— do not scan the whole list.

Return the index into the SORTED list (that is what the binary search gives you).

Examples:
  first_with_prefix(["ant", "apple", "app", "banana"], "app") → 1
  first_with_prefix(["ant", "apple", "app", "banana"], "b")   → 3
  first_with_prefix(["ant", "apple", "app", "banana"], "c")   → -1
  first_with_prefix(["ant", "apple", "app", "banana"], "ap")  → 1

Sorted order of the first list is: ['ant', 'app', 'apple', 'banana'].

Constraints:
  - len(words) <= 100_000
  - O(n log n) to sort, then O(log n) comparisons
"""

import bisect


def first_with_prefix(words: list[str], prefix: str) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


base = ["ant", "apple", "app", "banana"]  # sorted: ['ant','app','apple','banana']
check("1", first_with_prefix(base, "app"), 1)
check("2 (single letter)", first_with_prefix(base, "b"), 3)
check("3 (no match)", first_with_prefix(base, "c"), -1)
check("4 (prefix shorter than word)", first_with_prefix(base, "ap"), 1)
check("5 (matches first word)", first_with_prefix(base, "an"), 0)
