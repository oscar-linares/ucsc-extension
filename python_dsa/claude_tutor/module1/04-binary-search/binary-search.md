# Binary Search

## 1. The Core Idea

**Linear search** scans every element from left to right until it finds the target — O(n).

**Binary search** requires one precondition: the input must be **sorted** (or must have a sorted *property*). In exchange, it eliminates half the remaining elements with every single comparison.

> "Am I looking left of the middle, or right of the middle?"

Result: **O(log n)** — the search space halves each step.

---

### Concrete trace — found

Searching for **7** in `[1, 3, 5, 7, 9, 11, 13]`:

```
[1, 3, 5, 7, 9, 11, 13]
         ^
        mid = 7  →  found at index 3!
```

One comparison to find it in a 7-element list.

---

### Concrete trace — not found

Searching for **6** in `[1, 3, 5, 7, 9, 11, 13]`:

```
Step 1: [1, 3, 5, 7, 9, 11, 13]   mid = 7,  6 < 7  → search LEFT half
Step 2: [1, 3, 5]                  mid = 3,  6 > 3  → search RIGHT half
Step 3: [5]                        mid = 5,  6 > 5  → search right → empty → NOT FOUND
```

Three comparisons on a 7-element list, versus up to 7 for linear search.

---

## 2. The Template — Manual Binary Search

```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid       # found
        elif arr[mid] < target:
            lo = mid + 1     # target in right half
        else:
            hi = mid - 1     # target in left half
    return -1                # not found
```

**Line-by-line explanation:**

| Line | What it does |
|---|---|
| `lo, hi = 0, len(arr) - 1` | The current search boundaries, **inclusive** on both ends |
| `while lo <= hi` | Loop while there is at least one element left to examine |
| `mid = (lo + hi) // 2` | Pick the midpoint (integer division rounds down) |
| `arr[mid] == target` | Exact hit — return the index immediately |
| `lo = mid + 1` | `arr[mid]` is too small; exclude it, search the right half |
| `hi = mid - 1` | `arr[mid]` is too large; exclude it, search the left half |
| `return -1` | `lo > hi` means the range is empty — target is not in the array |

---

## 3. The Off-by-One Danger

This is where nearly every binary search bug lives. Two classic mistakes:

### Bug 1: Wrong loop condition

```python
# WRONG
while lo < hi:   # misses the case where the answer IS the last remaining element
```

If the target is the only element left, `lo == hi` and this loop exits without checking it. Always use `lo <= hi`.

### Bug 2: Not excluding mid

```python
# WRONG
lo = mid   # infinite loop when lo == hi!
```

If `lo == hi == mid` and `arr[mid] < target`, setting `lo = mid` leaves `lo` unchanged. The loop runs forever. Always write `lo = mid + 1` (and `hi = mid - 1`).

### The golden rule

> Always **exclude** `mid` from the next search range. Use `mid + 1` and `mid - 1`.

---

## 4. The bisect Module

Python ships with a battle-tested binary search in `bisect` — no need to write the template yourself when you just need an index.

```python
import bisect

arr = [1, 3, 5, 7, 9, 11]
bisect.bisect_left(arr, 7)   # → 3  (index of 7, or where it would go)
bisect.bisect_right(arr, 7)  # → 4  (index just after 7)
```

### Number-line diagram

```
arr:  [1,   3,   5,   7,   9,   11]
idx:   0    1    2    3    4     5

                      ↑
           bisect_left(arr, 7) = 3
           "insert 7 HERE to keep sorted"

                           ↑
           bisect_right(arr, 7) = 4
           "insert 7 HERE (after all existing 7s)"
```

### Key properties

| Function | Returns | When target is in arr |
|---|---|---|
| `bisect_left(arr, x)` | Leftmost valid insertion index | Index of the first occurrence |
| `bisect_right(arr, x)` | Rightmost valid insertion index | Index one past the last occurrence |

Both run on a **sorted** array in **O(log n)**.

---

## 5. Counting Elements in a Range

The most common competitive-programming pattern using `bisect`:

```python
import bisect

# How many elements in arr fall in the closed interval [lo, hi]?
count = bisect.bisect_right(arr, hi) - bisect.bisect_left(arr, lo)
```

### Why this works

- `bisect_right(arr, hi)` returns the index of the first element **greater than** `hi` — everything to its left is ≤ hi.
- `bisect_left(arr, lo)` returns the index of the first element **≥** lo — everything to its left is < lo.
- Subtracting gives the count of elements in [lo, hi].

### Worked trace

`arr = [1, 3, 3, 5, 7, 9]`, count elements in **[3, 7]**:

```
arr:  [1,  3,  3,  5,  7,  9]
idx:   0   1   2   3   4   5

bisect_right(arr, 7)  = 5   ← index of first element > 7 (which is 9)
bisect_left(arr, 3)   = 1   ← index of first element >= 3

count = 5 - 1 = 4
elements counted: arr[1..4] = [3, 3, 5, 7]  ✓
```

---

## 6. Finding Boundaries

Two more critical patterns built on `bisect`:

### Find first element ≥ target (lower bound)

```python
idx = bisect.bisect_left(arr, target)
if idx < len(arr):
    first_gte = arr[idx]   # first element >= target
```

Use when: "what is the smallest value that meets or exceeds this threshold?"

### Find last element ≤ target (upper bound)

```python
idx = bisect.bisect_right(arr, target) - 1
if idx >= 0:
    last_lte = arr[idx]    # last element <= target
```

Use when: "what is the largest value that does not exceed this limit?"

---

## 7. Worked Examples

### Example 1 — Level 1: Search for a Value

**Problem:** Return the index of `target` in a sorted list, or -1 if not present.

**Thinking:** Open the sorted list in the middle as you would a numbered binder. If the number you find is too small, all earlier pages can go. Keep the remaining candidates between the two markers, including the last page when the markers meet.

```python
def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

**Trace — target = 7 in [1, 3, 5, 7, 9]:**

```
lo=0, hi=4, mid=2 → arr[2]=5 < 7 → lo=3
lo=3, hi=4, mid=3 → arr[3]=7 == 7 → return 3  ✓
```

**Trace — target = 6 in [1, 3, 5, 7, 9]:**

```
lo=0, hi=4, mid=2 → arr[2]=5 < 6 → lo=3
lo=3, hi=4, mid=3 → arr[3]=7 > 6 → hi=2
lo=3, hi=2 → lo > hi → return -1  ✓
```

---

### Example 2 — Level 2: Count Occurrences

**Problem:** Given a sorted list, count how many times `target` appears.

**Thinking:** Put a divider before the first copy of the number and another after the last copy. The distance between the dividers counts how many copies are on the shelf. If the number is missing, both dividers land in the same gap.

```python
import bisect

def count_occurrences(arr, target):
    return bisect.bisect_right(arr, target) - bisect.bisect_left(arr, target)
```

**Trace — target = 3 in [1, 3, 3, 3, 5]:**

```
bisect_right([1,3,3,3,5], 3) = 4   (index after the last 3)
bisect_left( [1,3,3,3,5], 3) = 1   (index of the first 3)
count = 4 - 1 = 3  ✓
```

---

### Example 3 — Level 3: Range Count Queries

**Problem:** Given a list of hay bale sizes and Q queries (A, B), count bales with size in [A, B].

**Thinking:** Arrange the hay bales by size once. For each request, move the two dividers to enclose the requested sizes. A new request changes the divider positions even though the bale order stays the same.

**Key insight:** sort the bale list **once** upfront in O(n log n), then answer each query in O(log n).

```python
import bisect

def haybale_queries(bales, queries):
    bales_sorted = sorted(bales)
    results = []
    for lo, hi in queries:
        count = bisect.bisect_right(bales_sorted, hi) - bisect.bisect_left(bales_sorted, lo)
        results.append(count)
    return results
```

**Trace — bales = [3, 1, 4, 1, 5, 9], query = (1, 5):**

```
sorted bales: [1, 1, 3, 4, 5, 9]

bisect_right([1,1,3,4,5,9], 5) = 5   (index after the 5)
bisect_left( [1,1,3,4,5,9], 1) = 0   (index of the first 1)
count = 5 - 0 = 5   → elements: [1, 1, 3, 4, 5]  ✓
```

Total complexity: O(n log n) for sorting + O(Q log n) for all queries.

---

## 8. Complexity Summary

| Operation | Time | Space |
|---|---|---|
| Manual binary search | O(log n) | O(1) |
| `bisect_left` / `bisect_right` | O(log n) | O(1) |
| Range count (after sorting) | O(log n) per query | O(n) for sorted copy |
| Sort + Q queries | O(n log n + Q log n) | O(n) |

**Why O(log n)?** Each step halves the search space. Starting from n elements, you need at most log₂(n) halvings to reach 0. For n = 10⁶, that's only about 20 comparisons.

---

## 9. When to Use Binary Search

You should reach for binary search whenever you see:

- A **sorted** array (explicit) and a question about position, count, or nearest value
- A question of the form "how many elements satisfy condition X?" where X has a threshold structure
- The phrase **"for each query"** — this almost always signals "pre-sort once, then bisect per query"
- An O(n) scan per query that you need to bring down to O(log n)
