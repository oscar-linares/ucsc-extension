# Set Operations

## The Core Idea

At a concert, a bouncer crosses names off a guest list. For each new arrival, the question is simply “has this name checked in?” A set remembers which distinct names are present and supports fast membership checks. It works like the labels on a row of folders when you only need the labels.

## 1. Spot the first repeat as it arrives

Keep a record of every guest who has checked in. A guest whose name is already there is the first repeat you have encountered. Check before adding the current guest so that each new name gets one chance to enter.

```python
def first_repeat(guest_names):
    checked_in = set()

    for guest in guest_names:
        if guest in checked_in:
            return guest
        checked_in.add(guest)

    return None


assert first_repeat(["Ana", "Bo", "Cy", "Bo", "Ana"]) == "Bo"
```

Bo repeats first even though Ana appeared first in the original queue. Set membership and adding take O(1) average time for common keys. Scanning a list for membership takes O(n) in the worst case, so using a set here keeps the complete pass at O(n) expected time.

`set()` creates an empty set. `{}` creates an empty dictionary. Adding a name twice leaves one copy. `discard(name)` removes a name if present. `remove(name)` raises `KeyError` if it is absent. `len(set(names))` counts distinct names. If you also want arrival order, keep a list and add a name to it only the first time you see it.

## 2. Compare two checklists

The organizers have two volunteer rosters. Which volunteers can be contacted by either team? Which are shared? Which are assigned to exactly one team? Write the question in words first, then pick the operation.

| Question | Operation | With A = {Ana, Bo} and B = {Bo, Cy} |
| --- | --- | --- |
| Who is on either list? | `A \| B` | Ana, Bo, Cy |
| Who appears on both? | `A & B` | Bo |
| Who is on A and missing from B? | `A - B` | Ana |
| Who is on exactly one list? | `A ^ B` | Ana, Cy |

```python
required_supplies = {"water", "maps", "flashlights"}
packed_supplies = {"water", "maps", "snacks"}
missing_supplies = required_supplies - packed_supplies

assert missing_supplies == {"flashlights"}
```

Difference has a direction. Subtract the things packed from the things required. Reversing the subtraction answers which packed supplies are extra. For two sets, intersection takes O(min(len(A), len(B))) expected time. Union and symmetric difference take time proportional to the combined input sizes on average.

## 3. Narrow a shared list one group at a time

To find a meeting time everyone can make, start with the first person's options. When you read the second schedule, cross out every option that person cannot make. Repeat for each remaining person. A time crossed out once can never come back.

```python
def times_everyone_can_make(schedules):
    # At least one schedule is supplied.
    shared_times = set(schedules[0])

    for schedule_index in range(1, len(schedules)):
        next_schedule = set(schedules[schedule_index])
        shared_times = shared_times & next_schedule

    return shared_times


assert times_everyone_can_make([[9, 10, 12], [10, 12], [9, 10]]) == {10}
```

After the first two schedules, 10 and 12 survive. The last schedule removes 12. If the shared set becomes empty, you can stop.

### Compare every pair when the question changes

To find the two people who share the most available times, give every pair a turn. Convert each schedule to a set once, then intersect the relevant pair. Start the inner index after the first person so you never compare a person with themselves or count the same pairing twice.

```python
schedules = [[9, 10], [10, 11], [9, 10, 12]]
schedule_sets = []

for schedule in schedules:
    schedule_sets.append(set(schedule))

largest_overlap = 0
for first_person in range(len(schedule_sets)):
    for second_person in range(first_person + 1, len(schedule_sets)):
        shared_times = schedule_sets[first_person] & schedule_sets[second_person]
        overlap_size = len(shared_times)
        if overlap_size > largest_overlap:
            largest_overlap = overlap_size

assert largest_overlap == 2
```

There are O(g²) comparisons for g groups. Budget for the cost of each intersection too.

## 4. Treat a whole group as one entry

If the same pair signs up with the names in different orders, count it as the same team. A `frozenset` can be a key or an element of another set. Its identity depends on which members it contains.

```python
registered_teams = {frozenset(["Ana", "Bo"])}
registered_teams.add(frozenset(["Bo", "Ana"]))
assert len(registered_teams) == 1
```

## When to Use This

Use a set for membership, distinct counts, and comparing collections. Use a seen set while processing a stream. Use an intersection when every retained item must appear in both groups, or every group as you add more lists.

## Worked Examples

### Find what still needs to be packed

For a trip requiring a tent, map, and lamp, suppose the tent and lamp are already aboard. Start with the required checklist and cross out whatever you have. The map remains. It takes one membership check per required item when both inventories are sets.

### Dry Runs Before Practice

- Trace the bouncer's record on `["Bo", "Cy", "Bo"]` just before the second Bo arrives.
- Write the difference in each direction for required `{"tent", "map"}` and packed `{"tent", "lamp"}`.
- For three schedules, label all pairs you compare when looking for the largest overlap.

## Quick Reference

A seen set checks for repeats. Use intersection for common entries, union for either side, and difference to remove the right-hand checklist from the left-hand one.
