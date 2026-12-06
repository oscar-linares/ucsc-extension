"""
Most Common Element — Level 2

Given a list of items, return the element that appears the most times.

Tie-break rule: if two or more elements are tied for the highest count, return
the one that appears EARLIEST in the list (its first occurrence has the smallest
index). For an empty list, return None.

Examples:
  most_common(['apple', 'pear', 'apple', 'orange', 'pear', 'apple']) → 'apple'
  most_common(['a', 'b', 'b', 'a'])     → 'a'   # tie 2-2, 'a' appears first
  most_common(['a', 'b', 'c', 'b', 'c']) → 'b'  # tie 2-2, 'b' appears before 'c'
  most_common(['x'])                     → 'x'
  most_common([])                        → None

Constraints:
  - len(items) <= 10_000
  - every element is hashable
  - O(n) time
"""


def most_common(items: list):
    # your solution here
    freque = {} 

    if not items:
        return None

    for item in items:
        freque[item] = freque.get(item, 0) + 1

    sorted_ls = sorted(freque.items(), reverse=True, key=lambda x: x[1])

    return sorted_ls[0][0]




# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", most_common(["apple", "pear", "apple", "orange", "pear", "apple"]), "apple")
check("2 (tie -> earliest)", most_common(["a", "b", "b", "a"]), "a")
check("3 (edge: single)", most_common(["x"]), "x")
check("4 (tie -> earliest)", most_common(["a", "b", "c", "b", "c"]), "b")
check("5 (edge: empty)", most_common([]), None)
