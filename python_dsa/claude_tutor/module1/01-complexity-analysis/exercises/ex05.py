"""
Fence Painting — Level 5 (USACO Bronze caliber)

Farmer John has a fence of exactly 100 units, with positions labeled 0 to 99.
Painter 1 paints the contiguous segment [a, b), meaning positions a, a+1, ..., b-1.
Painter 2 paints the contiguous segment [c, d), meaning positions c, c+1, ..., d-1.
The two segments may overlap, be disjoint, or one may contain the other.

Return the total number of positions that are painted by at least one painter.

Strategy: Create a list of 100 booleans (one per position), initialized to False.
Mark True for every position in [a, b), then mark True for every position in [c, d).
Overlapping positions get marked True twice — that's fine, True stays True.
Finally, count the True values.

This "expand to flat array" trick is the canonical solution to USACO Bronze
"Fence Painting" (December 2015). The key insight is that the fence is a FIXED
constant (100), so the array is O(1) in size no matter what the inputs are.

Examples:
  count_painted(0, 5, 3, 8)   → 8    # [0,4] union [3,7] = positions 0-7
  count_painted(0, 10, 20, 30) → 20  # disjoint: 10 + 10 = 20 positions
  count_painted(5, 15, 5, 15)  → 10  # identical segments: just 10 positions
  count_painted(0, 50, 25, 75) → 75  # overlapping: positions 0-74

Constraints:
  - 0 <= a < b <= 100
  - 0 <= c < d <= 100
  - All inputs are integers
  - Expected complexity: O(1) — the fence size is a fixed constant, not n
"""


def count_painted(a: int, b: int, c: int, d: int) -> int:
    # your solution here
    fence = [False] * 100  # O(1) space since size is fixed at 100
    
    fence[a:b] = [True] * (b - a)
    fence[c:d] = [True] * (d - c)
    
    counter = sum(fence)
    print(counter)
    return counter


# --- tests ---
if count_painted(0, 5, 3, 8) == 8:
    print('1. success')
else:
    print('1. failure')

if count_painted(0, 10, 20, 30) == 20:
    print('2. success')
else:
    print('2. failure')

if count_painted(5, 15, 5, 15) == 10:  # edge case: identical segments
    print('3. success')
else:
    print('3. failure')

if count_painted(0, 50, 25, 75) == 75:
    print('4. success')
else:
    print('4. failure')

