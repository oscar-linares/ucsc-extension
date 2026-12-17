# Complexity Analysis

## The Core Idea

Imagine inspecting luggage at an airport. Checking each bag once doubles your work when twice as many bags arrive. Comparing every bag with every other bag takes roughly four times as many checks. Complexity analysis helps you estimate that difference before you write the solution.

## 1. Count the work that grows

Time complexity counts how the work grows with input size. Auxiliary space counts how much extra storage you need. A running tally uses the same extra space whether you read 10 or 10,000 entries. A new list with an entry for each input grows with the input.

If you inspect each bag three times, the work grows like `3 * n`, or O(n). If you compare every pair and then count the bags, the pair checks dominate as n grows. That is O(n²). Big-O is an upper bound on growth. It gives you a scale for comparing approaches.

| Growth | Where you see it | Approximate work at n = 1,000 |
| --- | --- | --- |
| O(1) | Fetch one numbered slot | 1 |
| O(log n) | Halve the remaining choices until one is left | 10 |
| O(n) | Read every entry once | 1,000 |
| O(n log n) | Do a logarithmic search for each entry | 10,000 |
| O(n²) | Compare every pair | 500,000 unordered pairs |
| O(2ⁿ) | Try including or leaving out each entry | 2¹⁰⁰⁰ |
| O(n!) | Try every possible ordering | 1,000! |

### Estimate before coding

At n = 100,000, all-pairs work means about five billion checks. Sorting and scanning takes about 1.7 million work units at the scale of n log₂ n. Use these estimates to compare ideas against the time limit. Actual Python times depend on the operations, interpreter, and machine.

| Input size | A starting point for checking feasibility |
| --- | --- |
| Around 10 | Enumerate arrangements if the per-arrangement work is small |
| Around 20 | Enumerate subsets if the per-subset work is small |
| Hundreds | Try all pairs |
| Around 100,000 | Look for sorting plus scanning, or a linear pass |
| Around 1,000,000 | Estimate the cost of a linear pass and the memory required |

## 2. Read loops as jobs to be done

### Inspect each entry once

You want the busiest checkout hour. Keep the best hour's count on a sticky note. Every time you see a larger count, replace the note.

```python
def busiest_hour(customer_counts):
    largest_count = customer_counts[0]  # At least one hour was recorded.

    for count_this_hour in customer_counts:
        if count_this_hour > largest_count:
            largest_count = count_this_hour

    return largest_count


assert busiest_hour([8, 3, 12, 7]) == 12
```

The running record goes 8, 8, 12, 12. Time is O(n), and the record uses O(1) extra space. Any unread hour could be the busiest, so a correct solution on unsorted data needs to inspect every count in the worst case.

### Give every pair one turn

For a doubles event, pair the first player with everyone behind them. Then advance to the second player and pair them with everyone still behind. That rule gives each pairing one turn.

```python
def count_pairs_at_weight_limit(weights, weight_limit):
    pair_count = 0

    for first_player in range(len(weights)):
        for second_player in range(first_player + 1, len(weights)):
            combined_weight = weights[first_player] + weights[second_player]
            if combined_weight <= weight_limit:
                pair_count += 1

    return pair_count


assert count_pairs_at_weight_limit([3, 5, 8], 9) == 1
```

The three pair weights are 8, 11, and 13. There are n × (n − 1) / 2 pairs, so time is O(n²) with O(1) extra space.

### Throw away half at a time

If you have 16 sorted folders and each check halves the search area, the candidate counts go 16, 8, 4, 2, 1. Doubling to 32 folders adds a single halving step. That's O(log n). Doing such a search for each of n requests on a sorted list of length n is O(n log n). Fetching a known index is O(1).

## 3. Try every candidate when the budget allows it

Brute force means checking every candidate directly. Before trying it, count the candidates and estimate how much work you do for each. Candidate size and input size can differ.

Imagine a row of 100 reserved seats. Two groups supply half-open intervals of seat numbers. Put a mark on every claimed seat and count the marks. If both groups claim seat 3, it still has a single mark.

```python
def count_reserved_seats(first_group, second_group):
    reserved = [False] * 100

    for group_start, group_stop in [first_group, second_group]:
        for seat in range(group_start, group_stop):
            reserved[seat] = True

    reserved_count = 0
    for seat_is_reserved in reserved:
        if seat_is_reserved:
            reserved_count += 1

    return reserved_count


assert count_reserved_seats((1, 4), (3, 6)) == 5
```

Seats 1, 2, 3, 4, and 5 are marked. Time and auxiliary space are bounded by the fixed 100 seats. If the seat count were part of the input, both would grow linearly with it.

## When to Use This

Read the largest allowed inputs, count the candidates, and account for what each check does. If two loops run one after the other, add their costs. If each outer iteration runs the inner loop, count all the inner work across the outer iterations.

## Worked Examples

### Inspect lockers before closing

If 20 lockers need one inspection each, expect 20 visits. If each locker must be compared with every other locker, expect 190 pairs. At 40 lockers the first task takes 40 visits and the second takes 780 comparisons. The pair check grows roughly fourfold for a doubled input.

### Dry Runs Before Practice

- Trace the running record for `[-7, -9, -3]` and explain what would go wrong with an initial record of 0.
- List the pairs of four players. Which pairs does the second player generate?
- Two loops each scan n entries and each saves a single tally. Estimate time and extra space.

## Quick Reference

Identify the work unit, count how it grows, and track extra storage separately. A fixed small domain makes direct marking affordable.
