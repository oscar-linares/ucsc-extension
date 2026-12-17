# Complexity Analysis

## 1. What is Complexity Analysis?

### The Core Problem

You write two solutions to the same problem. Both produce correct answers on small inputs. You submit to a judge with n = 100,000 — one solution passes in 0.3 seconds, the other times out. Why?

Because one solution does roughly 100,000 operations and the other does roughly 10,000,000,000. Complexity analysis is the skill that lets you predict this *before* you run anything.

### Time vs Space Complexity

- **Time complexity**: how does the number of operations grow as the input size n grows?
- **Space complexity**: how does the amount of memory used grow as n grows?

This module focuses on **time complexity**. It's the constraint you'll hit most often in competitive programming and technical interviews.

### The 10⁸ Rule (Python Reality Check)

Python executes roughly **10⁷ to 10⁸ simple operations per second**. Use the conservative end:

| Operations | Approximate time |
|------------|-----------------|
| 10⁶        | < 1 second       |
| 10⁷        | ~1 second        |
| 10⁸        | ~10 seconds (too slow for a 2-second time limit) |
| 10⁹        | impossible in practice |

This table is the foundation of everything. When you know your solution does n² operations and n = 10,000, that's 10⁸ operations — right at the edge. You need to either optimize or convince yourself the constant factor is small enough.

---

## 2. Big-O Notation

### The Core Intuition

Big-O doesn't measure exact operations. It measures **how runtime GROWS** as n grows.

If your algorithm does 3n + 100 operations, and n = 1,000,000, then:
- 3n = 3,000,000 dominates
- the constant 3 doesn't change the growth pattern
- the +100 is irrelevant at scale

So 3n + 100 simplifies to **O(n)**.

### The Two Simplification Rules

1. **Drop constants**: 3n → O(n). The multiplier doesn't change the growth shape.
2. **Drop lower-order terms**: n² + n → O(n²). When n is large, n² dominates n completely.

These aren't approximations for laziness — they reflect the true question: "as n doubles, does my runtime double (O(n)), quadruple (O(n²)), or stay the same (O(1))?"

### The Complexity Hierarchy

From fastest to slowest:

| Notation | Name | Operations at n=1,000 | Operations at n=1,000,000 |
|----------|------|-----------------------|--------------------------|
| O(1)     | Constant      | 1         | 1           |
| O(log n) | Logarithmic   | ~10       | ~20         |
| O(n)     | Linear        | 1,000     | 1,000,000   |
| O(n log n) | Log-linear  | ~10,000   | ~20,000,000 |
| O(n²)    | Quadratic     | 1,000,000 | 10¹²        |
| O(2ⁿ)   | Exponential   | 10³⁰⁰ (impossible) | beyond imagination |

**Key insight**: O(n²) at n=1,000 is 10⁶ operations — feasible. At n=1,000,000, it's 10¹² — impossible. The same algorithm passes or fails purely based on input size.

---

## 3. Reading Code for Complexity

### Pattern 1: Single Loop Over n Items → O(n)

```python
def find_max(nums):
    best = nums[0]
    for x in nums:      # runs n times
        if x > best:
            best = x
    return best
# O(n) — one pass through the list
```

### Pattern 2: Nested Loops, Both Over n → O(n²)

```python
def count_pairs(nums, target):
    count = 0
    for i in range(len(nums)):          # runs n times
        for j in range(i + 1, len(nums)):  # runs up to n times
            if nums[i] + nums[j] == target:
                count += 1
    return count
# O(n²) — for each of n elements, we scan up to n more elements
```

### Pattern 3: Loop That Halves the Search Space → O(log n)

```python
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1    # discard left half
        else:
            hi = mid - 1    # discard right half
    return -1
# O(log n) — each iteration eliminates half the remaining candidates
# Starting from n candidates: n → n/2 → n/4 → ... → 1 takes log₂(n) steps
```

### Pattern 4: Outer O(n) Loop with Inner O(log n) Work → O(n log n)

```python
def process_sorted(nums):
    result = []
    for x in nums:                       # runs n times
        pos = binary_search(nums, x)     # each call is O(log n)
        result.append(pos)
    return result
# O(n log n) — n iterations × log n work each
```

### Pattern 5: Work Independent of n → O(1)

```python
def first_and_last(nums):
    return nums[0], nums[-1]    # always exactly 2 operations
# O(1) — no matter how long nums is, we do the same amount of work

def check_painted(fence, pos):
    return fence[pos]           # single list lookup
# O(1) — array indexing is constant time
```

### Recognizing Complexity at a Glance

| Code structure | Complexity |
|---------------|------------|
| No loops, just indexing/math | O(1) |
| One loop over n items | O(n) |
| Two nested loops, both over n | O(n²) |
| Loop that halves range each iteration | O(log n) |
| Loop over n, each step does O(log n) | O(n log n) |
| Recursion that branches into 2 subproblems of size n-1 | O(2ⁿ) |

---

## 4. The n-Constraint Table

This is the most practical tool in competitive programming. Before writing a single line of code, read the constraint and look it up in this table.

| Input size n | Max viable complexity | Typical approach |
|-------------|----------------------|-----------------|
| n ≤ 20      | O(2ⁿ) or O(n!)      | Brute force all subsets or permutations |
| n ≤ 500     | O(n²)               | Nested loops are fine |
| n ≤ 5,000   | O(n²)               | Nested loops are borderline — be careful |
| n ≤ 10⁵     | O(n log n)          | Sort + linear scan |
| n ≤ 10⁶     | O(n)                | Single pass |
| n ≤ 10⁸     | O(log n) or O(1)    | Binary search or closed-form math |

**How to use it**: The problem says `1 ≤ n ≤ 100,000`. You look up `10⁵` → you need O(n log n) or better. If your first idea is O(n²), that's 10¹⁰ operations — it will time out. You must find a smarter approach.

**Why this works**: Problems are designed with a specific complexity in mind. The constraint is the hint.

---

## 5. The Brute Force Strategy

### Definition

Enumerate every possible answer, check each one.

### When It's Correct

When n is small enough that brute force fits in the time budget. A brute force that passes is better than a clever solution with a bug.

### The Key Question Chain

```
1. What is n?              (read the constraints)
2. What complexity is viable?  (look up n in the table)
3. Does my brute force fit?    (if yes, write it)
4. If not, what's the bottleneck?  (that bottleneck IS the pattern to optimize)
```

### The Brute Force Template

```
for every possible answer X:
    if X is valid:
        record or return X
```

Examples of what "every possible X" means:
- Every element in the list → O(n)
- Every pair of elements → O(n²)
- Every triplet → O(n³)
- Every subset → O(2ⁿ)
- Every permutation → O(n!)

**The insight**: brute force almost always has an obvious nested-loop structure. Its complexity is determined by what you're enumerating.

---

## 6. Worked Examples

### Example 1 — Level 1: Counting Elements Above a Threshold

**Problem**: Given a list of integers and a threshold, count how many are strictly greater than the threshold.

**Thinking:** Keep one tally mark per qualifying number. Any number you skip could be above the threshold, so check the entire list once before reading the tally.

**Complexity analysis**:
- n = len(nums)
- We must examine every element to see if it qualifies → we can't skip any
- Single loop → O(n)
- At n = 10⁶, this is 10⁶ operations → well within time limit

```python
def count_above(nums, threshold):
    count = 0
    for x in nums:          # O(n) — touch every element once
        if x > threshold:
            count += 1
    return count

# Time: O(n) — one pass
# Space: O(1) — only the counter variable, no extra list
```

**Key point**: you can't do better than O(n) here. You must look at every element at least once — that's called a **lower bound**. An algorithm that matches the lower bound is called **optimal**.

---

### Example 2 — Level 2: Finding All Pairs That Sum to a Target

**Problem**: Given a list of integers and target k, count pairs (i, j) where i < j and nums[i] + nums[j] == k.

**Thinking:** Give each pair one turn. Match the first number with every number after it, then do the same for the second. Start each inner pass just after the current number so a pair is checked only once.

**Complexity analysis**:
- n = len(nums)
- We try all pairs → outer loop runs n times, inner loop runs up to n times
- Nested loops → O(n²)
- At n = 500, this is 250,000 operations → fine
- At n = 10⁵, this is 10¹⁰ operations → too slow

```python
def count_pairs(nums, target):
    count = 0
    for i in range(len(nums)):              # runs n times
        for j in range(i + 1, len(nums)):   # runs up to n times per outer iteration
            if nums[i] + nums[j] == target:
                count += 1
    return count

# Time: O(n²) — for every element, check all elements after it
# Space: O(1) — only the counter, no extra memory
```

**Why i < j?** To avoid counting the same pair twice. The pair (nums[2], nums[5]) is the same as (nums[5], nums[2]). Starting the inner loop at i+1 guarantees each unordered pair appears exactly once.

**When this is fine**: constraints say n ≤ 500. 500² = 250,000. Comfortable.
**When this times out**: constraints say n ≤ 10⁵. 10¹⁰ operations — you'd need a hash table approach to get O(n).

---

### Example 3 — Level 3: Counting Painted Fence Posts

**Problem**: A fence has 100 posts (positions 0–99). Two painters each paint a contiguous segment: [a, b) and [c, d). How many posts are painted?

**Thinking:** Picture a checklist with one box per fence post. Each painter ticks the boxes for their own stretch. If both painters cover a post, the box stays ticked once. Count the ticked boxes after both painters finish.

**The insight**: the domain is **fixed and small** — only 100 positions. When the domain is bounded by a constant, you can afford to **expand to a flat array** and mark positions explicitly. The result is O(1) (relative to the problem's parameters a, b, c, d).

```python
def count_painted(a, b, c, d):
    fence = [False] * 100       # O(1) — always exactly 100 elements

    for i in range(a, b):       # mark painter 1's segment
        fence[i] = True

    for i in range(c, d):       # mark painter 2's segment (overlaps OK — idempotent)
        fence[i] = True

    count = 0
    for painted in fence:       # count marked positions
        if painted:
            count += 1

    return count

# Time: O(1) — the fence is always 100 units regardless of inputs
# Space: O(1) — always 100 booleans
```

**Why this works**: overlapping intervals are handled automatically — marking a position True twice still leaves it True. You never need to reason about the intersection.

**The general pattern**: whenever the domain is bounded by a small constant (days in a year, positions on a board, ASCII characters), expand to a flat array. Constant-size problems have constant-time solutions.

This is the **exact approach** used in USACO Bronze "Fence Painting" (December 2015).
