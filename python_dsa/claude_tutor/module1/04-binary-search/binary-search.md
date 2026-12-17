# Binary Search

## The Core Idea

Look up a page number in an ordered binder. Open near the middle. If you land below the page you want, put the whole left side aside. After each check, the only pages that could still contain your answer are between the two markers you have left.

## 1. Search for an exact value

Use two markers for the first and last indices that could still hold the target. If you land on the target, stop. Otherwise move the appropriate marker past the page you just checked. If the markers cross, every candidate is ruled out.

```python
def find_page(sorted_pages, wanted_page):
    first_candidate = 0
    last_candidate = len(sorted_pages) - 1

    while first_candidate <= last_candidate:
        middle = (first_candidate + last_candidate) // 2
        page_at_middle = sorted_pages[middle]

        if page_at_middle == wanted_page:
            return middle
        if page_at_middle < wanted_page:
            first_candidate = middle + 1
        else:
            last_candidate = middle - 1

    return -1


assert find_page([3, 6, 8, 12, 15], 12) == 3
assert find_page([3, 6, 8, 12, 15], 10) == -1
assert find_page([], 10) == -1
```

| Target | Candidates before check | Page opened | Decision |
| --- | --- | --- | --- |
| 12 | Indices 0–4 | 8 at 2 | Keep indices 3–4 |
| 12 | Indices 3–4 | 12 at 3 | Found |
| 10 | Indices 0–4 | 8 at 2 | Keep indices 3–4 |
| 10 | Indices 3–4 | 12 at 3 | Markers cross. No match |

When the markers meet, one page still deserves a look. Moving a marker past the middle on a failed check guarantees progress even with one or two candidates left. An exact search can return any matching index when values repeat.

## 2. Use insertion points to handle duplicates

Imagine sliding a new card with the number 4 into a sorted stack. You can put it before all existing 4s or after all existing 4s. Those two gaps give the first position of a 4 and one past the last 4, so subtract the positions to count the copies.

```python
from bisect import bisect_left, bisect_right

pages = [2, 4, 4, 4, 7, 9]
before_fours = bisect_left(pages, 4)
after_fours = bisect_right(pages, 4)
assert before_fours == 1
assert after_fours == 4
assert after_fours - before_fours == 3

first_in_range = bisect_left(pages, 4)
first_after_range = bisect_right(pages, 7)
assert first_after_range - first_in_range == 4
```

| Question | Boundary |
| --- | --- |
| Where can I insert before any equal values? | `bisect_left(values, target)` |
| Where can I insert after any equal values? | `bisect_right(values, target)` |
| What is the first value at least the target? | Check the index from `bisect_left` is below `len(values)` |
| What is the last value at most the target? | Subtract 1 from `bisect_right` and check the index is at least 0 |

An insertion point can be at either end, including just past the list. For closed range counting, assume the lower endpoint is at most the upper endpoint, or return 0 for an empty interval before subtracting.

## 3. Look on both sides of the insertion gap

If the exact shelf height you need falls between two shelves, only the shelf directly below and the shelf directly above are candidates for the closest height. The insertion point tells you where to look.

```python
from bisect import bisect_left


def closest_shelf(sorted_heights, wanted_height):
    # The list contains at least one shelf. Ties favor the shorter one.
    first_tall_enough = bisect_left(sorted_heights, wanted_height)

    if first_tall_enough == 0:
        return sorted_heights[0]
    if first_tall_enough == len(sorted_heights):
        return sorted_heights[-1]

    shorter = sorted_heights[first_tall_enough - 1]
    taller = sorted_heights[first_tall_enough]
    gap_below = wanted_height - shorter
    gap_above = taller - wanted_height

    if gap_below <= gap_above:
        return shorter
    return taller


assert closest_shelf([4, 7, 12], 9) == 7
assert closest_shelf([4, 8], 6) == 4
```

## When to Use This

Use binary search when ordered data lets one check eliminate a whole side. It takes O(log n) time and O(1) extra space on a sorted list. If data starts unsorted and you have many queries, sort once in O(n log n), then search each time. Inserting into the middle of a list still shifts entries and can take O(n) even when finding the spot was logarithmic.

## Worked Examples

### Count cards with a duplicate label

To count the 4s in `[1, 4, 4, 9]`, put the first marker at index 1, before the first 4. Put the second at index 3, before the 9. Their distance is 2. Each marker search halves the remaining slots, so the query is O(log n).

### Dry Runs Before Practice

- Search `[8, 12]` for 12 by hand. Which candidate is left when the markers meet?
- Put both insertion markers for 5 in `[1, 3, 5, 5, 8]`. Find the first and last match using those gaps.
- Find the two closest candidates to 6 in `[2, 4, 8, 11]`. Which tie rule would your problem use?

## Quick Reference

An exact search discards the checked midpoint on a miss. `bisect_left` puts a divider before ties and `bisect_right` puts one after them.
