# Sorting

## The Core Idea

An event organizer could search a pile of sign-up cards every time they need to know who arrives next. Put the cards in arrival order once, and each next decision is nearby. Sorting pays for itself when the order makes the rest of the work easier.

## 1. Choose which copy to rearrange

Keep the original sign-up sheet if its arrival order matters. Make a sorted copy for the new task. If the original sheet can be reordered, sort the list directly.

```python
arrival_minutes = [15, 4, 9]
ordered_minutes = sorted(arrival_minutes)
assert ordered_minutes == [4, 9, 15]
assert arrival_minutes == [15, 4, 9]

arrival_minutes.sort(reverse=True)
assert arrival_minutes == [15, 9, 4]
```

`list.sort()` updates the list and returns `None`. `sorted(...)` returns a new list and accepts any iterable. Python sorting takes O(n log n) comparisons in the worst case.

## 2. Write the rule you would put on a scorecard

Imagine ranking contestants by higher score first. If two contestants tie, put the alphabetically earlier name first. Sort using a pair of labels. The first label decides the winner unless it ties, then the second label decides.

```python
def ranking_key(contestant):
    name, score = contestant
    score_order = -score
    return score_order, name


contestants = [("Mina", 82), ("Omar", 90), ("Ada", 90)]
ranked = sorted(contestants, key=ranking_key)
assert ranked == [("Ada", 90), ("Omar", 90), ("Mina", 82)]
```

Scores 90 and 82 become −90 and −82, so 90 comes first in ascending key order. Both top contestants have the same first label, so Ada comes before Omar. A named key function lets you read the rule next to the field names. A short key like `key=len` works when the rule already has a clear name. A lambda such as `key=lambda name: name.lower()` is another way to supply a one-expression key.

### Decide what ties should keep

If equally urgent orders should remain in arrival order, give them the same key. Python sorting is **stable**, so equal keys keep their original order. This also makes two-pass sorting possible. Sort by the tie-break first, then make the main sort stable across those ties.

```python
orders = [("first", 2), ("second", 1), ("third", 2)]


def order_priority(order):
    label, priority = order
    return priority


prioritized = sorted(orders, key=order_priority)
assert prioritized == [("second", 1), ("first", 2), ("third", 2)]
```

## 3. Sort, then make nearby decisions

### Spot overlapping bookings

Arrange bookings by start time. Compare the next start with the current booking's end. If they overlap, you have a conflict. If they are separate, nothing starting later can overlap the current booking.

```python
def has_booking_conflict(bookings):
    # Each booking is (start, end), with start < end.
    by_start = sorted(bookings)

    for position in range(1, len(by_start)):
        earlier_start, earlier_end = by_start[position - 1]
        next_start, next_end = by_start[position]
        if next_start < earlier_end:
            return True

    return False


assert has_booking_conflict([(10, 12), (3, 8), (0, 5)])
assert not has_booking_conflict([(0, 5), (5, 7)])
```

After sorting, the 3 o'clock booking starts while the 0-to-5 booking is still using the room. Arriving exactly when a booking ends is allowed. If a task asks for all conflicts, overlapping neighbors can be only part of the answer.

### Match two ordered lists

Assign each shelf a box by height while minimizing total absolute mismatch. If two assignments cross, swapping them to match shorter with shorter and taller with taller can only improve the total or leave it the same. For heights 2 and 7 and shelves 1 and 8, the ordered matching costs 1 + 1. Crossing the matches costs 6 + 6.

```python
box_heights = [7, 2]
shelf_heights = [1, 8]
ordered_boxes = sorted(box_heights)
ordered_shelves = sorted(shelf_heights)
mismatch = 0

for box_height, shelf_height in zip(ordered_boxes, ordered_shelves):
    mismatch += abs(box_height - shelf_height)

assert mismatch == 2
```

This assumes equal list lengths and absolute differences. Other cost rules need their own argument for why pairing in order works.

## When to Use This

- Put records in the order the question asks you to inspect them.
- Make duplicates or overlapping intervals easier to encounter in one scan.
- Carry original positions along with the records when you will need to refer back to them.

## Worked Examples

### Order a short waiting list

If two jobs have priority 1 and one has priority 2, put both priority-1 jobs first. If they arrived in the order X, Z, Y and X and Y have priority 1, stable sorting gives X, Y, Z. Their tie preserves the order they arrived in.

### Dry Runs Before Practice

- Rank `[("Jo", 9), ("Al", 9), ("Li", 10)]` with score descending and name ascending. Write the two keys for each record.
- For bookings `[(6, 7), (1, 4), (3, 5)]`, point to the first overlap after sorting.
- If two words have the same length, predict their order under `sorted(words, key=len)`.

## Quick Reference

Choose the sorting key in words, decide what ties should do, and pick between a new sorted list and sorting the existing list.
