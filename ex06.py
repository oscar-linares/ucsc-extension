"""
Longest Wait at the Convention — Level 5

There is ONE feeding station. You are given cows as a list of (arrival, duration)
tuples; a cow's SENIORITY is its index in this input list (index 0 is the MOST
senior). The station serves one cow at a time. Whenever the station is free, among
all cows that have arrived and not yet eaten it serves the MOST SENIOR one (the
smallest index); that cow eats for its `duration`, occupying the station. If no
cow has arrived yet, time jumps forward to the next arrival. A cow's wait is
(time it starts eating) - (its arrival time). Return the MAXIMUM wait over all
cows.

This is the USACO-Silver "Convention II" simulation. Sort the cows by
(arrival, seniority). Keep a min-heap of waiting cows keyed by (seniority, ...)
so heappop always yields the most senior waiter. Track `now` (the time the station
becomes free). Loop while cows remain unfed or the heap is non-empty:
  - if the heap has waiters, pop the most senior, update the max wait with
    now - arrival, then advance now by that cow's duration;
  - else jump now forward to the next unprocessed cow's arrival;
  - then push every not-yet-queued cow whose arrival <= now onto the heap.

Store each cow on the heap as (seniority, arrival, duration) so heap ordering is
by seniority and the payload never needs an ambiguous comparison.

Examples:
  longest_wait([(1, 5), (2, 3), (3, 2)]) → 6
      # cow0 eats [1,6) wait 0; cow1 eats [6,9) wait 4; cow2 eats [9,11) wait 6
  longest_wait([(5, 10)])                → 0
  longest_wait([(1, 10), (2, 1), (3, 1)]) → 9
  longest_wait([(0, 2), (0, 2), (0, 2)]) → 4

Constraints:
  - 1 <= len(cows) <= 100_000
  - arrival, duration are non-negative integers
  - O(n log n) time
"""

import heapq


def longest_wait(cows: list[tuple[int, int]]) -> int:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", longest_wait([(1, 5), (2, 3), (3, 2)]), 6)
check("2 (edge: single cow)", longest_wait([(5, 10)]), 0)
check("3 (senior blocks others)", longest_wait([(1, 10), (2, 1), (3, 1)]), 9)
check("4 (all arrive together)", longest_wait([(0, 2), (0, 2), (0, 2)]), 4)
