# Advanced Binary Search

> **Module 5 — Concept 1**
> Prerequisites: manual binary search + `bisect_left`/`bisect_right` + range counting (Module 1); `heapq` min-heaps and priority-queue simulation (Module 4).

---

## The Core Idea

You already know how to binary-search a **sorted array** for a value. The leap in this concept is realizing that binary search does not need an array at all — it only needs a **monotone yes/no question**. If some property is `False, False, …, False, True, True, …, True` as a number grows, you can binary-search for the exact `False → True` boundary. That single reframing — *"binary search on the answer"* — turns an O(answer) scan into an O(log answer) search, and it is the star technique of this concept.

---

## 1. Warm-up: Range Counting (recap from Module 1)

If `arr` is sorted, the count of elements in the closed interval `[a, b]` is:

```python
import bisect
count = bisect.bisect_right(arr, b) - bisect.bisect_left(arr, a)
```

- `bisect_left(arr, a)` is the index of the **first** element `>= a` (everything left of it is `< a`).
- `bisect_right(arr, b)` is the index **one past the last** element `<= b` (everything left of it is `<= b`).
- Subtracting gives exactly the elements in `[a, b]`.

The competitive-programming pattern is the phrase **"for each query"**: sort the data **once** in O(n log n), then answer each query in O(log n) instead of O(n).

```python
def range_counts(nums, queries):
    s = sorted(nums)
    return [bisect.bisect_right(s, b) - bisect.bisect_left(s, a) for a, b in queries]
```

---

## 2. Prefix-Anchored Search

Binary search also finds the block of strings sharing a **prefix**, because sorting strings groups every word starting with `"app"` into one contiguous run: `..., "app", "apple", "apply", ...`. All such words are `>= "app"`, so `bisect_left(words, prefix)` lands on the **first** candidate.

```python
def first_with_prefix(words, prefix):     # words is sorted
    i = bisect.bisect_left(words, prefix)
    if i < len(words) and words[i].startswith(prefix):
        return i
    return -1
```

Two things make this correct and non-obvious:

1. **Why `bisect_left` and not `bisect_right`?** `bisect_left(words, "app")` returns the index where `"app"` *would* be inserted before any existing equal element. Because a prefix compares as **less than** any longer word that extends it (`"app" < "apple"`), that insertion point is exactly the first word `>= "app"` — the start of the prefix block.
2. **Why the `.startswith` guard?** `bisect_left` always returns a valid insertion index even when *no* word has the prefix (it points at the first word alphabetically after the prefix). So you must check `words[i].startswith(prefix)` to confirm you actually landed inside the block, and check `i < len(words)` first so you don't index past the end.

To get the **k-th** word with a prefix (1-indexed), start at the block and step forward by `k - 1`:

```python
def kth_with_prefix(words, prefix, k):
    i = bisect.bisect_left(words, prefix) + (k - 1)
    if i < len(words) and words[i].startswith(prefix):
        return words[i]
    return None
```

The same guard applies: if `k` runs past the end of the prefix block, `words[i]` either doesn't exist or no longer starts with the prefix, so we return `None`.

---

## 3. Binary Search on the Answer — the Big Idea

Some problems ask for a **minimum feasible value**: the smallest stage width, the slowest eating speed, the smallest capacity. There is no array to search — the search space is the *answer itself*, an integer somewhere in `[low, high]`.

This works **only when the feasibility is monotone**. Define a boolean predicate `possible(k)`:

```
k:          1     2     3     4     5     6     7
possible:   F     F     F     T     T     T     T
                              ^
                        the boundary we want
```

If `possible` never flips back (once `True`, always `True`), we can binary-search for the first `True`. That is the entire trick: **we binary-search the boundary of a monotone predicate.**

### Why monotonicity is mandatory

Binary search throws away half the range at each step based on one test. That is only valid if a single `True`/`False` tells you which half the boundary is in. If `possible` were `F T F T`, one test tells you nothing about the other half, and binary search would silently return garbage. Always ask first: *"if k works, does every larger k also work?"* If yes, you have monotonicity.

### The boundary-search template

We keep an **exclusive** invariant: `Klow` is always a value that does **not** work, `Khigh` is always a value that **does** work. We shrink the gap until they are adjacent, and the answer is `Khigh`.

```python
def smallest_feasible(possible, Klow, Khigh):
    # invariant: possible(Klow) is False, possible(Khigh) is True
    while Khigh - Klow > 1:
        Kmid = (Klow + Khigh) // 2
        if possible(Kmid):
            Khigh = Kmid      # Kmid works -> answer is Kmid or smaller
        else:
            Klow = Kmid       # Kmid fails -> answer is strictly larger
    return Khigh
```

### Choosing the boundaries

The invariant only holds if you **seed it correctly**:

- `Klow` = a value guaranteed to fail. Often `Klow = 0` (do nothing) or `Klow = min - 1`.
- `Khigh` = a value guaranteed to work. Often `Khigh = N` (use everything) or `Khigh = max`.

For example, in a "how many stages" problem: one stage almost never finishes in time (`Klow` small and infeasible), while `N` stages — one per performer — always finishes (`Khigh = N`, always feasible). Pick endpoints where the answer is *obvious*, so the invariant starts true.

> **Two loop styles, same idea.** The `Khigh - Klow > 1` exclusive style above never evaluates `possible` at the endpoints, so it needs both seeds correct. An alternative inclusive style (`lo, hi = min, max; while lo < hi: mid=(lo+hi)//2; if possible(mid): hi=mid else: lo=mid+1; return lo`) lets `hi` itself be the answer. Both appear in the worked examples; pick one and know *why* its update avoids an infinite loop (you must always move `lo` past `mid` or pull `hi` to `mid`, never leave the range unchanged).

---

## 4. The Predicate Can Do Real Work

`possible(k)` is just a function returning a bool — it can run an entire algorithm inside. This is what makes the technique powerful: you binary-search the answer on the *outside* and evaluate feasibility with a **simulation or greedy scan** on the *inside*.

- **Per-element sum predicate** (independent items): e.g. "at eating speed `s`, total hours = `sum(ceil(pile / s))`; is that `<= H`?" — an O(n) scan.
- **Greedy grouping predicate** (contiguous items): e.g. "with cap `c`, greedily fill groups left-to-right; do we use `<= k` groups?" — an O(n) scan.
- **Heap-simulation predicate** (scheduling): e.g. "with `K` stages, simulate the show on a min-heap of finish times; does anyone finish after `Tmax`?" — an O(n log K) simulation.

Total cost is `O(log(range) * cost_of_predicate)`. For the heap version that is `O(n log n log N)` — fast enough for Silver.

### Why a min-heap is the right predicate engine for scheduling

When `K` performers share the stage, the next free slot is always the one that **finishes earliest**. A min-heap of finish times gives you that earliest finisher in O(log K): pop it (that becomes the current time), and push the next performer's finish time. This is the exact `heapq` priority-queue pattern from Module 4, now used *inside* a predicate.

---

## When to Use This

Reach for advanced binary search when you see:

- **"For each query, how many / which..."** on a fixed dataset → sort once, `bisect` per query (§1).
- **"Words starting with..." / autocomplete / dictionary lookup** → sort, `bisect_left` to the prefix block (§2).
- **"Minimum X such that it is still possible"** / "smallest capacity" / "least time" / "slowest speed" → binary search on the answer (§3). The tell is that a *bigger* answer is always *easier* to satisfy (monotone).
- **"Maximum X such that it still fits"** → same idea, mirror the predicate (search the last `True`).
- You can write a **`possible(k)` checker** that is much cheaper than trying every `k` → the checker becomes the inner predicate (§4).

If a brute-force answer would be "try every value from 1 to N and stop at the first that works" (O(N) tries), and feasibility is monotone, binary search collapses it to O(log N) tries.

---

## Worked Examples

### Example 1 — Level 1: Count Values in a Range

**Problem:** Given a sorted list and a closed interval `[a, b]`, count the elements inside it.

**Thinking:** Put one divider just before the first value that can go in the range and another just after the last value that can go in it. Count the slots between the dividers so both copies of 3 in the trace get counted.

```python
import bisect

def count_in_range(nums: list[int], a: int, b: int) -> int:
    return bisect.bisect_right(nums, b) - bisect.bisect_left(nums, a)
```

**Trace** on `nums=[1,3,3,5,7,9]`, `[a,b]=[3,7]`:

```
bisect_left(nums, 3)  = 1   (first index >= 3)
bisect_right(nums, 7) = 5   (one past the last <= 7)
count = 5 - 1 = 4          -> elements [3,3,5,7]
```

**Complexity:** O(log n) time, O(1) space.

---

### Example 2 — Level 2: First Word With a Prefix

**Problem:** Given a **sorted** list of words and a prefix, return the index of the first word starting with that prefix, or -1.

**Thinking:** Look up `ap` as if it were an entry in an alphabetical index. The first entry at that spot is `app`, so check its first two letters before calling it a match. Words with the requested opening sit together, so this one check is enough.

```python
import bisect

def first_with_prefix(words: list[str], prefix: str) -> int:
    i = bisect.bisect_left(words, prefix)
    if i < len(words) and words[i].startswith(prefix):
        return i
    return -1
```

**Trace** on `words=["ant","app","apple","banana"]`, `prefix="ap"`:

```
bisect_left(words, "ap") = 1   ("ant" < "ap" <= "app")
words[1] = "app", "app".startswith("ap") -> True
return 1
```

For `prefix="c"`: `bisect_left` returns 4 (past the end) → `i < len(words)` is False → return -1.

**Complexity:** O(log n) comparisons (each string comparison is O(len(prefix))).

---

### Example 3 — Level 3: Slowest Eating Speed

**Problem:** Piles of bananas `piles` and `H` hours. Each hour you pick one pile and eat up to `s` bananas from it (a pile takes `ceil(pile / s)` hours). Find the **smallest** integer speed `s` that finishes every pile within `H` hours. (Guaranteed `H >= len(piles)`.)

**Thinking:** Try an eating speed by working out how many hours each pile would occupy. A partly used last hour still belongs to that pile. If the total fits, the trial speed is a backup and you can try slower speeds. If it misses, every slower speed also misses.

```python
import math

def min_eating_speed(piles: list[int], H: int) -> int:
    def possible(s):
        return sum(math.ceil(p / s) for p in piles) <= H

    lo, hi = 1, max(piles)      # speed 1 = slowest; max pile = fast enough for 1 hr each
    while lo < hi:              # inclusive style: hi is a valid answer, converge onto it
        mid = (lo + hi) // 2
        if possible(mid):
            hi = mid            # mid works -> answer is mid or slower
        else:
            lo = mid + 1        # mid too slow -> must go strictly faster
    return lo
```

**Trace** on `piles=[3,6,7,11]`, `H=8`:

```
lo=1, hi=11, mid=6 -> hours ceil(3/6)+ceil(6/6)+ceil(7/6)+ceil(11/6)=1+1+2+2=6 <=8 -> hi=6
lo=1, hi=6,  mid=3 -> 1+2+3+4=10 >8 -> lo=4
lo=4, hi=6,  mid=5 -> 1+2+2+3=8  <=8 -> hi=5
lo=4, hi=5,  mid=4 -> 1+2+2+3=8  <=8 -> hi=4
lo==hi==4 -> return 4
```

**Why `lo = mid + 1` and not `lo = mid`?** When `mid` fails, `mid` itself can never be the answer, so we exclude it. Writing `lo = mid` would leave `lo` stuck whenever `lo == mid`, spinning forever.

**Complexity:** O(n log(max pile)) — `log(max)` binary-search steps, each an O(n) predicate scan.

---

## Quick Reference

> Every block below was explained in a section above — this is only a recap.

### Range counting on a sorted array (§1)

```python
import bisect
count = bisect.bisect_right(arr, b) - bisect.bisect_left(arr, a)   # elements in [a, b]
```

### Prefix-anchored search (§2)

```python
i = bisect.bisect_left(words, prefix)          # start of the prefix block (words sorted)
if i < len(words) and words[i].startswith(prefix):
    ...                                        # words[i] is the first match
# k-th match (1-indexed): index = bisect_left(words, prefix) + (k - 1), same guard
```

### Binary search on the answer — exclusive boundary style (§3)

```python
# invariant: possible(Klow) is False, possible(Khigh) is True
Klow, Khigh = seed_that_fails, seed_that_works
while Khigh - Klow > 1:
    Kmid = (Klow + Khigh) // 2
    if possible(Kmid):
        Khigh = Kmid
    else:
        Klow = Kmid
answer = Khigh
```

### Binary search on the answer — inclusive style (§3)

```python
lo, hi = min_answer, max_answer      # hi is guaranteed feasible
while lo < hi:
    mid = (lo + hi) // 2
    if possible(mid):
        hi = mid                     # keep mid as a candidate
    else:
        lo = mid + 1                 # exclude mid (avoids infinite loop)
answer = lo
```

### Predicate patterns for `possible(k)` (§4)

```python
# per-element independent cost:
def possible(k): return sum(cost(item, k) for item in items) <= budget

# greedy contiguous grouping:
def possible(cap):
    groups, cur = 1, 0
    for x in nums:
        if cur + x > cap: groups += 1; cur = x
        else:             cur += x
    return groups <= k

# heap simulation (K servers / stages, min-heap of finish times):
import heapq
def possible(K):
    h = []
    for job in jobs:
        start = heapq.heappop(h) if len(h) == K else 0
        heapq.heappush(h, start + job)
    return max(h) <= deadline
```
