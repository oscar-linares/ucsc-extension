# Recursive Backtracking

> **Module 3 · Topic 2**
>
> Prerequisites. Recursion basics, lists, and sets.

## The Core Idea

Try arranging name cards on a table. Put one person in the next spot and try every way to finish that arrangement. When that trial is over, pick up the last card you placed so the next trial starts from the same table. This “choose, explore, undo” routine is backtracking.

## 1. Restore the table before trying a sibling choice

Suppose you are designing a two-panel flag from red and blue. Put red in the first panel, try both colors in the second, and then take red out of the first panel before trying blue there. Each completed flag needs a snapshot. If you save the current list itself, later changes to your worktable also change what you saved.

```python
def flag_patterns(colors, panel_count):
    finished_flags = []
    panels = []

    def fill_next_panel():
        if len(panels) == panel_count:
            finished_flags.append(panels.copy())
            return

        for color in colors:
            panels.append(color)
            fill_next_panel()
            panels.pop()

    fill_next_panel()
    return finished_flags


assert flag_patterns(["red", "blue"], 2) == [
    ["red", "red"], ["red", "blue"], ["blue", "red"], ["blue", "blue"]
]
```

When `["red", "blue"]` is saved, the first pop leaves `["red"]`. Returning to the first decision and popping again leaves an empty table. A nested function can change a list in place. If it needs to assign a new value to an outer variable such as a result counter, use `nonlocal` or return the branch count to its caller. Create the working list inside the outer call so every search starts fresh.

## 2. Decide whether a choice uses up a card

For a lineup, the same person cannot stand in two spots. At each spot, inspect every card and take only one that is still on the table. Put that card back after exploring its branch. Use positions to identify cards if two labels can match.

```python
def seat_orders(names):
    chosen_names = []
    chosen_positions = set()
    orders = []

    def fill_seat():
        if len(chosen_names) == len(names):
            orders.append(chosen_names.copy())
            return

        for card_position, name in enumerate(names):
            if card_position in chosen_positions:
                continue

            chosen_positions.add(card_position)
            chosen_names.append(name)
            fill_seat()
            chosen_names.pop()
            chosen_positions.remove(card_position)

    fill_seat()
    return orders


assert seat_orders(["Ana", "Bo"]) == [["Ana", "Bo"], ["Bo", "Ana"]]
```

This enumerates permutations of the input positions. Repeated names can yield identical displayed lineups. With n cards there are n! complete position orders. Saving each one costs O(n) per order.

### Choose a group in shelf order

When picking two books from shelves A, B, and C, A then C and C then A represent the same group. Put the books in shelf order and, after picking one, only pick from shelves farther along. The next call gets the first eligible index, one beyond the choice you just made. This yields the groups AB, AC, and BC once each.

To decide which subsets meet a target, another common split is “include this book” or “leave it on the shelf.” Move to the next book in both branches. The empty shelf gives one completed selection if its running total meets the target.

## 3. Prune a branch when you know it cannot work

A flag rule says two red panels cannot touch. If the last panel is already red, putting red next would spoil every completion from that point. Skip that choice before calling the next step. You can count good outcomes by adding each branch's returned count. If you only need one outcome, return success as soon as a branch finds it, restoring any shared choices before passing success up.

Pruning is safe when your reason rules out every possible completion from that partial choice. For example, a running total above a target rules out all completions if the remaining numbers are nonnegative.

## 4. Pair everyone by starting with one unpaired person

To make seating pairs, take the first unmatched person. Give them a turn with every possible partner. Once you pick a partner, solve the smaller seating problem with both people set aside. Picking just one anchor person per round avoids recreating the same pairs in a different order.

```python
def pairings(people):
    finished_pairings = []
    current_pairs = []

    def pair_remaining(available):
        if not available:
            finished_pairings.append(current_pairs.copy())
            return

        first_person = available[0]
        for partner_index in range(1, len(available)):
            partner = available[partner_index]
            still_available = available[1:partner_index] + available[partner_index + 1:]

            current_pairs.append((first_person, partner))
            pair_remaining(still_available)
            current_pairs.pop()

    pair_remaining(people)
    return finished_pairings


assert len(pairings(["A", "B", "C", "D"])) == 3
```

A picks B, C, or D. In every branch there is only one way to pair the two who remain. An odd group has no complete pairings. Copying the remaining list keeps this small example easy to trace.

### Test a completed arrangement by following its route

A pairing problem may ask whether a traveler could get trapped under the resulting connections. Imagine marking every door you pass on one walk. If you return to a marked door and each door always sends you to the same place, you will repeat the trip forever. Clear the marks for a walk with a different starting door. In the code, use a fresh set for each walk and stop at an exit or at the first repeated position.

## When to Use This

Use backtracking when you build a candidate one choice at a time and need to explore possible completions. Decide what you put on the worktable, when a candidate is complete, and what changes you must undo. The time depends on how many branches survive, plus the cost of checking or copying each result.

## Worked Examples

### Finish a two-seat lineup

Seat Ana first, then Bo. Record the lineup and pick Bo's card up. The first seat still belongs to Ana until that entire branch returns. Then pick up Ana's card and try Bo first. The same two seats then produce Bo, Ana.

### Dry Runs Before Practice

- List the table contents just after recording `["red", "blue"]` and just after each subsequent pop.
- Pick two of A, B, C, D. After choosing C first under the shelf-order rule, which book is still eligible?
- Follow doors `0 → 2 → 1 → 2`. At which step can you declare the traveler trapped?

## Quick Reference

Choose one option, explore it, and undo every change before the next option. Save a copy of a completed candidate.
