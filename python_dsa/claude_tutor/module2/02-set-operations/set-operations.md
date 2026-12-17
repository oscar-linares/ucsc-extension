# Set Operations

> **Module 2 — Topic 2**
> Prerequisites: Complexity Analysis, Lists & Strings (Module 1), Dict Basics (Module 2, Topic 1)

---

## The Core Idea

A **set** is an unordered collection of **distinct** items with **O(1) average** membership testing. It is a dict that keeps only the keys — same hashing machinery (§1 of *Dict Basics*), same speed, but no values. Whenever you care about *"is this thing present?"*, *"how many distinct things?"*, or *"what do these two collections share?"*, a set is the right tool.

---

## 1. Why Sets Exist — `in` on a List Is Slow

Testing membership in a list is **O(n)** — Python scans element by element:

```python
x in [3, 1, 4, 1, 5]      # O(n): may check every element
```

Testing membership in a set is **O(1) average**, because a set hashes the element and jumps straight to its slot (collisions give the same O(n) worst case as dicts, and are just as rare):

```python
x in {3, 1, 4, 5}         # O(1) average
```

This difference is the whole reason sets matter. A loop that does `x in some_list` is O(n²); swap the list for a set and it becomes O(n).

---

## 2. Creating Sets and the Empty-Set Trap

```python
s = {1, 2, 3}             # set literal
s = set([1, 2, 2, 3])     # from a list -> {1, 2, 3} (duplicates dropped)
s = set("hello")          # from a string -> {'h', 'e', 'l', 'o'}
```

**The trap:** `{}` is an **empty dict**, not an empty set. To make an empty set you must write `set()`:

```python
empty = set()             # empty set  ✅
empty = {}                # empty DICT  ❌ (a common bug)
```

Only non-empty literals like `{1, 2}` create sets directly.

### Deduplication for free

Because a set holds only distinct items, `set(items)` removes duplicates, and `len(set(items))` counts the distinct ones:

```python
len(set([1, 2, 2, 3, 3, 3]))   # 3
```

(Sets are unordered, so `set([3, 1, 2])` does not remember the original order — if you need order, that is a list job.)

---

## 3. Add, Remove, Membership

```python
s = set()
s.add(4)          # {4}            — O(1)
s.add(4)          # {4}            — adding an existing element is a no-op
s.discard(4)      # set()          — remove if present, do NOTHING if absent
s.remove(4)       # KeyError if 4 is not present — use discard if unsure
4 in s            # O(1) membership test
len(s)            # number of elements
```

`discard` vs `remove` is the safe-vs-strict choice, mirroring `.get` vs `d[key]` for dicts.

---

## 4. The "Seen Set" Pattern

The most common use of a set in algorithms: remember what you have already encountered while scanning, in O(1) per check.

```python
seen = set()
for x in items:
    if x in seen:        # O(1): have I met x before?
        ...              # found a repeat
    seen.add(x)
```

This is how you detect the **first duplicate** in one pass: the first `x` already in `seen` is the answer. Compare with the dict version from *Dict Basics* — when you only need *presence* (not a count or a value), a set is leaner than a dict.

---

## 5. The Four Set Operations

Given two sets `a` and `b`:

| Operation | Operator | Meaning | Example (`a={1,2,3}`, `b={2,3,4}`) |
|-----------|----------|---------|-------------------------------------|
| Union | `a \| b` | in either | `{1, 2, 3, 4}` |
| Intersection | `a & b` | in **both** | `{2, 3}` |
| Difference | `a - b` | in `a` but **not** `b` | `{1}` |
| Symmetric difference | `a ^ b` | in exactly one | `{1, 4}` |

Each runs in time proportional to the sizes involved (roughly O(len(a) + len(b))), far better than the nested-loop comparison a list would force.

### Intersection — "what do they share?"

```python
shared = set(list_a) & set(list_b)     # elements common to both
```

Convert each list to a set, then `&`. The result is a set of distinct shared values; duplicates inside either list are irrelevant.

### Difference — "what's in A that's missing from B?"

```python
missing = set(required) - set(have)    # required items you don't have
```

Direction matters: `a - b` is **not** `b - a`. `required - have` keeps the required things absent from `have`.

### Intersecting MANY sets

To find what is common to *every* group, start from the first set and keep intersecting:

```python
result = set(groups[0])
for g in groups[1:]:
    result &= set(g)        # result = result & set(g)
```

Each `&=` can only shrink `result` (intersection never grows), so once it is empty you could stop early. This generalizes "common to two" into "common to all".

---

## 6. Pairwise Comparison — the "Guess the Animal" Shape

Some problems ask: *across all pairs of groups, which two overlap the most?* You cannot answer that with a single intersection — you must compare **every pair**:

```python
sets = [set(g) for g in groups]        # convert once, reuse
best = 0
for i in range(len(sets)):
    for j in range(i + 1, len(sets)):  # each unordered pair once
        best = max(best, len(sets[i] & sets[j]))
```

The `j` starting at `i + 1` is the standard "each unordered pair once" loop (you saw it in Module 1). Converting each group to a set **once** up front (not inside the inner loop) is what keeps this affordable. With G groups this is O(G²) intersections — fine when G is small (≤ 500).

This is exactly USACO *Guess the Animal*: each animal has a set of properties, and the answer hinges on the largest set of properties shared by any two animals.

---

## 7. `frozenset` — A Set You Can Use as a Key

A normal `set` is mutable, so (like a list) it **cannot** be a dict key or an element of another set. A `frozenset` is its immutable, hashable cousin:

```python
fs = frozenset([1, 2, 3])
seen_groups = set()
seen_groups.add(frozenset({1, 2}))     # OK — a set OF sets, via frozenset
cache = {frozenset({"a", "b"}): 1}     # OK — frozenset as a dict key
```

Reach for it when the *thing you want to deduplicate or look up* is itself a collection whose order should not matter — e.g., treating `{1, 2}` and `{2, 1}` as the same group.

---

## When to Use This

Reach for a set when you see:

- **"distinct / unique / how many different..."** → `set(...)`, `len(set(...))` (§2).
- **"has it appeared before / detect a duplicate / first repeat"** → seen set (§4).
- **"in common / shared / both"** → intersection `&` (§5).
- **"missing / not in / only in A"** → difference `-` (§5).
- **"in either / combine without duplicates"** → union `|` (§5).
- **"common to ALL groups"** → fold intersection across the list (§5).
- **"which two overlap most"** → pairwise intersection loop (§6).
- **A set/group needs to be a key or deduplicated as a whole** → `frozenset` (§7).

---

## Worked Examples

### Example 1 — Level 1: Count Distinct

**Problem:** Given a list, return how many distinct values it contains.

**Thinking:** Picture a checklist with room for one mark per value. Every 2 goes on the same line, so three marks are present after you process the whole example. A set keeps those marked values.

```python
def count_distinct(items: list) -> int:
    return len(set(items))
```

**Trace** on `[1, 2, 2, 3, 3, 3]`: `set(...)` is `{1, 2, 3}`, `len` is `3`.

**Complexity:** O(n) time (one pass to build the set), O(k) space for k distinct values.

---

### Example 2 — Level 2: Has Duplicates?

**Problem:** Return `True` if any value appears more than once, else `False`.

**Thinking:** At check-in, look for a guest's name on the list before marking their arrival. The first name already marked tells you someone has checked in twice, and you can stop there.

```python
def has_duplicates(items: list) -> bool:
    seen = set()
    for x in items:
        if x in seen:
            return True       # stop at the first repeat
        seen.add(x)
    return False
```

**Trace** on `[1, 2, 3, 2]`: add 1, add 2, add 3, then `2 in seen` → `True`.

**Complexity:** O(n) time, O(n) space. The early return means duplicate-heavy inputs finish fast.

---

### Example 3 — Level 3: Shared Hobbies

**Problem:** Given two lists of hobbies (one per person), return the set of hobbies they share.

**Thinking:** Compare two hobby checklists. Keep any hobby that both people checked off. `run` and `cook` survive because both names appear on both checklists.

```python
def shared_hobbies(a: list, b: list) -> set:
    return set(a) & set(b)
```

**Trace** on `a=['read', 'run', 'cook']`, `b=['run', 'swim', 'cook']`:
`set(a) = {'read','run','cook'}`, `set(b) = {'run','swim','cook'}`, `&` → `{'run', 'cook'}`.

**Complexity:** O(len(a) + len(b)) time and space — building the two sets dominates; the intersection itself scans the smaller set.

---

## Quick Reference

> Every block below was explained above — this is just the recap.

### Create, add, test

```python
s = set()                    # EMPTY set ({} is a dict!)   — §2
s = set(items)               # dedup a list                — §2
s.add(x)                     # insert, O(1)                — §3
s.discard(x)                 # remove if present (safe)    — §3
x in s                       # membership, O(1) average    — §1
len(set(items))              # count distinct              — §2
```

### The four operations

```python
a | b        # union: in either                            — §5
a & b        # intersection: in both                       — §5
a - b        # difference: in a, not b (direction matters) — §5
a ^ b        # symmetric difference: in exactly one        — §5
```

### Patterns to memorize

```python
# Seen set — detect / act on the first repeat (§4)
seen = set()
for x in items:
    if x in seen:
        ...            # x is a duplicate
    seen.add(x)

# Common / missing between two collections (§5)
shared  = set(a) & set(b)
missing = set(required) - set(have)

# Common to ALL groups — fold intersection (§5)
result = set(groups[0])
for g in groups[1:]:
    result &= set(g)

# Largest overlap among all pairs (§6)
sets = [set(g) for g in groups]
best = 0
for i in range(len(sets)):
    for j in range(i + 1, len(sets)):
        best = max(best, len(sets[i] & sets[j]))

# frozenset — a set used as a key or deduplicated whole (§7)
key = frozenset(group)
```
