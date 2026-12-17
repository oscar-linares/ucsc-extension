# Dict Basics — Hashing with Dictionaries

> **Module 2 — Topic 1**
> Prerequisites: Complexity Analysis (O(1) vs O(n)), Lists & Strings, Tuples (Module 1)

---

## The Core Idea

A dictionary maps **keys** to **values** and answers the question *"what is associated with this key?"* in **O(1) average time** — no matter how big the dictionary is. When a list forces you to scan (`x in lst` is O(n)), a dict lets you jump straight to the answer. Almost every "count it", "look it up", "group it", or "have I seen this before?" problem is really a dictionary problem in disguise.

---

## 1. Why a Dict Is Fast — Hashing in One Picture

A dict does not store keys in order. It runs each key through a **hash function** that turns the key into a number, and uses that number to pick a slot in an internal array:

```
key "bob"  --hash-->  4823191...  --(mod table size)-->  slot 5
key "amy"  --hash-->  1029384...  --(mod table size)-->  slot 2
```

To look up `d["bob"]`, Python hashes `"bob"` again, lands on slot 5, and reads the value directly. No scanning. That is why access is **O(1) average**.

### Why "average" and not "guaranteed"?

Two different keys can hash to the **same slot** — a *collision*. Python handles this by storing multiple entries per slot and checking them one by one. If every key collided into one slot, lookup would degrade to **O(n)** (a linear scan of that slot). In practice Python's hashing spreads keys out well, so collisions are rare and you get O(1) on average. The worst case is real but you will essentially never hit it with normal data.

**Takeaway:** treat dict access, insertion, and `key in d` as **O(1)**; know that the worst case is O(n) and *why* (collisions).

### What can be a key?

Only **hashable** (effectively immutable) objects: `int`, `str`, `float`, `bool`, `tuple`. **Lists and dicts cannot be keys** because they are mutable, so their hash could change. (More on tuple keys in §7.)

---

## 2. Creation, Access, Update

```python
# Literal
ages = {"amy": 30, "bob": 25}

# Empty, then fill
ages = {}
ages["amy"] = 30          # insert
ages["amy"] = 31          # update (same syntax — key already exists)

# From pairs
ages = dict([("amy", 30), ("bob", 25)])

# Dict comprehension
squares = {x: x * x for x in range(5)}   # {0:0, 1:1, 2:4, 3:9, 4:16}
```

Reading a **missing** key raises `KeyError`:

```python
ages["carol"]    # KeyError: 'carol'
```

Avoiding that KeyError safely is the entire point of the next two sections.

---

## 3. `.get(key, default)` — Read Without Crashing

`d.get(key, default)` returns `d[key]` if the key exists, otherwise `default` — and does **not** insert anything.

```python
ages.get("amy", 0)     # 30
ages.get("carol", 0)   # 0  — carol not present, no KeyError, nothing added
```

### The frequency-counting idiom

This is the single most common dict pattern you will write:

```python
freq = {}
for ch in "banana":
    freq[ch] = freq.get(ch, 0) + 1
# {'b': 1, 'a': 3, 'n': 2}
```

Read it as: *"take the current count for `ch` (or 0 if we've never seen it), add 1, store it back."* The `.get(ch, 0)` is what makes the first sighting of a character work without a `KeyError`.

---

## 4. `.setdefault(key, default)` — Group Things Into Lists

`.get` is perfect when values are numbers. But when each value is a **list** (or set) you are building up, you need `.setdefault`:

```python
d.setdefault(key, default)
```

means: *"if `key` is missing, insert it with value `default`; then return whatever value `key` now has."* Crucially it returns the **actual stored object**, so you can mutate it in place.

### The group-by idiom

```python
words = ["apple", "ant", "bear", "bin", "cat"]
by_letter = {}
for w in words:
    by_letter.setdefault(w[0], []).append(w)
# {'a': ['apple', 'ant'], 'b': ['bear', 'bin'], 'c': ['cat']}
```

`setdefault(w[0], [])` hands you the list for that letter — a fresh `[]` the first time, the existing list every time after — and `.append(w)` drops the word in. Without `setdefault` you would need an `if key in d: ... else: ...` block every iteration.

---

## 5. Iterating Over a Dict

```python
for key in d:                 # keys (default)
    ...
for key in d.keys():          # keys (explicit)
    ...
for value in d.values():      # values only
    ...
for key, value in d.items():  # both at once — the one you'll use most
    ...
```

Since Python 3.7, iteration order is **insertion order** — keys come back in the order you first added them. This matters when "first appearance" is part of your answer (see Worked Example 2).

---

## 6. `Counter` and `defaultdict` — Batteries Included

`collections` gives you two dict subclasses that remove boilerplate.

### `Counter` — frequency counting in one line

```python
from collections import Counter

freq = Counter("banana")          # Counter({'a': 3, 'n': 2, 'b': 1})
freq["a"]                         # 3
freq["z"]                         # 0  — missing keys count as 0, never KeyError
freq.most_common(2)               # [('a', 3), ('n', 2)] — sorted by count, descending
```

`Counter` *is* the `.get(x, 0) + 1` loop from §3, prepackaged. `.most_common(k)` is a free "top-k by frequency".

### `defaultdict` — auto-creating values

```python
from collections import defaultdict

by_letter = defaultdict(list)     # missing key -> a new [] automatically
for w in ["apple", "ant", "bear"]:
    by_letter[w[0]].append(w)     # no setdefault needed
```

You hand `defaultdict` a **factory** (`list`, `int`, `set`). The first time you touch a missing key, it calls the factory to create the value. `defaultdict(int)` gives 0 for missing keys (another way to count); `defaultdict(list)` gives `[]` (another way to group).

**When to reach for which:** plain dict + `.get`/`.setdefault` always works and is explicit. `Counter` shines for pure counting; `defaultdict` shines for grouping. They are conveniences, not new powers.

---

## 7. Tuple Keys — Hashing Coordinates and Pairs

A dict key can be a **tuple**, because tuples are immutable and hashable. This unlocks 2-D problems:

```python
seen = {}
seen[(0, 0)] = 5          # store value 5 at coordinate (0, 0)
seen[(2, -1)] = 9
(0, 0) in seen            # True — O(1)
seen.get((3, 3), None)    # None — that cell was never recorded
```

A grid position is two numbers, but `(row, col)` is one hashable key. This is how you record "I have been at this cell, at this time" without allocating a giant 2-D array — you only store the cells you actually visit.

```python
# "Have I stood on this exact cell before, and when?"
position_time = {(0, 0): 0}
# ... each step ...
if (x, y) in position_time:
    gap = t - position_time[(x, y)]      # how long since I was last here
position_time[(x, y)] = t                # update to the latest time
```

---

## 8. Inverting a Dict — Values Become Keys

Sometimes you build `name -> total`, but the question asks something like *"which name has the smallest total?"* It helps to flip the map into `total -> [names]`. Because several names can share a total, the new **values are lists**:

```python
totals = {"amy": 7, "bob": 3, "cal": 7}
by_total = {}
for name, total in totals.items():
    by_total.setdefault(total, []).append(name)
# {7: ['amy', 'cal'], 3: ['bob']}
```

Now `sorted(by_total)` gives the totals in order, and `by_total[t]` tells you who is tied at total `t`. This invert-then-sort move is the backbone of the Level-5 exercise.

---

## When to Use This

Reach for a dict when you see:

- **"How many times..."** / "count the..." / "frequency of..." → frequency map (§3, `Counter`).
- **"Most common / least common / appears exactly k times"** → frequency map, then scan it.
- **"Group the items by..."** / "bucket by category" → group-by with `.setdefault` or `defaultdict(list)` (§4).
- **"Total / sum per ..."** → accumulation map (`.get(k, 0) + amount`).
- **"Have I seen this (position / pair / state) before?"** where the thing is a coordinate or pair → tuple-keyed dict (§7).
- **"Which key has the smallest/second value"** → build the map, then invert or scan (§8).

If your code is doing `x in some_list` or `list.count(x)` inside a loop, that is an O(n²) smell — a dict almost always fixes it.

---

## Worked Examples

### Example 1 — Level 1: Character Frequencies

**Problem:** Given a string, return a dict mapping each character to how many times it appears.

**Thinking:** Keep a tally sheet with one row per letter you encounter. The first `a` starts its row at 1. When another `a` arrives, find the same row and raise its tally to 2.

```python
def char_frequencies(s: str) -> dict:
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq
```

**Trace** on `"aba"`:

| ch | `freq.get(ch, 0)` | new freq |
|----|-------------------|----------|
| a  | 0                 | `{'a': 1}` |
| b  | 0                 | `{'a': 1, 'b': 1}` |
| a  | 1                 | `{'a': 2, 'b': 1}` |

**Complexity:** O(n) time, O(k) space where k is the number of distinct characters.

---

### Example 2 — Level 2: First Non-Repeating Character

**Problem:** Return the first character in a string that appears exactly once. If there is none, return `None`.

**Thinking:** Treat the string as a line of people wearing letter badges. First tally how many people wear each badge. Then walk the line from the front and stop at the first person whose badge appears only once.

```python
def first_unique(s: str):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for ch in s:                 # second pass, original order
        if freq[ch] == 1:
            return ch
    return None
```

**Trace** on `"aabcb"`: counts are `{'a':2,'b':2,'c':1}`. Second pass: `a`(2) skip, `a`(2) skip, `b`(2) skip, `c`(1) → return `'c'`.

**Why two passes:** you cannot know a character is unique until you have seen the *whole* string, so counting must finish before you can answer.

**Complexity:** O(n) time, O(k) space.

---

### Example 3 — Level 3: Group Words by Length

**Problem:** Given a list of words, return a dict mapping each length to the list of words of that length, preserving input order within each list.

**Thinking:** Label bins by word length. When `hi` arrives, open the two-letter bin. When `ok` arrives, put it behind `hi` in that same bin. `setdefault` gives you the existing bin or opens one the first time.

```python
def group_by_length(words: list[str]) -> dict[int, list[str]]:
    groups = {}
    for w in words:
        groups.setdefault(len(w), []).append(w)
    return groups
```

**Trace** on `["hi", "ok", "cat", "a"]`:

| word | key `len(w)` | groups after |
|------|--------------|--------------|
| hi   | 2 | `{2: ['hi']}` |
| ok   | 2 | `{2: ['hi', 'ok']}` |
| cat  | 3 | `{2: ['hi', 'ok'], 3: ['cat']}` |
| a    | 1 | `{2: ['hi', 'ok'], 3: ['cat'], 1: ['a']}` |

**Complexity:** O(n) time (each word handled once; `setdefault` + `append` are O(1)), O(n) space.

---

## Quick Reference

> Every block below was explained above — this is just the recap.

### Creation, access, safe read

```python
d = {}                       # empty dict
d[key] = value               # insert or update           — §2
d[key]                       # read (KeyError if missing)  — §2
d.get(key, default)          # read, default if missing    — §3
key in d                     # membership, O(1)            — §1
```

### Iteration

```python
for k in d: ...              # keys
for v in d.values(): ...     # values
for k, v in d.items(): ...   # both (insertion order)      — §5
```

### Patterns to memorize

```python
# Frequency count (§3)
freq = {}
for x in items:
    freq[x] = freq.get(x, 0) + 1

# Accumulate a running total per key (§3 idiom, summing instead of +1)
totals = {}
for name, amount in pairs:
    totals[name] = totals.get(name, 0) + amount

# Group-by into lists (§4)
groups = {}
for x in items:
    groups.setdefault(key_of(x), []).append(x)

# Counter / defaultdict shortcuts (§6)
from collections import Counter, defaultdict
freq = Counter(items)                 # one-line frequency map
freq.most_common(k)                   # top-k by count
groups = defaultdict(list)            # groups[key].append(x) with no setdefault

# Tuple key = hash a coordinate or pair (§7)
seen = {}
seen[(x, y)] = t
if (x, y) in seen: ...

# Invert name->total into total->[names], then sort (§8)
by_total = {}
for name, total in totals.items():
    by_total.setdefault(total, []).append(name)
for t in sorted(by_total):
    ...
```
