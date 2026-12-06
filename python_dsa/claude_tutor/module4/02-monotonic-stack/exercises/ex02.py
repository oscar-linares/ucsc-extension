"""
Days Until Warmer — Level 2

Given a list of daily temperatures, return a list where position i is the NUMBER
OF DAYS you must wait after day i for a strictly warmer temperature. If no warmer
day ever comes, put 0 at that position.

Same monotonic-stack scan as Next Greater Element, but store the DISTANCE i - j
when you pop index j, instead of the value.

Examples:
  days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]) → [1, 1, 4, 2, 1, 1, 0, 0]
  days_until_warmer([30, 40, 50, 60])                 → [1, 1, 1, 0]
  days_until_warmer([30, 30, 30])                     → [0, 0, 0]   # never strictly warmer

Constraints:
  - len(temps) <= 100_000
  - O(n) time
"""


def days_until_warmer(temps: list[int]) -> list[int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]), [1, 1, 4, 2, 1, 1, 0, 0])
check("2 (all rising)", days_until_warmer([30, 40, 50, 60]), [1, 1, 1, 0])
check("3 (all equal)", days_until_warmer([30, 30, 30]), [0, 0, 0])
check("4 (edge: empty)", days_until_warmer([]), [])
