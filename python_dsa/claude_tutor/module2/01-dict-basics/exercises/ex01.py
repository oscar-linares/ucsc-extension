"""
Count Occurrences — Level 1

Given a list of items, return a dictionary mapping each distinct item to the
number of times it appears in the list. Items may be of any hashable type
(ints, strings, etc.). An empty list returns an empty dictionary.

Examples:
  count_occurrences(['a', 'b', 'a', 'c', 'b', 'a']) → {'a': 3, 'b': 2, 'c': 1}
  count_occurrences([])                              → {}
  count_occurrences([7])                             → {7: 1}
  count_occurrences([1, 1, 1, 1])                    → {1: 4}

Constraints:
  - len(items) <= 10_000
  - every element is hashable
  - O(n) time
"""


def count_occurrences(items: list) -> dict:
    # your solution here
    freque = {}
    for item in items:
        freque[item] = freque.get(item, 0) + 1
    
    return freque


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", count_occurrences(["a", "b", "a", "c", "b", "a"]), {"a": 3, "b": 2, "c": 1})
check("2 (edge: empty)", count_occurrences([]), {})
check("3 (edge: single)", count_occurrences([7]), {7: 1})
check("4 (all same)", count_occurrences([1, 1, 1, 1]), {1: 4})
