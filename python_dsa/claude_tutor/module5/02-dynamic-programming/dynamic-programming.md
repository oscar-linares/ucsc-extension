# Dynamic Programming

> **Module 5 — Concept 2**
> Prerequisites: recursion — base case / recursive case, the call stack, and memoization intuition (Module 3); lists and 2-D lists, loops, `float('-inf')` (Modules 1–2).

---

## The Core Idea

Dynamic programming (DP) is just recursion where you **stop recomputing the same subproblem twice**. If your recursive solution keeps asking "what is the answer for the same smaller input?" over and over, you cache each answer the first time and reuse it — turning exponential work into polynomial work. Every DP has two parts: a **recurrence** (how a bigger answer is built from smaller ones) and **base cases** (the smallest answers you know outright).

---

## 1. Overlapping Subproblems — Why Plain Recursion Is Slow

Recall Fibonacci from Module 3:

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```

`fib(5)` calls `fib(4)` and `fib(3)`; `fib(4)` calls `fib(3)` **again**; `fib(3)` recomputes `fib(2)` yet again. The same subproblems recur across different branches — these are **overlapping subproblems**. The call tree has about `2^n` nodes, so `fib(50)` is hopeless.

The fix is one idea: **compute each subproblem once, remember the result.** That is all DP is.

---

## 2. Top-Down DP (Memoization)

Treat the cache as a notebook shared by the recursive calls. The first time a call needs the answer to `fib(3)`, work it out and write it down. Every later call that asks for `fib(3)` can read that entry.

```python
def fib_memo(n, cache=None):
    if cache is None:
        cache = {}
    if n <= 1:
        return n
    if n in cache:            # already solved -> reuse
        return cache[n]
    result = fib_memo(n - 1, cache) + fib_memo(n - 2, cache)
    cache[n] = result         # store before returning
    return result
```

Now each `fib(k)` is computed once and read from the cache forever after: `O(n)` calls instead of `O(2^n)`. This is **top-down**: you start from the answer you want and recurse down to the base cases, caching on the way back up. (Python's `functools.lru_cache` decorator automates exactly this pattern.)

---

## 3. Bottom-Up DP (Tabulation)

Instead of recursing, fill a table from the base cases **upward** in an order that guarantees every value you need is already computed. Three steps every time:

1. **Recurrence:** `dp[i] = dp[i-1] + dp[i-2]`
2. **Base cases:** `dp[0] = 0`, `dp[1] = 1`
3. **Fill order:** iterate `i` from small to large.

```python
def fib_dp(n):
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[0], dp[1] = 0, 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]     # both inputs already filled
    return dp[n]
```

**Top-down vs bottom-up — same recurrence, different direction.**

| | Top-down (memo) | Bottom-up (table) |
|---|---|---|
| Shape | recursion + cache | loops filling a list |
| Order | driven by the calls | you choose it explicitly |
| Risk | recursion-depth limits | must order the loops correctly |
| When | recurrence is easy to write recursively | you want tight control / no recursion |

Both are DP. For the rest of this concept we lean on bottom-up tables, because the state design is easier to *see* when you draw the grid.

---

## 4. State Design — the Real Skill

The hard part of DP is never the loop; it is deciding **what a table cell means**. Answer three questions:

- **What do the axes index?** (e.g. "first `i` items" and "capacity `w`")
- **What does `dp[i][w]` store?** (e.g. "the max value achievable using the first `i` items within capacity `w`")
- **How does a cell transfer from smaller cells?** (the recurrence)

Get the *meaning* right and the recurrence usually writes itself. A vague cell definition is the source of nearly every DP bug.

### A first optimization recurrence: House Robber

Houses in a row hold `nums[i]` dollars; you cannot rob two adjacent houses. Let `dp[i]` = the most you can rob from houses `0..i`. At house `i` you either **skip** it (keep `dp[i-1]`) or **take** it (`nums[i] + dp[i-2]`, since `i-1` is now off-limits):

```python
def house_robber(nums):
    take, skip = 0, 0            # take = best incl. previous house, skip = best excl. it
    for x in nums:
        take, skip = skip + x, max(take, skip)
    return max(take, skip)
```

The cell meaning ("best up to here") makes the take/skip recurrence obvious. This "take it or leave it" shape is the seed of the knapsack.

---

## 5. 0-1 Knapsack — the Canonical 2-D DP

You have items, each with a `weight` and a `value`, and a bag that holds total weight `capacity`. Each item is taken **at most once** (that is the "0-1"). Maximize total value.

**State:** `dp[i][w]` answers “How much value can I carry from the **first `i` items** if my bag can hold up to `w`?” The bag can have unused room.

If the item fits, compare the total value if you pick it up with the total value if you leave it. Pick it up if that gives you more value. Otherwise, leave it. If you leave it, the earlier items still get the whole weight allowance. If you pick it up, set aside its weight first. Ask what the earlier items can give you with the room that's left, then add the value of the item in your hand.

**Recurrence:** for item `i` (weight `wt`, value `val`):

```
dp[i][w] = max(
    dp[i-1][w],                       # skip item i: same value as without it
    dp[i-1][w - wt] + val             # take item i: only if wt <= w
)
```

Both totals look at the previous row, `dp[i-1]`, because both questions are about the earlier items. The very first row is all zeros. With no items available, every weight allowance gives a total value of zero.

```python
def knapsack_2d(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        wt, val = weights[i - 1], values[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]                          # skip
            if wt <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - wt] + val)   # take
    return dp[n][capacity]
```

### 5.1 Collapsing to 1-D — and why RIGHT-TO-LEFT

Notice `dp[i][w]` only ever reads from **row `i-1`**. So we can keep a single row `dp[w]` and overwrite it in place, once per item. But the iteration direction is now load-bearing:

```python
def knapsack_1d(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for wt, val in zip(weights, values):
        for w in range(capacity, wt - 1, -1):     # RIGHT TO LEFT
            dp[w] = max(dp[w], dp[w - wt] + val)
    return dp[capacity]
```

**Why right-to-left?** Each slot is a card with the best value for that weight allowance. Say the current item weighs 2 and is worth 5. If you update the card for room 2 first, it now includes that item. When you get to the card for room 4, reading the fresh room-2 card and adding 5 would put the same item in the bag twice. Work from room 4 down toward room 2 so each smaller allowance still shows the answer from before this item. In the code, the earlier answer is `dp[w - wt]`.

### 5.2 The boolean cousin: Subset Sum

Sometimes you do not want max value — you want a yes/no: *can any subset reach exactly `target`?* Same 1-D right-to-left sweep, but the cell is a bool "is this sum reachable?":

```python
def subset_sum(nums, target):
    dp = [False] * (target + 1)
    dp[0] = True                              # the empty subset sums to 0
    for x in nums:
        for s in range(target, x - 1, -1):    # right to left, same reason as above
            if dp[s - x]:
                dp[s] = True
    return dp[target]
```

`dp[s]` becomes True if some earlier subset hit `s - x` and we now add `x`. The base case `dp[0] = True` says "zero is always reachable (take nothing)."

---

## 6. Two-Dimensional STATE (not just a 2-D table)

Picture standing on a snowy tile and deciding what you can do next. Your position tells you where you could land, and your boots tell you how far you can step and how deep the snow can be. You need both pieces of information to make the next decision. Knapsack also tracks two pieces of information. Here, a choice can change either coordinate while keeping the other one fixed.

The reference problem (Snow Boots) is the archetype: you cross a row of snowy tiles wearing boots. State is `(boot, tile)`: `dp[b][t]` = "can I be standing on tile `t` while wearing boot `b`?" From a reachable `(b, t)` there are **two kinds of move**:

- **Same boot, step forward** along the tiles (move within the row: `t → t+1 … t+step`), allowed only onto tiles shallow enough for the current boot.
- **Switch to a later boot** at the same tile (move across boots: `b → b'`), allowed only if the new boot can stand on the current tile.

```python
def can_reach_end(tiles, boots):
    # tiles[t] = snow depth; boots[b] = (depth_tolerance, max_step)
    N, B = len(tiles), len(boots)
    dp = [[False] * N for _ in range(B)]
    dp[0][0] = True                                    # start: boot 0 on tile 0
    for b in range(B):
        depth, step = boots[b]
        for t in range(N):
            if not dp[b][t] or tiles[t] > depth:       # unreachable, or boot can't stand here
                continue
            for nxt in range(t + 1, min(N, t + step + 1)):   # move 1: step forward
                if tiles[nxt] <= depth:
                    dp[b][nxt] = True
            for nb in range(b + 1, B):                        # move 2: switch to a later boot
                if boots[nb][0] >= tiles[t]:
                    dp[nb][t] = True                          # now reachable with the new boot
    return any(dp[b][N - 1] for b in range(B))
```

(In the exercise you will return the *smallest* boot index that reaches the end, not just a bool.) The key mental shift: with two state variables, **each cell fans out to several successors along different axes**, and you fill the table in an order (`b` outer, `t` inner) that guarantees a cell is finalized before anything reads it.

---

## When to Use This

Reach for DP when you see:

- **"In how many ways..."** / "count the paths / arrangements" → counting DP (add subproblems). *(§1–§4: stairs, grid paths.)*
- **"Maximum / minimum total ... subject to a constraint"** where each element is a **take-it-or-leave-it** choice → optimization DP / knapsack. *(§4–§5.)*
- **"Can we hit exactly / partition into ..."** → boolean reachability DP (subset sum). *(§5.2.)*
- Your brute force is "try every combination" and it is **exponential**, but choices at each step **overlap** (the same partial state recurs) → cache the state. *(§1.)*
- The situation has **two changing quantities** that both drive the decision (which boot AND which tile; which item AND remaining capacity) → 2-D state DP. *(§6.)*

If you can phrase the answer as "the best/count over a choice at step `i`, given the best/count for smaller steps," it is a DP.

---

## Worked Examples

### Example 1 — Level 1: Climbing Stairs

**Problem:** You climb a staircase of `n` steps taking 1 or 2 steps at a time. How many distinct ways to reach the top? (`n = 0` → 1 way: stand still.)

**Thinking:** Think about your last move onto a step. Every route came from either one step below or two steps below. Add those two counts because a route has only one last move. At step 0, standing still is one route.

```python
def climbing_stairs(n: int) -> int:
    if n <= 1:
        return 1
    dp = [0] * (n + 1)
    dp[0], dp[1] = 1, 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]
```

**Trace** for `n = 4`: `dp = [1, 1, 2, 3, 5]` → **5** ways.

**Complexity:** O(n) time, O(n) space (O(1) if you keep only the last two).

---

### Example 2 — Level 2: Unique Grid Paths

**Problem:** A robot at the top-left of an `m × n` grid moves only right or down. How many paths reach the bottom-right?

**Thinking:** At a street corner, ask which direction you came from. If the robot moves only right or down, it could have come from above or from the left, so add the two route counts. Along the top and left edges there is only one straight route.

```python
def unique_paths(m: int, n: int) -> int:
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    return dp[m - 1][n - 1]
```

**Trace** for `3 × 3`: the filled grid is
```
1 1 1
1 2 3
1 3 6
```
→ **6** paths.

**Complexity:** O(m·n) time and space.

---

### Example 3 — Level 3: Subset Sum

**Problem:** Given positive integers `nums` and a `target`, can some subset sum to exactly `target`?

**Thinking:** Treat each number as a price tag you can pick up once. If you could make 4 before reaching the tag worth 5, picking it up lets you make 9. Keep the old totals too, since you can leave the new tag on the table.

```python
def subset_sum(nums: list[int], target: int) -> bool:
    if target < 0:
        return False
    dp = [False] * (target + 1)
    dp[0] = True
    for x in nums:
        for s in range(target, x - 1, -1):
            if dp[s - x]:
                dp[s] = True
    return dp[target]
```

**Trace** for `nums=[3,4,5,2]`, `target=9`: after 3 → {0,3}; after 4 → {0,3,4,7}; after 5 → {0,3,4,5,7,8,9}. The tag worth 5 makes 9 reachable using 4 + 5. The final tag gives another way to reach 9, using 3 + 4 + 2.

**Why right-to-left again?** Left-to-right would let `dp[s-x]` be a value we set *this same iteration*, letting us reuse `x` twice — turning "subset" into "with repetition." Right-to-left keeps `dp[s-x]` frozen at the previous item's state.

**Complexity:** O(n · target) time, O(target) space.

---

## Quick Reference

> Every block below was explained in a section above — this is only a recap.

### The three-step recipe (bottom-up)

```
1. State:      define what dp[...] MEANS (axes + cell value)      §4
2. Recurrence: how a cell is built from smaller cells             §4
3. Base cases: the smallest known answers + fill order            §3
```

### Top-down memoization (§2)

```python
def solve(state, cache):
    if state in base_cases: return known_value
    if state in cache:      return cache[state]
    cache[state] = combine(solve(smaller_a, cache), solve(smaller_b, cache))
    return cache[state]
```

### Counting recurrence — stairs / grid paths (§1, Examples 1–2)

```python
dp[i]    = dp[i-1] + dp[i-2]          # 1-D count
dp[i][j] = dp[i-1][j] + dp[i][j-1]    # 2-D grid count
```

### Take-or-skip optimization — house robber (§4)

```python
take, skip = 0, 0
for x in nums:
    take, skip = skip + x, max(take, skip)
answer = max(take, skip)
```

### 0-1 knapsack, 1-D right-to-left (§5.1)

```python
dp = [0] * (capacity + 1)
for wt, val in zip(weights, values):
    for w in range(capacity, wt - 1, -1):     # RIGHT to LEFT: don't reuse an item
        dp[w] = max(dp[w], dp[w - wt] + val)
answer = dp[capacity]
```

### Boolean subset sum (§5.2, Example 3)

```python
dp = [False] * (target + 1); dp[0] = True
for x in nums:
    for s in range(target, x - 1, -1):        # RIGHT to LEFT
        if dp[s - x]: dp[s] = True
```

### 2-D state, transitions on both axes (§6)

```python
dp = [[False] * N for _ in range(B)]
dp[0][0] = True
for b in range(B):
    for t in range(N):
        if not dp[b][t]: continue
        # move along axis 1 (forward on tiles) ...
        # move along axis 2 (switch to a later boot) ...
```
