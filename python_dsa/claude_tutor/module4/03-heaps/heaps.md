# Heaps

> **Module 4 · Topic 3**
>
> Prerequisites. Lists, sorting, tuples, stacks, and queues.

## The Core Idea

At a repair desk, jobs arrive throughout the day. You need to pull the most urgent available job each time a worker is ready. A heap keeps the entry that comes first by priority within easy reach, even as new entries arrive.

## 1. Read the front of a priority line

A min-heap keeps the smallest entry at the front. Its backing list can look jumbled because it only needs every parent to come before its children in priority. Repeatedly removing the front produces entries in sorted order.

```python
from heapq import heapify, heappop, heappush

waiting_priorities = [7, 2, 5, 9]
heapify(waiting_priorities)

assert waiting_priorities[0] == 2
assert heappop(waiting_priorities) == 2
heappush(waiting_priorities, 1)
assert heappop(waiting_priorities) == 1
assert waiting_priorities[0] == 5
```

| Job | Heap operation | Cost |
| --- | --- | --- |
| Build from a list | `heapify(entries)` | O(n) |
| Check the front | `entries[0]` when nonempty | O(1) |
| Add an entry | `heappush(entries, entry)` | O(log n) |
| Remove the first entry | `heappop(entries)` when nonempty | O(log n) |

For k smallest values, heapify a copy and remove k entries. For the largest entry in Python 3.12, store negative priorities. Score 9 becomes −9, which comes ahead of −5. When you remove a score, flip the sign back.

### Use a second label when priorities tie

If the same urgency applies to two jobs, give the earlier ticket number precedence. A tuple compares urgency first, then ticket number, then any remaining fields. Use a unique ticket number so the heap never needs to compare the job objects themselves.

```python
from heapq import heappop, heappush

jobs = []
heappush(jobs, (2, 0, "Replace cable"))
heappush(jobs, (1, 1, "Restore printer"))
heappush(jobs, (1, 2, "Repair scanner"))

urgency, ticket, task = heappop(jobs)
assert task == "Restore printer"
```

## 2. Keep the winners and make the cutoff easy to see

Imagine a leaderboard with two slots. When a new score arrives, the lower of the two current winners is the one at risk. If the new score beats that cutoff, remove the cutoff score and let the newcomer take its place. A min-heap puts that cutoff at the front.

```python
from heapq import heappop, heappush


def top_scores(scores, award_slots):
    if award_slots <= 0:
        return []

    winners = []
    for score in scores:
        if len(winners) < award_slots:
            heappush(winners, score)
        elif score > winners[0]:
            heappop(winners)
            heappush(winners, score)

    return sorted(winners, reverse=True)


assert top_scores([6, 3, 8, 5, 7], 2) == [8, 7]
```

The two winners begin at 6 and 3. An 8 replaces 3, a 5 leaves the cutoff of 6 alone, and a 7 replaces 6. For k ≥ 2, keeping at most k winners uses O(n log k) time and O(k) space. The final sort reports the winners in descending order. If you only need the kth largest and at least k scores exist, the cutoff answers directly.

## 3. Merge sorted lists by looking at the first unread entry

A clerk is combining three already sorted piles of forms. Only the front form of each pile is eligible. Remove the earliest of those and bring the next form from its pile to the front of the comparison. Store each candidate with the information you need to find its successor.

```python
from heapq import heappop, heappush


def merge_sorted_piles(piles):
    first_unread = []
    for pile_number, pile in enumerate(piles):
        if pile:
            heappush(first_unread, (pile[0], pile_number, 0))

    merged = []
    while first_unread:
        value, pile_number, position = heappop(first_unread)
        merged.append(value)

        next_position = position + 1
        pile = piles[pile_number]
        if next_position < len(pile):
            next_value = pile[next_position]
            heappush(first_unread, (next_value, pile_number, next_position))

    return merged


assert merge_sorted_piles([[1, 7], [], [2, 4], [3]]) == [1, 2, 3, 4, 7]
```

The first candidates are 1, 2, and 3. After 1 leaves, 7 replaces it as the candidate from that pile. For N entries and k piles this uses O(k + N log(k + 1)) time and O(k) extra heap space besides the output.

## 4. Run a simulation one decision at a time

When two crates are combined, you pay their total weight. That combined crate goes back into the pool and may be charged again. Combining the two lightest first lets the weights that may participate earliest and most often be the smallest. For weights 2, 3, and 7, first combine 2 and 3 for 5, then combine 5 and 7 for 12. Total cost is 17. Combining 3 and 7 first would cost 10 + 12 = 22.

For a service desk, put **only the jobs that have arrived** into the heap. When the worker is free, pick according to the desk's priority rule. If nobody is waiting, advance the clock to the next arrival. An earlier priority cannot matter until its job arrives.

## When to Use This

Use a heap when the candidates keep changing but each decision asks for the current minimum or maximum. Sort when you need the full order of a fixed batch. A sorted list lets you read its smallest entry cheaply, but maintaining its order after inserting in the middle can require O(n) shifts.

## Worked Examples

### Choose the two shortest jobs

On job lengths `[8, 3, 6]`, build a min-heap. The first removal gives 3. The new front gives 6, which is the second shortest job. Building costs O(n), and the two removals each cost O(log n).

### Dry Runs Before Practice

- For a top-two leaderboard, write the cutoff after each score in `[4, 1, 9, 4, 6]`.
- Merge `[1, 6]` and `[3, 4]`. After taking 1, which two candidates are eligible?
- If priority ties follow arrival order, which tuple field decides between equally urgent jobs?

## Quick Reference

Use a heap to keep the next priority within reach. In a top-k heap, keep the weakest winner at the front. In a merge, keep one unread entry per input pile.
