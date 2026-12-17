# Recursive Backtracking

> **Module 3 — Topic 2**
> Prerequisites: Module 1, Module 2, and Recursion Basics (Module 3, Topic 1)

---

## The Core Idea

**Backtracking** is recursion that *builds* something one decision at a time. At
each step you **choose** an option, **recurse** to make the next decision, then
**unchoose** — undo the choice — so you can try the next option from a clean
slate. It systematically walks every combination of choices, which is exactly
what you need to *enumerate* all arrangements (subsets, combinations,
permutations, pairings) or to *search* for one that satisfies a rule.

The whole technique is three lines of ritual: **choose → recurse → unchoose.**

---

## 1. From "Compute" to "Build"

Topic 1's recursion *returned* a value from each call. Backtracking instead grows
a **partial solution** stored in a shared variable (usually a list called
`current`), and *records* a full solution when the partial one is complete. The
base case is "the partial solution is finished"; the recursive case tries each
available option in turn.

The skeleton, using subsets-style include/exclude as the first example:

```python
def all_binary_strings(n: int) -> list[str]:
    result = []          # collected complete solutions
    current = []         # the partial solution being built

    def backtrack():
        if len(current) == n:            # base case: a complete string
            result.append("".join(current))
            return
        for choice in "01":              # every option at this position
            current.append(choice)       # CHOOSE
            backtrack()                  # RECURSE (fill the rest)
            current.pop()                # UNCHOOSE (restore for the next option)
    backtrack()
    return result
```

`all_binary_strings(2)` yields `['00', '01', '10', '11']`. Because we try `'0'`
before `'1'` at every position, the results come out in lexicographic order.

**Why `result` and `current` live *outside* `backtrack`:** they are shared across
every call in the recursion. `backtrack` is a closure (Topic 1, §5) that reads and
mutates them directly, so it needs no parameters and no return value — its whole
job is the side effect of appending completed solutions to `result`.

---

## 2. The Un-choose Step Is the Whole Point

Look at the ritual again:

```python
current.append(choice)   # CHOOSE — commit to this option
backtrack()              # RECURSE — explore every way to finish from here
current.pop()            # UNCHOOSE — take it back before trying the next option
```

After `backtrack()` returns, we have finished exploring *every* completion that
starts with `choice`. To try the **next** option at this position, `current` must
look exactly as it did before we chose — so we `pop()` the choice back off. This
undo is called **state restoration**, and it is what makes the search correct:
each branch of the recursion sees a `current` that reflects only the decisions on
the path from the root to that branch, nothing left over from a sibling branch.

**Forget the `pop()`** and `current` keeps growing with stale choices; you get
wrong results or an ever-lengthening list. Whatever you mutate on the way *down*
(append to a list, flip a flag, mark a cell) you must undo on the way *back up*.

```
choose 0 -> [0] -> recurse -> ... -> unchoose -> []   back to clean slate
choose 1 -> [1] -> recurse -> ... -> unchoose -> []
```

---

## 3. "Used" Tracking — Permutations

Some problems reuse the *same* items but must not pick one twice within a single
arrangement. A **permutation** is an ordering of all items; each item appears
exactly once. To enforce "each item used once", carry a parallel `taken` list of
booleans and skip options already in use:

```python
def permutations(items: list) -> list[list]:
    n = len(items)
    result, current = [], []
    taken = [False] * n                 # taken[i]: is items[i] already in current?

    def backtrack():
        if len(current) == n:           # base case: used all n items
            result.append(current[:])   # record a COPY (see §4)
            return
        for i in range(n):
            if not taken[i]:            # only pick an unused item
                taken[i] = True         # CHOOSE
                current.append(items[i])
                backtrack()             # RECURSE
                current.pop()           # UNCHOOSE (two things to undo)
                taken[i] = False
    backtrack()
    return result
```

`permutations([1, 2, 3])` gives all 6 orderings, in the order the index loop
produces them: `[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]`. Note the
unchoose step now restores **two** pieces of state — pop the item *and* clear its
`taken` flag. Whatever you changed to make the choice, you undo, all of it.

---

## 4. Recording a Solution — Always Take a Copy

`current` is one list that is mutated throughout the entire search. If you store
`current` itself, every entry in `result` ends up pointing at the *same* list,
which is empty (or garbage) by the time the search finishes. Store a **snapshot**
instead:

```python
result.append(current[:])     # current[:] is a fresh copy of the list right now
```

`current[:]` (equivalently `list(current)`) copies the elements into a new list,
so `result` keeps the values as they were at that instant. This bug — appending
the live list instead of a copy — is the single most common backtracking mistake.
(For strings, `"".join(current)` already builds a fresh string, so no copy is
needed there.)

---

## 5. Choosing a Subset vs. an Ordering — the `start` Index

For **combinations** (choose `k` items where order does *not* matter) and
**subsets**, you must avoid producing the same group in different orders — `[1,2]`
and `[2,1]` are the same combination. The fix: pass a `start` index and only ever
pick items at position `start` or later, so choices always go left-to-right and
each group is generated once:

```python
def combinations(items: list, k: int) -> list[list]:
    result, current = [], []

    def backtrack(start: int):
        if len(current) == k:           # base case: picked k items
            result.append(current[:])
            return
        for i in range(start, len(items)):   # only items from `start` onward
            current.append(items[i])         # CHOOSE
            backtrack(i + 1)                 # RECURSE with the next start
            current.pop()                    # UNCHOOSE
    backtrack(0)
    return result
```

`combinations([1,2,3,4], 2)` → `[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]`. Passing
`i + 1` (not `start + 1`) as the next start is what prevents reusing an item and
prevents reordering: after this call finishes, the outer loop advances to the
next `i`. The contrast with §3 is the key recognition skill: **order matters →
`taken` flags and loop from 0; order does not matter → `start` index.**

---

## 6. Searching vs. Enumerating — Pruning and Counting

You don't always want *all* solutions. Two common variations:

**Count solutions that satisfy a rule** — instead of storing each complete
candidate, test it at the base case and bump a counter. The counter lives in the
enclosing function, so the inner `backtrack` must declare it `nonlocal` to
*assign* to it:

```python
count = 0
def backtrack():
    nonlocal count                 # rebind the OUTER count, not a new local
    if <current is complete>:
        if <current satisfies the rule>:
            count += 1
        return
    for choice in <options>:
        ...                        # choose / recurse / unchoose as usual
```

**Why `nonlocal`:** without it, `count += 1` would try to create a *new* local
variable inside `backtrack` and crash (you can't read-then-write a closed-over
name otherwise). `nonlocal count` says "assign to the `count` in the enclosing
function." (Appending to a *list* needs no `nonlocal`, because you are mutating
the list, not rebinding the name — that is why §1–§5 didn't need it.) Worked
Example 2 below is a complete counting backtracker built this way.

**A common check at the base case** is "does the finished arrangement satisfy some
relationship between positions?" Build a `value -> position` map from `current`
with `{v: i for i, v in enumerate(current)}`, then test the rule against those
positions (for example, two values are adjacent when the absolute difference of
their positions is `1`). Do the test only once the arrangement is complete.

**Stop at the first solution** — when you only need one answer, unwind the whole
search immediately once you find it. A clean way is to raise a custom exception
and catch it at the top, so no further branches run:

```python
class Found(Exception):
    pass

# inside backtrack, at a valid complete solution:
#     answer = current[:]
#     raise Found
# at the call site:
#     try:
#         backtrack()
#     except Found:
#         pass
```

This "raise to stop early" trick is exactly how USACO *Lineup* returns the first
valid arrangement without exploring the rest.

---

## 7. Backtracking on Pairings — Perfect Matchings

Some problems pair items up two at a time (a **perfect matching**): split `0..n-1`
(with `n` even) into `n/2` unordered pairs. The clean recipe: always pair the
**smallest still-unpaired** element with each later unpaired element, so no
pairing is generated twice. Track partners in an array where `partner[i] == -1`
means "unpaired":

```python
def pair_matchings(n: int) -> list[list[tuple[int, int]]]:
    partner = [-1] * n
    result = []

    def backtrack():
        try:
            first = partner.index(-1)      # smallest unpaired element
        except ValueError:                 # no -1 left -> everyone is paired
            pairs = [(i, partner[i]) for i in range(n) if i < partner[i]]
            result.append(pairs)
            return
        for j in range(first + 1, n):      # pair `first` with each later free one
            if partner[j] == -1:
                partner[first] = j; partner[j] = first   # CHOOSE (both directions)
                backtrack()
                partner[first] = -1; partner[j] = -1     # UNCHOOSE (both directions)
    backtrack()
    return result
```

`pair_matchings(4)` → `[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]`, the 3
matchings of four elements. The base case is detected by `partner.index(-1)`
raising `ValueError` when nothing is unpaired — a small idiom worth recognizing.
Because we always start from the smallest free element, we never build the same
matching in a different order. This is the engine behind USACO *Wormhole*.

---

## When to Use This

Reach for backtracking when you see:

- **"List/generate/enumerate all ..."** subsets, combinations, permutations,
  arrangements, pairings → choose/recurse/unchoose (§1, §2).
- **"How many arrangements satisfy ..."** → build all, test at the base case,
  count with `nonlocal` (§6).
- **"Find one arrangement that ..."** → search and stop early (raise-to-stop, §6).
- **Order matters** (permutations, sequences) → `taken` flags, loop from 0 (§3).
- **Order does not matter** (subsets, combinations, groups) → `start` index (§5).
- **Pair everything up** into twos → perfect-matching recursion on a `partner`
  array (§7).

---

## Worked Examples

### Example 1 — Level 1: All Subsets

**Problem:** Return every subset of a list, as a list of lists.

**Thinking:** Lay out the items in order on a table. Every group you have already picked is a valid answer, including the empty group. After picking an item, choose the next one farther along the table. That way `[1, 2]` has one path through the search.

```python
def subsets(items: list) -> list[list]:
    result, current = [], []

    def backtrack(start: int):
        result.append(current[:])          # every prefix so far is a valid subset
        for i in range(start, len(items)):
            current.append(items[i])       # CHOOSE
            backtrack(i + 1)               # RECURSE
            current.pop()                  # UNCHOOSE
    backtrack(0)
    return result
```

**Trace** `subsets([1, 2])`: record `[]`; choose 1 → record `[1]`; choose 2 →
record `[1,2]`; unchoose 2, unchoose 1; choose 2 → record `[2]`. Result:
`[[], [1], [1,2], [2]]`.

**Complexity:** O(n · 2^n) — there are 2^n subsets and copying each costs up to n.

---

### Example 2 — Level 2: Count Binary Strings Without "11"

**Problem:** How many length-`n` binary strings contain no two adjacent `1`s?

**Thinking:** Build the string one slot at a time. If you just wrote a `1`, the next slot can only be `0`. Every string that starts with `11` is already ruled out. Count a choice only after all the slots are filled.

```python
def count_no_adjacent_ones(n: int) -> int:
    current = []
    count = 0

    def backtrack():
        nonlocal count
        if len(current) == n:
            count += 1
            return
        for ch in "01":
            if ch == "1" and current and current[-1] == "1":
                continue                   # prune: would create "11"
            current.append(ch)             # CHOOSE
            backtrack()                    # RECURSE
            current.pop()                  # UNCHOOSE
    backtrack()
    return count
```

**Trace** `n = 2`: valid strings are `00`, `01`, `10` (not `11`) → `3`.

**Complexity:** worst case O(2^n) calls, but pruning cuts many branches early.

---

### Example 3 — Level 3: Permutations With a Fixed First Element

**Problem:** Return all permutations of `items` whose first element equals a given
`head` value (assume `head` is in `items`).

**Thinking:** Reserve the first seat for `head`. With 2 in the first seat, only 1 and 3 can fill the other seats. Try each order and put each choice back on the table when its branch is done.

```python
def permutations_starting_with(items: list, head) -> list[list]:
    n = len(items)
    result, current = [], []
    taken = [False] * n

    def backtrack():
        if len(current) == n:
            result.append(current[:])
            return
        for i in range(n):
            if taken[i]:
                continue
            if len(current) == 0 and items[i] != head:
                continue                   # first slot must be `head`
            taken[i] = True; current.append(items[i])
            backtrack()
            current.pop(); taken[i] = False
    backtrack()
    return result
```

**Trace** `items=[1,2,3], head=2` → `[[2,1,3],[2,3,1]]`.

**Complexity:** O(n · n!) worst case; the first-slot filter prunes to the branches
that start with `head`.

---

## Quick Reference

> Every block below was explained in a section above — this is just the recap.

### The backtracking ritual (§1, §2)

```python
result, current = [], []
def backtrack():
    if <current is complete>:
        result.append(current[:])   # record a COPY, not the live list  (§4)
        return
    for choice in <options here>:
        current.append(choice)      # CHOOSE
        backtrack()                 # RECURSE
        current.pop()               # UNCHOOSE — restore state           (§2)
backtrack()
```

### Order matters vs. not (§3, §5)

```python
# PERMUTATIONS / sequences — order matters -> taken flags, loop from 0
taken = [False] * n
for i in range(n):
    if not taken[i]:
        taken[i] = True;  current.append(items[i])
        backtrack()
        current.pop();    taken[i] = False        # undo BOTH

# SUBSETS / COMBINATIONS — order doesn't matter -> start index, loop from start
def backtrack(start):
    ...
    for i in range(start, len(items)):
        current.append(items[i])
        backtrack(i + 1)                          # i+1: no reuse, no reorder
        current.pop()
```

### Count / search variations (§6)

```python
nonlocal count           # needed to REBIND an outer counter (not to mutate a list)
count += 1               # at a valid complete solution

class Found(Exception):  # raise-to-stop for "find the first valid one"
    pass                 # raise Found at the answer; catch at the call site
```

### Perfect matching — pair everything up (§7)

```python
partner = [-1] * n
def backtrack():
    try:
        first = partner.index(-1)     # smallest unpaired; ValueError -> all paired
    except ValueError:
        result.append([(i, partner[i]) for i in range(n) if i < partner[i]])
        return
    for j in range(first + 1, n):
        if partner[j] == -1:
            partner[first] = j; partner[j] = first     # CHOOSE both directions
            backtrack()
            partner[first] = -1; partner[j] = -1       # UNCHOOSE both directions
```
