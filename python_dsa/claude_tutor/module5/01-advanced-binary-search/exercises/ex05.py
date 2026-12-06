"""
Smallest Staircase Height — Level 3

A staircase is built row by row: row 1 needs 1 block, row 2 needs 2 blocks, ...,
row k needs k blocks. So a staircase of k rows uses 1 + 2 + ... + k = k*(k+1)//2
blocks in total. Given a `target` number of blocks, return the SMALLEST number of
rows k such that a k-row staircase uses AT LEAST `target` blocks.

This is your first "binary search on the answer": the predicate
    possible(k) = (k*(k+1)//2 >= target)
is monotone — once a height works, every taller height works too. Search the
False -> True boundary instead of scanning k = 1, 2, 3, ...

Examples:
  smallest_staircase_height(1)  → 1    # 1 block  >= 1
  smallest_staircase_height(3)  → 2    # 1+2 = 3  >= 3
  smallest_staircase_height(4)  → 3    # 1+2+3 = 6 >= 4  (2 rows give only 3)
  smallest_staircase_height(7)  → 4    # 1+2+3+4 = 10 >= 7 (3 rows give only 6)

Constraints:
  - 1 <= target <= 10**18
  - Must run in O(log target) — do NOT loop k upward one at a time.
"""


def smallest_staircase_height(target: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (edge: smallest target)", smallest_staircase_height(1), 1)
check("2 (exact triangular)", smallest_staircase_height(3), 2)
check("3 (just over)", smallest_staircase_height(4), 3)
check("4", smallest_staircase_height(7), 4)
check("5 (exact triangular 10)", smallest_staircase_height(10), 4)
check("6", smallest_staircase_height(15), 5)
