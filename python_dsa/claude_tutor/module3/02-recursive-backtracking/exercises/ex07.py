"""
Trapped Traveler — Level 4

You are given a list next_hop where next_hop[i] is the index you move to from
position i, or -1 if position i is an exit. Starting from a position you keep
following next_hop; if you ever revisit a position you have already stepped on,
you are stuck in an infinite loop (trapped). Return True if there EXISTS some
starting position from which you never reach an exit (you get trapped), and False
if every starting position eventually reaches an exit.

This is the "follow the chain and watch for a repeat" walk that powers cycle
detection: from each start, keep a `visited` set of positions seen on this walk;
if the next position is -1 you escaped, and if it is already in `visited` you
found a cycle. It is the missing piece you will combine with pairings in the next
exercise.

Examples:
  traps_traveler([1, 0])        → True    (0 -> 1 -> 0 -> ... loops)
  traps_traveler([1, -1])       → False   (0 -> 1 -> exit; 1 -> exit)
  traps_traveler([-1, -1])      → False   (every position is an exit)
  traps_traveler([1, 2, 0])     → True    (0 -> 1 -> 2 -> 0 ... loops)
  traps_traveler([2, 2, 1])     → True    (1 -> 2 -> 1 ... loops)
  traps_traveler([1, 2, 3, -1]) → False   (all chains reach the exit at index 3)

Constraints:
  - 1 <= len(next_hop) <= 1000
  - each next_hop[i] is -1 or a valid index
  - use a `visited` set while walking each starting position
"""


def traps_traveler(next_hop: list[int]) -> bool:
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1 (two-cycle)", traps_traveler([1, 0]), True)
check("2 (all escape)", traps_traveler([1, -1]), False)
check("3 (all exits)", traps_traveler([-1, -1]), False)
check("4 (three-cycle)", traps_traveler([1, 2, 0]), True)
check("5 (enters a loop)", traps_traveler([2, 2, 1]), True)
check("6 (chain to exit)", traps_traveler([1, 2, 3, -1]), False)
