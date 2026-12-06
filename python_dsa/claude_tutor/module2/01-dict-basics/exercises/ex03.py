"""
Total By Name — Level 3

You are given a list of transactions, each a tuple (name, amount) where name is
a string and amount is an integer (which may be negative). Return a dictionary
mapping each name to the SUM of all its amounts.

This is the accumulation pattern: instead of counting (always +1), you add a
running total per key. Amounts can be negative, so a name can total to zero.

Examples:
  total_by_name([('alice', 5), ('bob', 3), ('alice', 2)]) → {'alice': 7, 'bob': 3}
  total_by_name([])                                        → {}
  total_by_name([('x', -1), ('x', 1)])                     → {'x': 0}
  total_by_name([('a', 10)])                               → {'a': 10}

Constraints:
  - len(transactions) <= 10_000
  - amounts are integers, possibly negative
  - O(n) time
"""


def total_by_name(transactions: list[tuple[str, int]]) -> dict[str, int]:
    # your solution here
    ledger = {}
    for name, amount in transactions:
        ledger[name] = ledger.get(name, 0) + amount
    return ledger


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", total_by_name([("alice", 5), ("bob", 3), ("alice", 2)]), {"alice": 7, "bob": 3})
check("2 (edge: empty)", total_by_name([]), {})
check("3 (sums to zero)", total_by_name([("x", -1), ("x", 1)]), {"x": 0})
check("4 (edge: single)", total_by_name([("a", 10)]), {"a": 10})
