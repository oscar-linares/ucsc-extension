# Advanced Binary Search

> **Module 5 · Concept 1**
>
> Prerequisites. [Binary search](../../module1/04-binary-search/binary-search.md) and [heaps](../../module4/03-heaps/heaps.md).

## The Core Idea

When you book a venue, you can ask for the smallest room that seats everyone. A room that is too small rules out every smaller room. A room that works gives you a backup while you look for something smaller. Binary search works whenever one test rules out a whole side of the remaining choices.

## 1. Count values between two dividers

Imagine inserting paper dividers into a sorted file. Put the first divider before the first label of at least 3 and the second after the last label of at most 5. The number of cards between them is the distance between the dividers.

```python
from bisect import bisect_left, bisect_right


def count_labels_between(sorted_labels, smallest_label, largest_label):
    if smallest_label > largest_label:
        return 0

    first_included = bisect_left(sorted_labels, smallest_label)
    first_after_range = bisect_right(sorted_labels, largest_label)
    return first_after_range - first_included


assert count_labels_between([1, 3, 3, 5, 9], 3, 5) == 3
```

The divider indices are 1 and 4. Both copies of 3 and the 5 are inside. A query costs O(log n). For repeated queries on unsorted data, sort once in O(n log n).

## 2. Start at the right shelf of the dictionary

Words that start with the same letters sit together in alphabetical order. Look up where the prefix itself would go, then check the word you land on. For the kth match, move k − 1 places forward and check that you are still on the same shelf.

```python
from bisect import bisect_left


def word_with_prefix(sorted_words, prefix, match_number):
    # Match numbers start at 1.
    if match_number < 1:
        return -1

    first_candidate = bisect_left(sorted_words, prefix)
    candidate_index = first_candidate + match_number - 1

    if candidate_index >= len(sorted_words):
        return -1
    if not sorted_words[candidate_index].startswith(prefix):
        return -1
    return candidate_index


words = ["ant", "book", "boot", "box", "cat"]
assert word_with_prefix(words, "boo", 1) == 1
assert word_with_prefix(words, "boo", 2) == 2
assert word_with_prefix(words, "boo", 3) == -1
```

`"boo"` would go before `"book"`. The third candidate is `"box"`, which fails the prefix check. Cost is O(log n) word comparisons plus one prefix check. Comparing words can take time proportional to the matched characters.

## 3. Search for the first feasible answer

A carpenter is building a display with one block on the first tier, two on the second, and so on. How many tiers are needed to hold at least 8 blocks? Three tiers hold 6, so fewer tiers also fail. Five tiers hold 15, so five is a backup. Try four between them. It holds 10, and there is no room to try another tier count between 3 and 4.

Search can find the boundary where failures give way to successes. If the question were “Does this hold exactly 8?”, a “no” could come from either side. Write the question you can test first, then explain why increasing a feasible candidate keeps it feasible.

```python
def first_feasible(is_possible, known_failure, known_success):
    while known_success - known_failure > 1:
        trial = (known_failure + known_success) // 2

        if is_possible(trial):
            known_success = trial
        else:
            known_failure = trial

    return known_success


def holds_eight_blocks(tier_count):
    total_blocks = tier_count * (tier_count + 1) // 2
    return total_blocks >= 8


assert first_feasible(holds_eight_blocks, 0, 8) == 4
```

Start with one endpoint you can prove fails and one you can prove works. You can use a sentinel just below the legal range as a known failure because this version tests only interior candidates. If even the largest legal answer can fail, handle that case before searching.

Another valid convention starts with a range that **includes** the answer. Keep the tested candidate as the upper endpoint if it works. Otherwise start one past it, since the trial failed. Stop when the two endpoints meet.

```python
def first_feasible_in_range(is_possible, first_candidate, last_candidate):
    # The last candidate is feasible.
    while first_candidate < last_candidate:
        trial = (first_candidate + last_candidate) // 2
        if is_possible(trial):
            last_candidate = trial
        else:
            first_candidate = trial + 1

    return first_candidate


def seats_the_group(seat_count):
    return seat_count >= 8


assert first_feasible_in_range(seats_the_group, 1, 20) == 8
```

## 4. Build the yes/no check around what you would do by hand

### Add independent costs

Suppose you scan several folders of paperwork. Each hour you work on one folder at a fixed speed. A folder with 7 pages at 3 pages an hour needs 3 hours. Its partial last hour still belongs to that folder. Add up the hours, then decide whether the deadline holds. A faster scanner cannot add hours.

```python
def can_scan_by_deadline(folder_sizes, pages_per_hour, hours_available):
    hours_needed = 0

    for pages in folder_sizes:
        full_hours, pages_left = divmod(pages, pages_per_hour)
        hours_needed += full_hours
        if pages_left > 0:
            hours_needed += 1

    return hours_needed <= hours_available


assert can_scan_by_deadline([7, 4, 2], 3, 6)
assert not can_scan_by_deadline([7, 4, 2], 2, 6)
```

Each check is O(n). For positive folder sizes, the largest folder size makes every folder take at most one hour. That gives a feasible upper bound if there are at least as many hours as folders.

### Fill contiguous groups

You are packing books in shelf order and each box has the same weight limit. Pack the current box as far as it can go. Start the next box only when the next book would push the current box past its limit. Ending any box earlier leaves at least as much work for the remaining boxes. A larger limit lets you keep any packing that already fits.

```python
def can_pack_in_boxes(book_weights, weight_limit, box_limit):
    # The stack has positive weights and at least one book.
    boxes_used = 1
    weight_in_box = 0

    for book_weight in book_weights:
        if book_weight > weight_limit:
            return False

        if weight_in_box + book_weight > weight_limit:
            boxes_used += 1
            weight_in_box = 0
        weight_in_box += book_weight

    return boxes_used <= box_limit


assert can_pack_in_boxes([3, 2, 4], 5, 2)
assert not can_pack_in_boxes([3, 2, 4], 4, 2)
```

### Simulate whichever station frees up first

Jobs are assigned in a fixed order at identical stations. Give each job to the station that will free up first. If the first two jobs finish at times 2 and 4, the next job can start at time 2. Keep station finish times in a min-heap so the next free time is easy to find.

```python
from heapq import heapify, heappop, heappush


def can_finish_jobs(durations, station_count, deadline):
    next_free_times = [0] * station_count
    heapify(next_free_times)

    for duration in durations:
        next_free_time = heappop(next_free_times)
        finish_time = next_free_time + duration
        if finish_time > deadline:
            return False
        heappush(next_free_times, finish_time)

    return True


assert can_finish_jobs([2, 4, 3], 2, 5)
assert not can_finish_jobs([2, 4, 3], 1, 5)
```

With positive station count K and n jobs, one check takes O(K + n log(K + 1)) time. Adding a station can only move job starts earlier or leave them at the same time under this fixed-order rule. One station per job gives a feasible upper bound when every job fits the deadline by itself.

## When to Use This

Look for the first or last position that satisfies an ordered condition, or the smallest capacity, speed, or resource count that passes a check. Prove the direction of feasibility before writing the loop. Multiply the cost of one check by the logarithm of the number of candidate answers, then add any one-time setup.

## Worked Examples

### Find the second entry with a prefix

In `["bar", "bark", "barn", "bat"]`, the prefix `"bar"` points to index 0. The second candidate is index 1, `"bark"`. It still starts with `"bar"`, so return index 1 after one boundary search and one prefix check.

### Dry Runs Before Practice

- On `[2, 2, 5, 8]`, place both dividers for the range [2, 2] and count the cards between them.
- For 8 blocks, trace the trials between known failure 0 and known success 8. After each trial, point to the half you can discard.
- With jobs 2, 4, and 3 and two stations, write the station finish times after each assignment. Which job sets the deadline?

## Quick Reference

For range counts, place both dividers. For a prefix, check the candidate at the insertion gap plus the requested offset. For the smallest feasible answer, prove that larger candidates keep working.
