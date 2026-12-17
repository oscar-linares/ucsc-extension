# Monotonic Stack

> **Module 4 — Topic 2**
> Prerequisites: Stack (Module 4, Topic 1), Lists (Module 1)

---

## The Core Idea

A **monotonic stack** is an ordinary stack (a `list`) that you deliberately keep **sorted** — always increasing or always decreasing from bottom to top. You enforce that order by **popping** everything that would violate it *before* you push a new item. The magic is what happens during those pops: the moment you pop an element, the item causing the pop is that element's **next greater** (or next smaller) neighbor. That single observation turns a pile of O(n²) "for each element, scan for the next bigger one" problems into O(n).

---

## 1. The Problem It Solves: Next Greater Element

For each element, find the **nearest element to its right that is strictly greater**. The brute force is a nested loop:

```python
# O(n^2) — for each i, scan rightward until we find something bigger
def next_greater_slow(nums):
    res = [-1] * len(nums)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[j] > nums[i]:
                res[i] = nums[j]
                break
    return res
```

That rescans the tail over and over. The monotonic stack removes the rescanning by remembering, in a stack, exactly the elements that are **still waiting for a bigger neighbor**.

---

## 2. How the Monotonic Stack Works

Store **indices** on the stack (indices let you recover both the value and the distance). Keep the stack **decreasing by value** from bottom to top. Scan left to right; for each new value `v` at index `i`:

1. While the stack is non-empty **and the value at the top is smaller than `v`**, pop it. For each popped index `j`, `v` (at index `i`) is `j`'s next greater element — because `j` was still waiting when `i` arrived. If an earlier value had been greater than the value at `j`, it would have answered `j` already.
2. Push `i`.

```python
def next_greater_element(nums: list[int]) -> list[int]:
    res = [-1] * len(nums)     # default: no greater element to the right
    stack = []                 # holds indices; nums[stack] is decreasing
    for i, v in enumerate(nums):
        while stack and nums[stack[-1]] < v:
            j = stack.pop()    # v is the next greater element for index j
            res[j] = v
        stack.append(i)
    return res                 # indices left on the stack keep their -1
```

### Why is it O(n) and not O(n²)?

Look at the `while` loop and worry it makes this quadratic. It does not: **each index is pushed exactly once and popped at most once.** The total number of pops across the whole scan is at most `n`, so the inner loop does at most `n` work *in total*, not per element. Push + pop = O(1) amortized per element → O(n) overall.

### A picture

`nums = [2, 1, 3]`, stack holds indices, values shown in parens:

```
i=0 v=2: stack empty -> push 0            stack = [0(2)]
i=1 v=1: top value 2 not < 1 -> push 1    stack = [0(2), 1(1)]
i=2 v=3: top value 1 < 3 -> pop 1, res[1]=3
         top value 2 < 3 -> pop 0, res[0]=3
         push 2                            stack = [2(3)]
end: index 2 still on stack -> res[2] = -1
res = [3, 3, -1]
```

**Decreasing stack → next greater.** Flip the comparison (pop while top is *greater*) and you get a decreasing-neighbor scan instead. The direction of the inequality picks the question you are answering.

---

## 3. Distance Instead of Value

Because we stored **indices**, we can answer "how far to the next greater element?" for free — just record `i - j` instead of the value when we pop. The classic phrasing is *"how many days until a warmer temperature?"*:

```python
def days_until_warmer(temps: list[int]) -> list[int]:
    res = [0] * len(temps)     # default: 0 = no warmer day ahead
    stack = []                 # indices of days still waiting for a warmer one
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            res[j] = i - j     # distance in days
        stack.append(i)
    return res
```

Same skeleton as §2; the only change is `res[j] = i - j` (a distance) rather than `res[j] = v` (a value). This "store the index, subtract on pop" move is what makes the harder distance-summing problems tractable.

---

## 4. Looking Left: Previous Greater Element

To find the **nearest greater element to the *left***, you do not even need a second array pass in the pop — the answer is simply *whatever is left on top of the stack after you pop the small stuff*. Scan left to right, and before pushing `i`, pop everything `<= v`; the top that survives is the previous greater element:

```python
def previous_greater_element(nums: list[int]) -> list[int]:
    res = [-1] * len(nums)
    stack = []                 # decreasing stack of indices
    for i, v in enumerate(nums):
        while stack and nums[stack[-1]] <= v:
            stack.pop()        # these can never be "previous greater" for anyone to the right
        if stack:
            res[i] = nums[stack[-1]]   # the survivor is the nearest greater to the left
        stack.append(i)
    return res
```

Note the `<=`: popping on equal values means a later equal element does **not** count its equal twin as "greater," matching "strictly greater." (Use `<` if you want "greater-or-equal" to count — the boundary choice is a per-problem decision, exactly like `mid` vs `mid+1` in binary search.)

### Stock span — previous-greater in disguise

The *stock span* problem asks: for each day, how many consecutive days up to and including today had a price **≤** today's? That span reaches back exactly to the previous day with a strictly greater price. So it is the previous-greater scan, reporting a distance:

```python
def stock_span(prices: list[int]) -> list[int]:
    res = [0] * len(prices)
    stack = []                 # decreasing stack of indices
    for i, p in enumerate(prices):
        while stack and prices[stack[-1]] <= p:
            stack.pop()
        res[i] = i + 1 if not stack else i - stack[-1]
        stack.append(i)
    return res
```

`i + 1` when the stack empties: no earlier day was greater, so the span reaches all the way back to day 0 (that is `i - (-1)`). Otherwise the span stops just after the previous greater day at `stack[-1]`, giving `i - stack[-1]`.

---

## 5. Two Passes: Distances on Both Sides

The Silver-level payoff combines §3 and §4. Some problems want, for every element, the distance to its nearest greater neighbor on **both** sides, summed up. You cannot do both in one scan, so you run the monotonic stack **twice**: once left-to-right for the right-side distances, once right-to-left for the left-side distances, accumulating into the same total.

```python
def total_reach_distance(heights: list[int]) -> int:
    n = len(heights)
    total = 0

    stack = []                             # pass 1: nearest greater to the RIGHT
    for i in range(n):
        while stack and heights[stack[-1]] < heights[i]:
            j = stack.pop()
            total += i - j                 # right-side distance for index j
        stack.append(i)

    stack = []                             # pass 2: nearest greater to the LEFT
    for i in range(n - 1, -1, -1):         # scan RIGHT to LEFT
        while stack and heights[stack[-1]] < heights[i]:
            j = stack.pop()
            total += j - i                 # left-side distance for index j
        stack.append(i)

    return total
```

The second pass is the mirror image of the first: same decreasing-stack machinery, but the index range runs backwards and the distance is `j - i` (still positive, since `j > i` in the reversed scan). This two-pass "next greater from each side, sum the gaps" is precisely the shape of the USACO Silver problems *Frisbee* and *Fence Painting*.

---

## When to Use This

Reach for a monotonic stack when you see, for **each** element, a question about its **nearest larger/smaller neighbor**:

- **"next greater / next smaller element"** → one left-to-right pass, decreasing/increasing stack (§2).
- **"how many steps until a bigger/warmer/taller one"** → same pass, store the distance `i - j` (§3).
- **"previous greater / previous smaller"** or a **span** back to it → the survivor on top after popping (§4).
- **"for every element, something about both the left and right nearest-greater"** → two passes (§5).
- More generally: a brute force that, for each `i`, scans left or right until it finds the first element bigger/smaller than `nums[i]`. That inner scan **is** the monotonic stack — the bottleneck is the pattern.

**Real-world analogy:** you are walking a line of people of different heights, looking back over your shoulder. Anyone shorter than you is now permanently hidden behind you (pop them — no one ahead will ever see them past you); the first person still taller than you is the nearest one you can "see" (the survivor on the stack).

---

## Worked Examples

### Example 1 — Level 1: Next Greater Element

**Problem:** For each element, return the nearest strictly-greater element to its right, or -1 if none.

**Thinking:** Let each value wait for the first larger value to arrive. The new value answers every smaller value at the top of the stack. If it cannot answer the top, it cannot answer any value farther down because they are at least as large.

```python
def next_greater(nums: list[int]) -> list[int]:
    res = [-1] * len(nums)
    stack = []
    for i, v in enumerate(nums):
        while stack and nums[stack[-1]] < v:
            res[stack.pop()] = v
        stack.append(i)
    return res
```

**Trace** on `[1, 2, 3]`: push 0; at i=1 pop 0 (res[0]=2), push 1; at i=2 pop 1 (res[1]=3), push 2. Index 2 stays → res[2]=-1. Result `[2, 3, -1]`.

**Complexity:** O(n) time (each index pushed/popped once), O(n) space.

---

### Example 2 — Level 2: Days Until Warmer

**Problem:** For each day's temperature, how many days until a strictly warmer day? 0 if none.

**Thinking:** Give each day a note that asks when a warmer day arrives. When today settles an older note, count from that note's date to today. The number of elapsed days is what you save.

```python
def days_until_warmer(temps: list[int]) -> list[int]:
    res = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            res[j] = i - j
        stack.append(i)
    return res
```

**Trace** on `[30, 40, 50, 60]`: each day is warmer than the one before, so every day pops its predecessor at distance 1 → `[1, 1, 1, 0]`.

**Complexity:** O(n) time, O(n) space.

---

### Example 3 — Level 3: Stock Span

**Problem:** For each day, count consecutive days ending today whose price is ≤ today's.

**Thinking:** Look backward from today until you hit a higher price. That higher day marks where the span must stop. Earlier days with equal or lower prices can be taken off the pile because today is at least as high and closer to every future day.

```python
def stock_span(prices: list[int]) -> list[int]:
    res = [0] * len(prices)
    stack = []
    for i, p in enumerate(prices):
        while stack and prices[stack[-1]] <= p:
            stack.pop()
        res[i] = i + 1 if not stack else i - stack[-1]
        stack.append(i)
    return res
```

**Trace** on `[10, 20, 30]`: day 0 → stack empty → span 1. Day 1: pop 10, stack empty → span 2. Day 2: pop 20 (10 was already removed on day 1), stack empty → span 3. Result `[1, 2, 3]`.

**Complexity:** O(n) time, O(n) space.

---

## Quick Reference

> Every block below was explained above — this is just the recap.

### Next greater to the RIGHT (decreasing stack of indices) — §2

```python
res = [-1] * len(nums)
stack = []
for i, v in enumerate(nums):
    while stack and nums[stack[-1]] < v:   # top is smaller -> v is its next greater
        res[stack.pop()] = v               # ...or: res[j] = i - j for a DISTANCE (§3)
    stack.append(i)
```

### Previous greater to the LEFT (survivor on top) — §4

```python
res = [-1] * len(nums)
stack = []
for i, v in enumerate(nums):
    while stack and nums[stack[-1]] <= v:  # <= : equal twin does not count as greater
        stack.pop()
    if stack:
        res[i] = nums[stack[-1]]           # the survivor is the nearest greater to the left
    stack.append(i)
```

### Span back to the previous greater — §4

```python
res[i] = i + 1 if not stack else i - stack[-1]   # i+1 = reaches all the way to day 0
```

### Two passes — distances on both sides — §5

```python
# pass 1: left -> right, add i - j on each pop  (right-side gaps)
# pass 2: right -> left, add j - i on each pop  (left-side gaps)
```

### Direction cheat-sheet

| Want | Scan | Pop while top is | Answer is |
|------|------|------------------|-----------|
| next greater (right) | left → right | smaller than `v` | the popper `v` / distance `i - j` |
| previous greater (left) | left → right | `<= v` | survivor `stack[-1]` / distance `i - stack[-1]` |
| next smaller (right) | left → right | greater than `v` | the popper `v` |
| both sides summed | two passes | smaller than `v` | accumulate `i - j` then `j - i` |
