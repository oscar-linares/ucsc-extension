"""
Cow Dance — Minimum Stage Width — Level 5  (USACO Silver caliber)

N cows perform a dance on a stage that can hold at most K cows at once. Cow i
dances for `durations[i]` units of time. The show runs like this: at time 0 the
first K cows step on; whenever a cow finishes, the NEXT waiting cow immediately
steps on and dances for her full duration (starting at the moment she steps on).
The show ends when the last cow finishes.

Given `durations` and a limit `t_max`, return the SMALLEST stage width K such
that the whole show finishes by time t_max (last finish time <= t_max).

This is binary search on the answer, and the predicate is a HEAP SIMULATION.
For a given K, simulate with a min-heap of "finish times": push the first K cows
(finishing at their duration), then repeatedly pop the earliest finisher (that
becomes the current time) and push the next cow finishing at current_time +
duration. If any finish time exceeds t_max, K is too small. A wider stage can
only finish sooner, so possible(K) is monotone. Bound K in [1, N].

Examples:
  min_stage_width([1, 2, 3, 4, 5], 7)          → 3
  min_stage_width([5, 5, 5], 5)                → 3
  min_stage_width([1, 1, 1, 1, 1, 1], 2)       → 3
  min_stage_width([4], 10)                     → 1

Constraints:
  - 1 <= len(durations) <= 100_000
  - every duration <= t_max (so K = N always finishes in time)
  - O(n log n log n) time  (log n binary-search steps, each an n log n heap sim)
  - You will need: import heapq
"""

import heapq


def min_stage_width(durations: list[int], t_max: int) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", min_stage_width([1, 2, 3, 4, 5], 7), 3)
check("2 (all equal, must run together)", min_stage_width([5, 5, 5], 5), 3)
check("3 (six unit cows, budget 2)", min_stage_width([1, 1, 1, 1, 1, 1], 2), 3)
check("4 (edge: single cow)", min_stage_width([4], 10), 1)
check("5", min_stage_width([2, 3, 4, 3, 2], 6), 3)
