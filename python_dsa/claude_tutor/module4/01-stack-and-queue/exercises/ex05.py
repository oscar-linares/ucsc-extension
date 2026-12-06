"""
Evaluate Postfix Expression — Level 3

You are given an arithmetic expression in Reverse Polish Notation (postfix) as a
list of string tokens. Each token is either an integer (possibly negative, e.g.
"-3") or one of the operators "+", "-", "*". Evaluate it and return the integer
result. The input is always a valid expression that reduces to a single value.

Use a stack: push numbers; on an operator pop the top two operands, apply the
operator, and push the result. WATCH THE ORDER — the second operand is popped
first, so for "-" you compute a - b where a is the one popped SECOND.

Examples:
  eval_rpn(["2", "3", "+"])            → 5      # 2 + 3
  eval_rpn(["4", "5", "*", "2", "-"])  → 18     # (4 * 5) - 2
  eval_rpn(["3", "4", "+", "2", "*"])  → 14     # (3 + 4) * 2
  eval_rpn(["5"])                      → 5

Constraints:
  - tokens is non-empty and valid; operators are only + - *
  - len(tokens) <= 10_000
  - O(n) time
"""


def eval_rpn(tokens: list[str]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", eval_rpn(["2", "3", "+"]), 5)
check("2", eval_rpn(["4", "5", "*", "2", "-"]), 18)
check("3 (edge: single number)", eval_rpn(["5"]), 5)
check("4 (nested)", eval_rpn(["3", "4", "+", "2", "*"]), 14)
check("5 (order matters for -)", eval_rpn(["10", "2", "-", "3", "*"]), 24)
