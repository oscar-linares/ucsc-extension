"""
Integer Power — Level 2

Given an integer base and a non-negative integer exp, return base raised to the
power exp, using recursion (do NOT use ** or pow). Shrink the exponent by one
each call: base^exp = base * base^(exp-1).

The base case is exp == 0, where the answer is 1 (anything to the power 0 is 1).

Examples:
  power(2, 10) → 1024
  power(5, 0)  → 1
  power(3, 4)  → 81
  power(10, 3) → 1000
  power(2, 1)  → 2

Constraints:
  - exp >= 0
  - use recursion (no ** operator, no pow, no loops)
  - O(exp) time, O(exp) stack depth
"""


def power(base: int, exp: int) -> int:
    # your solution here
    if exp < 0:
        raise ValueError("No negative exponents allowed")
    elif exp == 0:
        return 1
    else:
        return base * power(base, exp - 1)


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (2^10)", power(2, 10), 1024)
check("2 (base: exp 0)", power(5, 0), 1)
check("3 (3^4)", power(3, 4), 81)
check("4 (10^3)", power(10, 3), 1000)
check("5 (exp 1)", power(2, 1), 2)
