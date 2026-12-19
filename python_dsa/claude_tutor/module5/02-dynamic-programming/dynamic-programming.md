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

The hard part of DP is never the loop; it is deciding **what a table cell means**.

Before you try to store an answer, ask what you would need to know to use it later. For example, while walking down a street, it matters how many houses you've considered. To plan a bag, you need both the items available and the weight the bag can carry. Those details identify which question you're answering. Together they are the **state**.

Get the *meaning* right and the recurrence usually writes itself. A vague cell definition is the source of nearly every DP bug.

### A first optimization recurrence: House Robber

You're a house robber walking down a street. The houses hold **$2, $7, $9, $3, and $1**. If you rob a house, you have to leave its immediate neighbors alone. How much can you collect?

We answer this one house at a time. At each house, compare two choices:

- **Take it:** add its value to the best plan from two houses earlier.
- **Skip it:** keep the best plan from all houses considered so far.

For example, at the third house, taking the $9 house allows us to include the $2 house but excludes the $7 house, for $11. Skipping the $9 house keeps the best plan through the first two houses, which is $7. We keep only the larger value, $11, and continue.

The recurrence for each house is `current = max(previous, two_houses_back + house_value)`. This means no two adjacent houses are taken, and each position is reached with a linear, left-to-right update of the two useful totals.

```python
def house_robber(house_values):
    # No houses can be robbed.
    if not house_values:
        return 0
    # With one house, taking it is always the best choice.
    if len(house_values) == 1:
        return house_values[0]

    # we start by considering the first two houses
    # Best plan through the first house:
    # take the house valuables
    prev2 = house_values[0]

    # Best plan through the second house:
    # take the larger of the first two houses.
    prev1 = max(house_values[0], house_values[1])

    # Process each remaining house once.
    for house in range(2, len(house_values)):
        # Taking this house uses the plan from two positions back.
        take = prev2 + house_values[house]
        # Skipping this house keeps the best plan through the previous house.
        skip = prev1
        # pick the best of the two plans
        curr = max(take, skip)

        # Advance one position while keeping the two latest totals.
        prev2 = prev1
        prev1 = curr

    # return the last best plan outcome
    return prev1
```

Here `prev2` and `prev1` describe the best plan through the street prefix ending two houses ago and one house ago, respectively. Each row below shows the two options considered at that house:

| Cash in this house | Best plan that robs this house | Best plan that leaves this house alone |
| --- | --- | --- |
| $2 | $0 + $2 = $2 | $0 |
| $7 | $0 + $7 = $7 | $2 |
| $9 | $2 + $9 = $11 | $7 |
| $3 | $7 + $3 = $10 | $11 |
| $1 | $11 + $1 = $12 | $11 |

At the $9 house, taking gives `2 + 9 = 11`, while skipping keeps the previous best plan of `7`. After $7, $9, $3, and $1 are considered, the final answer is **$12**, obtained by robbing the houses holding $2, $9, and $1.

---

## 5. 0-1 Knapsack — the Canonical 2-D DP

You have a bag that can hold **5 pounds**. One item weighs **2 pounds** and is worth **$5**. A second weighs **3 pounds** and is worth **$6**. You can pack each item once. What is the most value you can carry?

**State:** `dp[i][w]` answers “How much value can I carry from the **first `i` items** if my bag can hold up to `w`?” The bag can have unused room.

Consider the 3-pound, $6 item in a few bag capacities. In a **2-pound bag**, it does not fit, so the only choice is to skip it and keep the earlier plan worth $5. In a **3-pound bag**, taking it leaves no room and earns $6; skipping it keeps only the $5 plan. Taking wins.

In a **5-pound bag**, skipping the 3-pound item keeps the earlier plan for all 5 pounds, worth $5. Taking it leaves 2 pounds; the best earlier plan for those 2 pounds is worth $5, for a total of $5 + $6 = **$11**.

| Items considered | 0 lb | 1 lb | 2 lb | 3 lb | 4 lb | 5 lb |
| --- | --- | --- | --- | --- | --- | --- |
| None | 0 | 0 | 0 | 0 | 0 | 0 |
| First item only | 0 | 0 | 5 | 5 | 5 | 5 |
| Both items | 0 | 0 | 5 | 6 | 6 | 11 |

**Recurrence:** for item `i` (weight `wt`, value `val`):

```
dp[i][w] = max(
    dp[i-1][w],                       # skip item i: same value as without it
    dp[i-1][w - wt] + val             # take item i: only if wt <= w
)
```

Both totals look at the previous row, `dp[i-1]`, because both questions are about the earlier items. The very first row is all zeros. With no items available, every weight allowance gives a total value of zero.

```python
def knapsack_2d(item_weights, item_values, bag_capacity):
    n = len(item_weights)
    # value_table[i][w] is the best value for the first i items
    # with a bag capacity of w pounds.
    # The extra row and column supply the base case: with no items,
    # or with no bag capacity, the best value is zero.
    value_table = [[0] * (bag_capacity + 1) for _ in range(n + 1)]

    # Build the table row by row, starting after the zero-item base case.
    for item_index in range(1, n + 1):
        item_list_index = item_index - 1
        item_weight = item_weights[item_list_index]
        item_value = item_values[item_list_index]

        for weight_limit in range(bag_capacity + 1):
            # If this item is too heavy, it cannot be taken.
            # for this new bag, we keep the best existing items combination
            if item_weight > weight_limit:
                value_table[item_index][weight_limit] = value_table[item_index - 1][weight_limit]
            else:
                # If the item is not too heavy
                # Compare taking this item with keeping the best previous plan.
                # After taking it, the previous row supplies the best result for the remaining weight.
                # keep the best plan
                weight_left = weight_limit - item_weight
                value_table[item_index][weight_limit] = max(
                    value_table[item_index-1][weight_left] + item_value,
                    value_table[item_index-1][weight_limit]
                )

    # This cell considers every item and uses the full bag capacity.
    return value_table[n][bag_capacity]
```

For two items and a 5-pound bag, there are **three rows** numbered 0–2 and **six columns** numbered 0–5. The `+ 1` in each size makes room for the zero entry. The last cell is `value_table[2][5]`, which holds 11.

### 5.1 Collapsing to 1-D — and why RIGHT-TO-LEFT

Notice `value_table[item_index][weight_limit]` only ever reads from **row `item_index-1`**. So we can keep a one-dimensional array `value_table[weight_limit]` and overwrite it in place, once per item. But the iteration direction is now load-bearing:

```python
def knapsack_1d(weights, values, capacity):
    # value_table[w] is the best value for a bag that can hold w pounds.
    value_table = [0] * (capacity + 1)

    for item_weight, item_value in zip(weights, values):
        # Sweep right-to-left so weight_limit - item_weight still reflects
        # earlier items, not the current item.
        for weight_limit in range(capacity, item_weight - 1, -1):
            # Skip: keep value_table[weight_limit].
            # Take: use value_table[weight_limit - item_weight] + item_value.
            value_table[weight_limit] = max(
                value_table[weight_limit],
                value_table[weight_limit - item_weight] + item_value
            )
    return value_table[capacity]
```

**Why right-to-left?** Each array slot is a card with the best value for that weight allowance. Say the current item weighs 2 and is worth 5. Work from room 5 down toward room 2. At room 4, reading `value_table[4 - 2]`, which is `value_table[2]`, gives the best value for earlier items with 2 pounds of room left. Add the current item's $5 value to that result.

Processing right-to-left ensures the `value_table[weight_limit - item_weight]` card is still from before the current item. If we processed left-to-right, a small card could include the current item before the larger-card calculation used it, effectively allowing the item to be taken more than once.

### 5.2 The boolean cousin: Subset Sum

Sometimes you do not want max value — you want a yes/no: *can any subset reach exactly `target`?* Same 1-D right-to-left sweep, but the cell is a bool "is this sum reachable?":

Lay out price tags worth **3, 4, 5, and 2**. Can you pick some of them to make exactly **9**?

 Draw one checkbox per possible total. When you pick up the 5, look for a mark at 4. If you already knew how to make 4, this new tag lets you make 9. Keep the old marks too, because every tag is optional.

```python
def subset_sum(nums, target):
    dp = [False] * (target + 1)  # One checkbox for each total through the target.
    dp[0] = True  # You can make zero by choosing nothing.
    for x in nums:
        # Try the bigger totals first so a tag can't help itself get counted twice.
        for s in range(target, x - 1, -1):
            if dp[s - x]:  # Could the earlier tags make what is left after adding x?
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
    dp = [[False] * N for _ in range(B)]  # One row of tile checkboxes per boot.
    dp[0][0] = True  # Start on the first tile wearing the first pair.
    for b in range(B):
        depth, step = boots[b]
        for t in range(N):
            if not dp[b][t] or tiles[t] > depth:       # unreachable, or boot can't stand here
                continue
            for nxt in range(t + 1, min(N, t + step + 1)):   # move 1: step forward, for each step distance
                if tiles[nxt] <= depth:
                    dp[b][nxt] = True
            for nb in range(b + 1, B):                        # move 2: switch to a later boot, check if you can switch boots
                if boots[nb][0] >= tiles[t]:
                    dp[nb][t] = True                          # now reachable with the new boot
    return any(dp[b][N - 1] for b in range(B))  # True if the last tile is reachable in any boot row
```

Take snow depths `[0, 3, 3, 1, 5, 0]` and boots `[(3, 1), (1, 2)]`. In the first pair, walk one tile at a time to tile 3. You can't land on tile 4 because its snow is 5 deep. Switch boots at tile 3, where the snow is only 1 deep, then step directly to tile 5. You check the depth where you land. The deep tile you step over is fine.

The walk in the first pair puts marks farther along its row. Changing boots marks the second row at tile 3. The scan still has that row ahead of it, so it can use the new mark to reach tile 5. The example returns `True`. The exercise asks for the earliest pair in the given boot order that can finish, which here is index 1.s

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
