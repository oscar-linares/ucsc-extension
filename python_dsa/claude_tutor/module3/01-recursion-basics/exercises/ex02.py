"""
Sum of Digits — Level 1

Given a non-negative integer n, return the sum of its decimal digits, computed
with recursion. Peel one digit off the end each call: n % 10 is the last digit,
n // 10 is everything before it.

The base case is a single-digit number (n < 10), which is its own digit sum.

Examples:
  sum_of_digits(0)     → 0
  sum_of_digits(7)     → 7
  sum_of_digits(1234)  → 10   (1 + 2 + 3 + 4)
  sum_of_digits(99999) → 45

Constraints:
  - 0 <= n <= 10**18
  - use recursion (no str(n), no loops)
  - O(d) time where d is the number of digits
"""


def sum_of_digits(n: int) -> int:
    # your solution here
    if n < 10:
        return n

    return n % 10 + sum_of_digits(n // 10)


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (base: single digit)", sum_of_digits(7), 7)
check("2 (zero)", sum_of_digits(0), 0)
check("3 (1234)", sum_of_digits(1234), 10)
check("4 (99999)", sum_of_digits(99999), 45)
