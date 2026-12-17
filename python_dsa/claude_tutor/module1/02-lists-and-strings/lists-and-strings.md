# Lists and Strings

> **Module 1 — Topic 2**
> Prerequisites: Complexity Analysis (Big-O, O(n)/O(n²) recognition)

---

## 1. Lists — The Foundation

A Python list is an ordered, mutable, dynamically-typed sequence. It is the workhorse data structure in both data science and competitive programming.

### Creation

```python
# Literal
nums = [1, 2, 3, 4, 5]

# From another iterable
nums = list(range(10))        # [0, 1, 2, ..., 9]
chars = list("hello")         # ['h', 'e', 'l', 'l', 'o']

# List comprehension (see §2)
squares = [x**2 for x in range(5)]   # [0, 1, 4, 9, 16]
```

### Indexing

```python
lst = [10, 20, 30, 40, 50]
lst[0]   # 10  — first element
lst[-1]  # 50  — last element
lst[-2]  # 40  — second-to-last
```

Both `lst[0]` and `lst[-1]` are **O(1)** — lists store elements in contiguous memory, so any index is a direct offset calculation.

### Slicing

Slicing produces a **new list** (a shallow copy of the selected range). The original is never modified.

```python
lst = [1, 2, 3, 4, 5]

lst[1:4]     # [2, 3, 4]   — indices 1, 2, 3 (up to but NOT including 4)
lst[:3]      # [1, 2, 3]   — from start to index 2
lst[2:]      # [3, 4, 5]   — from index 2 to end
lst[::2]     # [1, 3, 5]   — every second element
lst[::-1]    # [5, 4, 3, 2, 1]  — reversed copy
```

**Slice cost**: O(k) where k is the number of elements copied.

### Common Mutations

| Operation | Syntax | Time | Notes |
|---|---|---|---|
| Append to end | `lst.append(x)` | **O(1)** amortized | The fast way to grow a list |
| Remove last | `lst.pop()` | **O(1)** | Returns the removed element |
| Remove at index | `lst.pop(i)` | **O(n)** | Everything after i shifts left |
| Insert at index | `lst.insert(i, x)` | **O(n)** | Everything from i shifts right |
| Remove by value | `lst.remove(x)` | **O(n)** | Removes first occurrence; raises ValueError if missing |
| Reverse in place | `lst.reverse()` | **O(n)** | Modifies the list; does NOT return a new one |
| Sort in place | `lst.sort()` | **O(n log n)** | Modifies the list; `sorted(lst)` returns a new one |

### Searching

| Operation | Syntax | Time | Notes |
|---|---|---|---|
| Find index of value | `lst.index(x)` | **O(n)** | Raises ValueError if not found |
| Count occurrences | `lst.count(x)` | **O(n)** | Full scan every time |
| Membership test | `x in lst` | **O(n)** | Linear scan |

**Key takeaway**: all search operations on a plain list are O(n). If you need fast lookups, use a set or dict.

---

## 2. List Comprehensions

Think of building a new pile by making one decision for each item in the old pile. A comprehension puts that decision on one line. In the examples below, read it in this order: take the next number, check any condition, and put the resulting value in the new list.

### Basic form

```python
nums = [1, 2, 3, 4, 5]
doubled = [x * 2 for x in nums]       # [2, 4, 6, 8, 10]
```

### With a condition (filter)

```python
positives = [x for x in nums if x > 0]
evens = [x for x in range(10) if x % 2 == 0]   # [0, 2, 4, 6, 8]
```

### Nested — the RIGHT way to make a 2D list

```python
# CORRECT — each row is an independent list object
grid = [[0] * cols for _ in range(rows)]

# WRONG — all rows are the SAME object
grid = [[0] * cols] * rows   # ← dangerous: shared references!
```

**Why `[[0]*cols]*rows` is wrong:**

```python
bad_grid = [[0] * 3] * 3
bad_grid[0][0] = 99
print(bad_grid)
# [[99, 0, 0], [99, 0, 0], [99, 0, 0]]  ← ALL rows changed!
```

`*rows` copies the reference to the inner list, not the list itself. All three "rows" point to the same object in memory. Changing one changes all.

With a comprehension, `[0] * cols` is executed fresh for each iteration, creating three independent list objects.

---

## 3. 2D Lists

### Creation and Access

```python
m, n = 3, 4
grid = [[0] * n for _ in range(m)]  # 3 rows, 4 columns

grid[0][0] = 1     # top-left
grid[2][3] = 9     # bottom-right
grid[row][col]     # general access — row index first, column index second
```

### Iteration

```python
for row in range(m):
    for col in range(n):
        print(grid[row][col])
```

### The "Expand Intervals to Flat Array" Pattern

This is a fundamental competitive programming pattern. You're given data as intervals `(start, length, value)` and need to answer queries about individual positions.

**The idea**: don't store intervals — materialize them into a flat array.

```python
# Given: segments = [(0, 3, 'A'), (3, 2, 'B'), (5, 1, 'C')]
# Meaning: positions 0-2 → 'A', positions 3-4 → 'B', position 5 → 'C'

SIZE = 6
result = [None] * SIZE

curr = 0
for length, value in [(3, 'A'), (2, 'B'), (1, 'C')]:
    result[curr : curr + length] = [value] * length
    curr += length

# result = ['A', 'A', 'A', 'B', 'B', 'C']
```

Once you have a flat array, answering "what is the value at position i?" is O(1), and scanning for maximums, differences, or thresholds is a simple O(n) loop.

**Real USACO application — Speeding (Dec 2015):**
- Speed limits are given as consecutive intervals totaling 100 miles.
- Bessie's actual speed is also given as consecutive intervals.
- Expand both to flat arrays of length 100, then scan for `max(actual[i] - limit[i])`.

```python
def max_overspeed(speed_segments, actual_segments):
    limit = [0] * 100
    actual = [0] * 100

    curr = 0
    for length, speed in speed_segments:
        limit[curr : curr + length] = [speed] * length
        curr += length

    curr = 0
    for length, speed in actual_segments:
        actual[curr : curr + length] = [speed] * length
        curr += length

    max_over = 0
    for i in range(100):
        diff = actual[i] - limit[i]
        if diff > max_over:
            max_over = diff

    return max_over
```

**Trace** on `speed_segments=[(40,75),(60,35)]`, `actual_segments=[(60,40),(20,85),(20,10)]`:

| Miles | Speed Limit | Actual | Diff |
|---|---|---|---|
| 0–39 | 75 | 40 | -35 |
| 40–59 | 35 | 40 | +5 |
| 60–79 | 35 | 85 | **+50** |
| 80–99 | 35 | 10 | -25 |

Answer: **50**.

---

## 4. Strings — Key Differences from Lists

Strings look like lists of characters, but there is one critical difference: **strings are immutable**.

### Immutability

```python
s = "hello"
s[0] = 'H'   # TypeError: 'str' object does not support item assignment
```

You cannot change a string in place. Any "modification" creates a new string object.

### Iteration and Slicing

These work identically to lists:

```python
s = "hello"
for ch in s:          # iterate character by character
    print(ch)

s[1:4]    # 'ell'
s[::-1]   # 'olleh' — reversed string
```

### Key String Methods

| Method | Example | Result | Notes |
|---|---|---|---|
| `.split(sep)` | `"a,b,c".split(",")` | `['a','b','c']` | No arg → splits on any whitespace, strips extras |
| `" ".join(lst)` | `" ".join(["a","b"])` | `"a b"` | Join elements with separator |
| `.strip()` | `"  hi  ".strip()` | `"hi"` | Removes leading/trailing whitespace |
| `.replace(old, new)` | `"aabbaa".replace("aa","X")` | `"XbbX"` | Replaces ALL occurrences |
| `.find(sub)` | `"hello".find("ll")` | `2` | Returns index or -1 if not found |
| `.startswith(p)` | `"hello".startswith("he")` | `True` | |
| `.endswith(s)` | `"hello".endswith("lo")` | `True` | |
| `.upper()` | `"hi".upper()` | `"HI"` | Returns new string |
| `.lower()` | `"HI".lower()` | `"hi"` | Returns new string |

### Building Strings Efficiently

**Wrong — O(n²):**

```python
result = ""
for ch in chars:
    result += ch   # creates a brand-new string each time!
```

Every `+=` on a string allocates a new string of length `len(result) + 1` and copies all existing characters into it. Over n iterations, total work is `1 + 2 + 3 + ... + n = O(n²)`.

**Correct — O(n):**

```python
parts = []
for ch in chars:
    parts.append(ch)   # O(1) each
result = "".join(parts)  # one allocation at the end
```

Append to a list (O(1) amortized each), then join once at the end (one allocation, O(n) copy). Total: **O(n)**.

---

## 5. Tuples

Tuples are **immutable sequences**. They behave like lists for reading, but cannot be modified after creation.

```python
point = (3, 7)
point[0]       # 3
point[0] = 9   # TypeError — immutable
```

### Tuple Unpacking

```python
x, y = (3, 7)      # x = 3, y = 7
a, b, c = (1, 2, 3)

# Swap two variables elegantly
a, b = b, a
```

### Use as Dictionary Keys

Lists are mutable, so Python cannot hash them. Tuples are immutable and hashable:

```python
visited = {}
visited[(0, 0)] = True      # OK — tuple as key
visited[[0, 0]] = True      # TypeError — list as key
```

This is essential for grid problems: you'll frequently use `(row, col)` tuples as keys in visited dictionaries.

### Paired Values Pattern

In competitive programming, it's common to pair a value with its index or ID so you can sort by value while keeping track of origin:

```python
# Pair up (value, index) to remember where each element came from
indexed = [(val, i) for i, val in enumerate(nums)]
```

---

## 6. Worked Examples

---

### Example 1 — Level 1: Reverse Words in a Sentence

**Problem**: Given a string sentence, return a new string with the words in reversed order.

**Thinking:** Imagine writing each word on a card. Lay the cards down in reverse order, then read them back with a space between each pair of cards. The letters on each card stay in their original order.

```
"the quick fox"  →  "fox quick the"
"hello"          →  "hello"
```

**Step-by-step trace** on `"the quick fox"`:

1. `words = "the quick fox".split()`  → `['the', 'quick', 'fox']`
2. `words[::-1]` → `['fox', 'quick', 'the']`
3. `' '.join(['fox', 'quick', 'the'])` → `"fox quick the"`

**Code**:

```python
def reverse_words(sentence: str) -> str:
    words = sentence.split()
    return ' '.join(words[::-1])
```

**Complexity**: O(n) — split, reverse (slice), and join are all O(n) where n is the length of the sentence.

---

### Example 2 — Level 2: Remove Consecutive Duplicates

**Problem**: Given a list, remove consecutive duplicate elements.

```
[1, 1, 2, 3, 3, 3, 2]  →  [1, 2, 3, 2]
[]                       →  []
[5]                      →  [5]
```

**Approach**: Keep the first number from each run. Ask whether the current number matches the last one you kept. In the trace below, the last 2 starts a new run because the last number you kept was 3.

**Step-by-step trace** on `[1, 1, 2, 3, 3, 3, 2]`:

| Element | result so far | Action |
|---|---|---|
| 1 | `[]` | result is empty → append → `[1]` |
| 1 | `[1]` | == last element (1) → skip |
| 2 | `[1]` | != last (1) → append → `[1, 2]` |
| 3 | `[1, 2]` | != last (2) → append → `[1, 2, 3]` |
| 3 | `[1, 2, 3]` | == last (3) → skip |
| 3 | `[1, 2, 3]` | == last (3) → skip |
| 2 | `[1, 2, 3]` | != last (3) → append → `[1, 2, 3, 2]` |

**Code**:

```python
def remove_consecutive_duplicates(lst: list) -> list:
    result = []
    for x in lst:
        if not result or result[-1] != x:
            result.append(x)
    return result
```

**Edge case**: `not result` handles an empty list — `result[-1]` would raise IndexError on an empty list.

**Complexity**: O(n) — single pass through the input.

---

### Example 3 — Level 3: Expand Interval Data to a Flat Array

**Problem**: You have N consecutive road segments described by `(length, speed_limit)` tuples. Bessie's actual speed is also described by M consecutive segments `(length, actual_speed)`. Both cover exactly 100 miles. Find the maximum amount Bessie exceeded the speed limit at any mile.

This is adapted from **USACO Speeding (December 2015 Bronze)**.

**Approach**: Imagine putting the speed-limit log and the actual-speed log side by side. Their entries cover different stretches, so first give each mile a row in both logs. Then compare the two speeds on the same mile and keep the largest excess.

```python
def max_overspeed(speed_segments: list[tuple], actual_segments: list[tuple]) -> int:
    limit = [0] * 100
    actual = [0] * 100

    # Expand speed limit intervals
    curr = 0
    for length, speed in speed_segments:
        limit[curr : curr + length] = [speed] * length
        curr += length

    # Expand actual speed intervals
    curr = 0
    for length, speed in actual_segments:
        actual[curr : curr + length] = [speed] * length
        curr += length

    # Scan for maximum overspeed
    max_over = 0
    for i in range(100):
        diff = actual[i] - limit[i]
        if diff > max_over:
            max_over = diff

    return max_over
```

**Trace** on `speed_segments=[(40,75),(60,35)]`, `actual_segments=[(60,40),(20,85),(20,10)]`:

After expansion:
- `limit[0:40]   = 75` (miles 0–39)
- `limit[40:100] = 35` (miles 40–99)
- `actual[0:60]  = 40` (miles 0–59)
- `actual[60:80] = 85` (miles 60–79)
- `actual[80:100]= 10` (miles 80–99)

Scan for `actual[i] - limit[i]`:
- Miles 0–39: `40 - 75 = -35` → no overspeed
- Miles 40–59: `40 - 35 = +5` → max_over = 5
- Miles 60–79: `85 - 35 = +50` → **max_over = 50**
- Miles 80–99: `10 - 35 = -25` → no change

**Answer: 50**

**Complexity**: O(N + M + 100) = O(N + M). Since the total road is always 100 miles, this is effectively O(N + M).

---

## Quick Reference Card

### List operations

```python
lst.append(x)          # add to end — O(1)
lst.pop()              # remove last — O(1)
lst.pop(i)             # remove at index i — O(n)
lst[a:b]               # slice [a, b) — O(k)
lst[::-1]              # reversed copy — O(n)
x in lst               # membership — O(n)
```

### String operations

```python
s.split()              # split on whitespace → list
" ".join(lst)          # join list → string
s.strip()              # remove leading/trailing whitespace
s.replace(old, new)    # replace all occurrences
s.find(sub)            # index of sub, or -1
s.upper() / s.lower()  # case conversion
```

### Patterns to memorize

```python
# Reverse a list or string
lst[::-1]
s[::-1]

# Build a 2D grid safely
grid = [[0] * cols for _ in range(rows)]

# Build a string efficiently
parts = []
# ... parts.append(...) in a loop ...
result = "".join(parts)

# Expand intervals to flat array
arr = [0] * TOTAL_SIZE
curr = 0
for length, value in intervals:
    arr[curr : curr + length] = [value] * length
    curr += length

# Map character to index (for frequency counting)
freq = [0] * 26
for ch in s:
    freq[ord(ch) - ord('a')] += 1
```
