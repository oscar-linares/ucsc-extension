"""
Factorial — Level 1

The factorial of a non-negative integer n, written n!, is the product of all
integers from 1 to n, with 0! defined to be 1. Compute it with recursion (no
loops, no math.factorial). Return an int.

Recall: n! = n * (n-1)!, and the base case is 0! = 1.

Examples:
  factorial(0)  → 1
  factorial(1)  → 1
  factorial(5)  → 120
  factorial(10) → 3628800

Constraints:
  - 0 <= n <= 900
  - use recursion (a base case + a recursive call)
  - O(n) time, O(n) stack depth
"""


def factorial(n: int) -> int:
    # your solution here
    if n < 0:
        raise ValueError("n must be non-negative")
    elif n == 0: # base case
        return 1
    else: 
        return factorial(n - 1) * n


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (base: 0!)", factorial(0), 1)
check("2 (1!)", factorial(1), 1)
check("3 (5!)", factorial(5), 120)
check("4 (10!)", factorial(10), 3628800)
