# Sorting

## 1. Two Ways to Sort in Python

Python gives you two built-in tools for sorting:

| Function | What it does | Returns |
|---|---|---|
| `sorted(iterable)` | Creates a **new** sorted list | A new list |
| `list.sort()` | Sorts the list **in place** | `None` |

Both use **Timsort** under the hood — time complexity is **O(n log n)** in all cases.

```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# sorted() — original is unchanged
result = sorted(numbers)
print(result)   # [1, 1, 2, 3, 4, 5, 6, 9]
print(numbers)  # [3, 1, 4, 1, 5, 9, 2, 6]  ← untouched

# .sort() — modifies in place
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]  ← changed
```

**Rule of thumb:** use `sorted()` when you want to keep the original; use `.sort()` when you don't.

### The `None` Trap

`.sort()` returns `None`, not the sorted list. This is one of the most common bugs in Python:

```python
# WRONG — lst is now None
lst = [3, 1, 2]
lst = lst.sort()   # sort() returns None!
print(lst)         # None  ← silent disaster

# CORRECT
lst = [3, 1, 2]
lst.sort()
print(lst)         # [1, 2, 3]

# ALSO CORRECT (if you need a new list)
lst = [3, 1, 2]
sorted_lst = sorted(lst)
```

---

## 2. Reverse Order

Add `reverse=True` to either form:

```python
numbers = [3, 1, 4, 1, 5]

# Descending with sorted()
print(sorted(numbers, reverse=True))   # [5, 4, 3, 1, 1]

# Descending with .sort()
numbers.sort(reverse=True)
print(numbers)                          # [5, 4, 3, 1, 1]
```

This is cleaner and equivalent to sorting ascending then calling `.reverse()`.

---

## 3. The `key=` Parameter

By default, Python sorts using **natural ordering**: numbers go smallest to largest, strings go lexicographic (dictionary order, case-sensitive).

The `key=` parameter lets you control **what each element is compared by**. You pass a function; Python calls that function on each element to get its **sort key**, then sorts by those keys. The original elements are what end up in the result — only the *comparison* uses the key.

```python
words = ["banana", "fig", "apple", "kiwi"]

# Default: lexicographic
sorted(words)                          # ['apple', 'banana', 'fig', 'kiwi']

# By length (shortest first)
sorted(words, key=len)                 # ['fig', 'kiwi', 'apple', 'banana']

# Case-insensitive alphabetical
names = ["Charlie", "alice", "Bob"]
sorted(names, key=str.lower)           # ['alice', 'Bob', 'Charlie']

# By a field inside a tuple
students = [("Alice", 90), ("Bob", 85), ("Charlie", 92)]
sorted(students, key=lambda s: s[1])   # sort by score (index 1)
# [('Bob', 85), ('Alice', 90), ('Charlie', 92)]
```

The key insight: **the elements themselves don't change, only how they're compared**.

---

## 4. Lambda Functions as Sort Keys

A **lambda** is a small, anonymous function you define inline. It's syntactic sugar — every lambda can be written as a `def`, and vice versa.

```python
# These two are identical:
key=lambda x: x[1]

def get_second(x):
    return x[1]
key=get_second
```

Use a lambda when the key function is simple enough to fit on one line and you won't need to reuse it anywhere else.

```python
pairs = [(1, 5), (3, 2), (2, 8), (4, 1)]

# Sort by second element
sorted(pairs, key=lambda x: x[1])
# [(4, 1), (3, 2), (1, 5), (2, 8)]

# Sort by sum of both elements
sorted(pairs, key=lambda x: x[0] + x[1])
# [(3, 2), (4, 1), (1, 5), (2, 8)]  → sums: 5, 3, 9, 5... actually 5,5,9,5
# Let's verify: (1,5)→6, (3,2)→5, (2,8)→10, (4,1)→5
# sorted by sum: (3,2)=5, (4,1)=5, (1,5)=6, (2,8)=10
sorted(pairs, key=lambda x: x[0] + x[1])
# [(3, 2), (4, 1), (1, 5), (2, 8)]

# Sort strings by last character
words = ["apple", "cat", "zebra", "ball"]
sorted(words, key=lambda w: w[-1])
# ['zebra', 'apple', 'ball', 'cat']  → last chars: a, t, a, l... 
# sorted: zebra(a), apple(a), ball(l), cat(t)
```

---

## 5. Multi-key Sorting

**The most important pattern in competitive programming.**

Return a **tuple** from your key function. Python compares tuples element by element, left to right — first element is the primary sort key, second is the tiebreaker, third breaks ties among ties, and so on.

```python
students = [("Alice", 90), ("Bob", 85), ("Charlie", 90), ("Diana", 80)]

# Sort by score ascending, then by name ascending as tiebreaker
sorted(students, key=lambda s: (s[1], s[0]))
# [('Diana', 80), ('Bob', 85), ('Alice', 90), ('Charlie', 90)]
# Alice and Charlie both have 90 → tiebroken alphabetically
```

### The Negation Trick (Ascending / Descending Mix)

Python has no built-in way to sort one key ascending and another descending in a single pass. The solution: **negate numeric fields** to flip their order.

```python
# Sort by score DESCENDING, then by name ASCENDING
sorted(students, key=lambda s: (-s[1], s[0]))
# [('Alice', 90), ('Charlie', 90), ('Bob', 85), ('Diana', 80)]
# -90 < -85 < -80, so highest score sorts first
# Among the 90s: Alice < Charlie alphabetically
```

Why this works: negating a number flips its ordering. `-90 < -85` is true, so when sorting ascending by the negated value, 90 comes before 85.

**Important**: the negation trick only works on numbers. For strings, you need a different approach (see stability below).

---

## 6. Sort Stability

Python's sort is **stable**: when two elements have equal keys, their **original relative order is preserved**.

```python
records = [("Bob", 90), ("Alice", 90), ("Charlie", 90)]

sorted(records, key=lambda r: r[1])
# [('Bob', 90), ('Alice', 90), ('Charlie', 90)]
# All have the same key (90), so they stay in original order: Bob, Alice, Charlie
```

Stability matters when you sort in **two passes**. This is called Schwartzian sort:

1. Sort by the secondary key first.
2. Then sort by the primary key.
3. Equal primary keys preserve the secondary order from step 1.

```python
# Get names sorted by score DESC, with alphabetical tiebreaking
names_scores = [("Charlie", 90), ("Alice", 90), ("Bob", 85)]

# Step 1: sort by name ascending
step1 = sorted(names_scores, key=lambda x: x[0])
# [('Alice', 90), ('Bob', 85), ('Charlie', 90)]

# Step 2: sort by score descending (stable — ties keep step 1's order)
step2 = sorted(step1, key=lambda x: -x[1])
# [('Alice', 90), ('Charlie', 90), ('Bob', 85)]
# Alice and Charlie tied at 90; alphabetical from step 1 is preserved
```

In practice, the tuple key approach (Section 5) is cleaner and preferred when all keys are numeric. The two-pass approach is useful when mixing string and numeric ordering.

---

## 7. When to Sort — Problem Recognition

A problem calls for sorting when you see any of these signals:

| Signal | Example |
|---|---|
| "Process elements in order" | Schedule events by start time |
| "Find the best combination" | Pair smallest with largest |
| "Check if something is optimal" | Is this the cheapest option? |
| "Find closest match" | Which value is nearest to X? |
| "Need binary search" | (sorting is a prerequisite) |

### The Pattern: Sort → Scan → Answer

Many problems that look like they need O(n²) comparisons become O(n log n) + O(n) once you sort:

```
1. Sort the input by the relevant key         O(n log n)
2. Scan through once, tracking what you need  O(n)
3. Answer falls out at the end                O(1)
```

Once the data is ordered, adjacent elements become meaningful. You no longer need to compare every pair — you only compare neighbors.

---

## 8. Worked Examples

### Example 1 — Level 1: Sort Words by Length

**Problem:** Given a list of words, return them sorted by length (shortest first). For ties, sort alphabetically.

**Thinking:** Write the length on each word card. Line the cards up shortest first. `date` and `kiwi` both have length 4, so use the words themselves to decide which of those two cards goes first.

```python
words = ["cherry", "fig", "apple", "kiwi", "date"]

result = sorted(words, key=lambda w: (len(w), w))
print(result)  # ['fig', 'date', 'kiwi', 'apple', 'cherry']
```

**Trace through the key for each word:**

| Word | `len(w)` | `w` | Key tuple |
|---|---|---|---|
| "cherry" | 6 | "cherry" | (6, "cherry") |
| "fig" | 3 | "fig" | (3, "fig") |
| "apple" | 5 | "apple" | (5, "apple") |
| "kiwi" | 4 | "kiwi" | (4, "kiwi") |
| "date" | 4 | "date" | (4, "date") |

Sorted tuples: `(3,"fig") < (4,"date") < (4,"kiwi") < (5,"apple") < (6,"cherry")`

Python compares `(4,"date")` and `(4,"kiwi")`: first elements equal, so compare second: "date" < "kiwi" alphabetically. "date" wins.

---

### Example 2 — Level 2: Rank Students

**Problem:** Given a list of (name, score) tuples, return them sorted by score descending. For tied scores, sort by name ascending.

**Thinking:** Rank students the way you would on a scoreboard. Put the highest score first and use the alphabet to settle ties. Negating the scores lets an ascending sort put Alice's 92 ahead of the two 85s while names still sort A to Z.

```python
students = [("Diana", 85), ("Alice", 92), ("Bob", 85), ("Charlie", 78)]

result = sorted(students, key=lambda s: (-s[1], s[0]))
print(result)
# [('Alice', 92), ('Bob', 85), ('Diana', 85), ('Charlie', 78)]
```

**Trace the keys:**

| Student | Score | Key |
|---|---|---|
| ("Diana", 85) | 85 | (-85, "Diana") |
| ("Alice", 92) | 92 | (-92, "Alice") |
| ("Bob", 85) | 85 | (-85, "Bob") |
| ("Charlie", 78) | 78 | (-78, "Charlie") |

Sorted keys: `(-92,"Alice") < (-85,"Bob") < (-85,"Diana") < (-78,"Charlie")`

`-92 < -85` because 92 is the highest score (negating flips descending to ascending). Among the 85s, `"Bob" < "Diana"` alphabetically.

---

### Example 3 — Level 3: Meeting Room Conflict Check

**Problem:** Given a list of `(start, end)` intervals, determine if any two meetings overlap. Two meetings overlap if the start of one is strictly less than the end of the other.

**Brute force approach (O(n²)):** Check every pair.

```python
intervals = [(0, 5), (3, 8), (10, 15)]

# Check all pairs — O(n²)
for i in range(len(intervals)):
    for j in range(i + 1, len(intervals)):
        a, b = intervals[i], intervals[j]
        if a[0] < b[1] and b[0] < a[1]:  # overlap condition
            print(f"Overlap: {a} and {b}")
```

**Smarter approach — sort first (O(n log n) + O(n)):**

Picture the meetings laid out in start-time order. If the next meeting starts before the previous one ends, the room is double-booked. If two nonadjacent meetings overlap, the meeting immediately after the earlier one must also start before it ends. Checking neighbors is enough to spot whether a conflict exists.

```python
intervals = [(0, 5), (3, 8), (10, 15)]

# Sort by start time
sorted_intervals = sorted(intervals, key=lambda x: x[0])
# [(0, 5), (3, 8), (10, 15)]

# One linear scan
for i in range(1, len(sorted_intervals)):
    prev = sorted_intervals[i - 1]
    curr = sorted_intervals[i]
    if curr[0] < prev[1]:           # current start < previous end → overlap
        print(f"Overlap: {prev} and {curr}")
        break
```

**The key insight:** sorting reduced an O(n²) problem to O(n log n) + O(n). This "sort → linear scan" pattern appears constantly in algorithmic problems.
