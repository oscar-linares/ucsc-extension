"""
Balanced Parentheses — Level 2

Given a string containing only the characters '(' and ')', return True if every
parenthesis is matched and correctly ordered, else False. An empty string is
balanced. A ')' that appears before any matching '(' makes the string invalid,
and any '(' left unclosed at the end makes it invalid.

Because there is only one kind of bracket, you do NOT need a stack — a running
balance counter is enough (but you may use a stack if you prefer).

Examples:
  balanced_parens("(())")  → True
  balanced_parens("(()")   → False   # one '(' never closed
  balanced_parens(")(")    → False   # ')' before any '('
  balanced_parens("")      → True

Constraints:
  - s contains only '(' and ')'
  - len(s) <= 10_000
  - O(n) time
"""


def balanced_parens(s: str) -> bool:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", balanced_parens("(())"), True)
check("2 (unclosed open)", balanced_parens("(()"), False)
check("3 (edge: empty)", balanced_parens(""), True)
check("4 (close before open)", balanced_parens(")("), False)
check("5", balanced_parens("()()"), True)
