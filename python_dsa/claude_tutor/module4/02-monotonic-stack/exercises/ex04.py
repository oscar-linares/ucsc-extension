"""
Stock Span — Level 3

The "span" of a stock on day i is the number of consecutive days ending on day i
(including day i) on which the price was LESS THAN OR EQUAL TO the price on day i.
Given the list of daily prices, return the list of spans.

The span reaches back exactly to the previous day with a STRICTLY GREATER price,
so this is a previous-greater scan reporting a distance. Keep a decreasing stack
of indices; pop while the top price is <= today's; then:
  - if the stack is empty, no earlier day was greater, so the span is i + 1;
  - otherwise the span is i - stack[-1].

Examples:
  stock_span([100, 80, 60, 70, 60, 75, 85]) → [1, 1, 1, 2, 1, 4, 6]
  stock_span([10, 20, 30])                  → [1, 2, 3]
  stock_span([30, 20, 10])                  → [1, 1, 1]
  stock_span([5])                           → [1]

Constraints:
  - 1 <= len(prices) <= 100_000
  - O(n) time
"""


def stock_span(prices: list[int]) -> list[int]:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", stock_span([100, 80, 60, 70, 60, 75, 85]), [1, 1, 1, 2, 1, 4, 6])
check("2 (all rising)", stock_span([10, 20, 30]), [1, 2, 3])
check("3 (all falling)", stock_span([30, 20, 10]), [1, 1, 1])
check("4 (edge: single)", stock_span([5]), [1])
