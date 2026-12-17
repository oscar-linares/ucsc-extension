# Heaps

> **Module 4 — Topic 3**
> Prerequisites: Lists & Sorting (Module 1), tuples & tuple comparison (Module 1), Stack/Queue (Module 4, Topics 1–2)

---

## The Core Idea

A **heap** is a data structure that keeps the **smallest** element instantly available while letting you add and remove elements in **O(log n)**. It is the tool for *"repeatedly grab the current minimum (or maximum), then add more items as you go."* A sorted list can also give you the minimum, but re-sorting after every insertion is O(n log n) each time; a heap pays only O(log n) per push and per pop, which is what makes running simulations fast.

---

## 1. What a Heap Guarantees (and What It Doesn't)

Python's `heapq` turns an ordinary `list` into a **min-heap**: the smallest element is always at index 0. It does *not* keep the list fully sorted — only the "root is the minimum" property holds. Internally the list is a binary tree flattened into an array, and every parent is `<=` its children, so the minimum bubbles to the top.

```
list:  [1, 2, 6, 4, 3]        as a tree:      1
                                             / \
                                            2   6
                                           / \
                                          4   3
```

You never index into the middle expecting order — you only trust `heap[0]` (the min) and the push/pop operations.

| Operation | Heap | Sorted list |
|-----------|------|-------------|
| get minimum | O(1) (`heap[0]`) | O(1) (`lst[0]`) |
| pop minimum | **O(log n)** | O(n) (shift everything) |
| add an element | **O(log n)** | O(n) (insert in place) |
| build from n items | **O(n)** (`heapify`) | O(n log n) (sort) |

**Trade-off:** if you need everything sorted once, just `sorted()`. If you interleave "give me the min" with "here's a new element" many times — a **simulation** — the heap wins.

---

## 2. The Three `heapq` Operations

`heapq` is a module of functions that operate on a plain list:

```python
import heapq

h = []
heapq.heappush(h, 5)     # add 5, keep the heap property       — O(log n)
heapq.heappush(h, 1)
heapq.heappush(h, 3)
smallest = heapq.heappop(h)   # remove & return the minimum (1) — O(log n)
h[0]                     # peek at the minimum without removing — O(1)

data = [9, 4, 7, 1, 3]
heapq.heapify(data)      # rearrange the list into a heap IN PLACE — O(n)
data[0]                  # 1
```

`heapify` is the fast way to start from an existing list — O(n), cheaper than pushing one-by-one (O(n log n)). After `heapify`, `heappop` repeatedly gives elements in ascending order.

### Draining a heap gives sorted order

```python
h = [9, 4, 7, 1, 3]
heapq.heapify(h)
result = [heapq.heappop(h) for _ in range(len(h))]   # [1, 3, 4, 7, 9]
```

This is *heapsort*: each pop is O(log n), n pops → O(n log n).

---

## 3. Max-Heap via Negation

`heapq` only does **min**-heaps. To get the **largest** element on top, store **negated** values: the smallest negative is the largest original. Negate on the way in, negate again on the way out.

```python
h = []
for v in [5, 1, 3]:
    heapq.heappush(h, -v)     # push the negatives
largest = -heapq.heappop(h)   # pop -5, negate back to 5
```

For `k` largest values in descending order:

```python
def k_largest(nums, k):
    h = [-x for x in nums]
    heapq.heapify(h)
    return [-heapq.heappop(h) for _ in range(min(k, len(h)))]
```

`min(k, len(h))` guards against asking for more elements than exist. The double negation is the whole trick — nothing else changes.

---

## 4. Tuples in a Heap: `(priority, value)`

You often want to order items by a **priority** that is separate from the item itself. Push **tuples**: Python compares tuples element by element (Module 1), so `(priority, value)` heaps order by `priority` first, breaking ties by `value`.

```python
tasks = []
heapq.heappush(tasks, (2, "email"))
heapq.heappush(tasks, (1, "fire"))     # priority 1 = most urgent
heapq.heappush(tasks, (2, "coffee"))
heapq.heappop(tasks)                    # (1, 'fire') — lowest priority number first
```

**Watch out:** if two priorities tie, Python compares the *next* tuple element. If that element cannot be compared (e.g. two custom objects), you get a `TypeError`. The fix is to insert a **unique tie-breaker** — usually an index — as the second element: `(priority, unique_index, value)`. Then ties are resolved by `unique_index` and the payload is never compared. You will need exactly this in the merge and simulation problems below.

### Keeping only the k largest with a size-k min-heap

To find the **k-th largest** value in a stream without sorting everything, keep a min-heap of size `k`. The heap holds the k biggest seen so far, and its root (`h[0]`) is the smallest of those — i.e. the k-th largest overall:

```python
def kth_largest(nums, k):
    h = []
    for v in nums:
        heapq.heappush(h, v)
        if len(h) > k:
            heapq.heappop(h)    # evict the smallest, keep the top k
    return h[0]                 # smallest of the k largest = k-th largest
```

Each push/pop is O(log k), so this is O(n log k) — cheaper than the O(n log n) of sorting when `k` is small.

---

## 5. Merging k Sorted Lists

A heap merges `k` already-sorted lists in O(total log k). Keep one "cursor" per list on the heap as a tuple `(value, list_index, element_index)`. Pop the smallest, append it to the output, then push the next element from the *same* list:

```python
def merge_sorted_lists(lists):
    h = []
    for li, lst in enumerate(lists):
        if lst:                              # skip empty lists
            heapq.heappush(h, (lst[0], li, 0))
    out = []
    while h:
        value, li, ei = heapq.heappop(h)
        out.append(value)
        if ei + 1 < len(lists[li]):          # is there a next element in this list?
            heapq.heappush(h, (lists[li][ei + 1], li, ei + 1))
    return out
```

The `list_index` is the essential tie-breaker: when two lists have equal front values, comparison falls through to `li` (an int) and never tries to compare the payloads. The heap never holds more than `k` items, so each of the total elements costs O(log k).

---

## 6. Heap as a Simulation Engine

The deepest use of a heap is running a **simulation** where you always process the *currently smallest* event, and processing it may create new events. Two shapes appear in the Silver reference problems:

**Repeatedly combine the two smallest.** To merge `n` weights into one at minimum total cost — each merge costs the sum of the two pieces — always combine the two lightest available pieces (a greedy driven by the heap):

```python
def min_combine_cost(weights):
    h = list(weights)
    heapq.heapify(h)
    cost = 0
    while len(h) > 1:
        a = heapq.heappop(h)     # two smallest
        b = heapq.heappop(h)
        cost += a + b
        heapq.heappush(h, a + b) # the merged piece re-enters the pool
    return cost
```

The freshly merged piece is pushed back and may be combined again later — that "result re-enters the queue" loop is the essence of heap simulation.

**Process events in time order, jumping when idle.** When you simulate a single server handling arrivals, the heap holds *who is waiting*, ordered by priority; you pop the highest-priority waiter, advance the clock by their service time, and enqueue everyone who has since arrived. If nobody is waiting, you *jump the clock* forward to the next arrival. That "pop-serve-advance, or jump when empty" loop is exactly the USACO Silver *Convention II* pattern you will build at Level 5.

---

## When to Use This

Reach for a heap when you see:

- **"k largest / k smallest / k-th largest"** → heap (size-k for streaming) (§3, §4).
- **"smallest/largest remaining, repeatedly, while more keep arriving"** → min-heap simulation (§6).
- **"merge k sorted sequences"** → heap of one cursor per sequence (§5).
- **"always take the cheapest/closest/most urgent next"** → priority queue with `(priority, ...)` tuples (§4).
- **"combine the two smallest, repeat"** (Huffman-style greedy) → min-heap (§6).

If a problem says *"process items in sorted order, but the set of items keeps changing,"* that changing-set-with-a-min is a heap. (If the set never changes, just `sorted()`.)

---

## Worked Examples

### Example 1 — Level 1: k Smallest

**Problem:** Return the `k` smallest values of a list, in ascending order.

**Thinking:** Take the cheapest ticket off the counter, then repeat. A min-heap keeps the cheapest remaining ticket at the front after each removal. Stop when you've taken `k` tickets or the counter runs out.

```python
def k_smallest(nums: list[int], k: int) -> list[int]:
    h = list(nums)
    heapq.heapify(h)
    return [heapq.heappop(h) for _ in range(min(k, len(h)))]
```

**Trace** on `([5, 1, 3, 2, 4], 3)`: heap min is 1, then 2, then 3 → `[1, 2, 3]`.

**Complexity:** O(n) to heapify + O(k log n) to pop = O(n + k log n) time.

---

### Example 2 — Level 2: k Largest

**Problem:** Return the `k` largest values, in descending order.

**Thinking:** Pick the highest number first. Python's min-heap takes the smallest key, so label each number with its negative. The label −5 comes before −4, and flipping the sign back gives 5 before 4.

```python
def k_largest(nums: list[int], k: int) -> list[int]:
    h = [-x for x in nums]
    heapq.heapify(h)
    return [-heapq.heappop(h) for _ in range(min(k, len(h)))]
```

**Trace** on `([5, 1, 3, 2, 4], 2)`: negatives heapify to min `-5`, then `-4` → negate → `[5, 4]`.

**Complexity:** O(n + k log n) time.

---

### Example 3 — Level 3: Merge Two Sorted Lists

**Problem:** Merge two ascending lists into one ascending list using a heap.

**Thinking:** Imagine dealing from two sorted piles. Only the top card of each pile can be next. Take the smaller card and uncover the next card from that same pile. The pile index tells you where to look for its replacement.

```python
def merge_two(a: list[int], b: list[int]) -> list[int]:
    lists = [a, b]
    h = []
    for li, lst in enumerate(lists):
        if lst:
            heapq.heappush(h, (lst[0], li, 0))
    out = []
    while h:
        value, li, ei = heapq.heappop(h)
        out.append(value)
        if ei + 1 < len(lists[li]):
            heapq.heappush(h, (lists[li][ei + 1], li, ei + 1))
    return out
```

**Trace** on `([1, 4], [2, 3])`: heap `{(1,0,0),(2,1,0)}` → pop 1, push (4,0,1) → pop 2, push (3,1,1) → pop 3 → pop 4 → `[1, 2, 3, 4]`.

**Complexity:** O(n log 2) = O(n) time for two lists.

---

## Quick Reference

> Every block below was explained above — this is just the recap.

### Core operations (min-heap) — §2

```python
import heapq
heapq.heappush(h, x)     # add, O(log n)
x = heapq.heappop(h)     # remove & return the MINIMUM, O(log n)
h[0]                     # peek at the minimum, O(1)
heapq.heapify(lst)       # list -> heap in place, O(n)
```

### Max-heap via negation — §3

```python
heapq.heappush(h, -x)          # push negatives
largest = -heapq.heappop(h)    # negate back on the way out
```

### Priority tuples & tie-breaking — §4

```python
heapq.heappush(h, (priority, unique_index, payload))   # index avoids comparing payloads
```

### k-th largest with a size-k min-heap — §4

```python
for v in nums:
    heapq.heappush(h, v)
    if len(h) > k:
        heapq.heappop(h)
return h[0]                     # k-th largest
```

### Merge k sorted lists — §5

```python
for li, lst in enumerate(lists):
    if lst:
        heapq.heappush(h, (lst[0], li, 0))
while h:
    value, li, ei = heapq.heappop(h)
    out.append(value)
    if ei + 1 < len(lists[li]):
        heapq.heappush(h, (lists[li][ei + 1], li, ei + 1))
```

### Heap simulation — combine two smallest — §6

```python
while len(h) > 1:
    a = heapq.heappop(h); b = heapq.heappop(h)
    cost += a + b
    heapq.heappush(h, a + b)   # merged result re-enters the heap
```
