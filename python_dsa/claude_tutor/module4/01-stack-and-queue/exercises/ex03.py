"""
Valid Bracket Sequence — Level 2

Given a string containing only the six bracket characters ()[]{}, return True if
the brackets are balanced AND correctly nested. Each closing bracket must match
the most recent unmatched opening bracket of the SAME type. An empty string is
valid.

A counter is not enough here: "([)]" has matching counts but the brackets cross,
so it is invalid. You need a stack to remember the exact opener each closer must
match. (A closer -> opener dict, as in Module 2, keeps the matching clean.)

Examples:
  valid_brackets("()[]{}")  → True
  valid_brackets("([{}])")  → True
  valid_brackets("(]")      → False   # ')' expected, ']' found
  valid_brackets("([)]")    → False   # brackets cross
  valid_brackets("(")       → False   # never closed

Constraints:
  - s contains only the characters ()[]{}
  - len(s) <= 10_000
  - O(n) time
"""


def valid_brackets(s: str) -> bool:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", valid_brackets("()[]{}"), True)
check("2 (nested)", valid_brackets("([{}])"), True)
check("3 (wrong closer)", valid_brackets("(]"), False)
check("4 (crossing)", valid_brackets("([)]"), False)
check("5 (edge: empty)", valid_brackets(""), True)
check("6 (unclosed)", valid_brackets("("), False)
