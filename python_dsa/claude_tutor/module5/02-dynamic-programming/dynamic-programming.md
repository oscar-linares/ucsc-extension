# Dynamic Programming

> **Module 5 — Concept 2**
> Prerequisites: recursion — base case / recursive case, the call stack, and memoization intuition (Module 3); lists and 2-D lists, loops, `float('-inf')` (Modules 1–2).

---

## The Core Idea

Imagine counting the ways to climb the last three steps of a staircase. The count is the same whether you got there by walking or jumping. Write it down once and read it back whenever the same question comes up.

That's the idea behind **dynamic programming (DP)**. Start with the answers you know right away, called **base cases**. Work out which earlier answers help with the next question. The rule for combining them is called the **recurrence**.

---

## 1. Overlapping Subproblems — Why Plain Recursion Is Slow

Imagine a numbered notebook. Page 0 has 0 and page 1 has 1. Every later page gets the sum of the previous two. If you ask for page 5 before filling the notebook, you first ask for page 4, which needs page 3. After page 4 is done, you still need page 3 to finish page 5.

```python
def fib(n):
    # Pages 0 and 1 already have their answers.
    if n <= 1:
        return n

    # Ask for the previous two pages and add their answers.
    return fib(n - 1) + fib(n - 2)
```

Both requests for `fib(3)` give 2. The second request repeats the same work because the first answer was never saved. These repeated questions are **overlapping subproblems**. As the page number grows, plain recursion can make exponentially many calls even though there is only one answer per page.

---

## 2. Top-Down DP (Memoization)

Treat the cache as a notebook shared by the recursive calls. The first time a call needs the answer to `fib(3)`, work it out and write it down. Every later call that asks for `fib(3)` can read that entry.

```python
def fib_memo(n, cache=None):
    # Open a fresh notebook for the first request. Pass it to the smaller calls.
    if cache is None:
        cache = {}
    if n <= 1:
        return n

    # Read a finished page before doing its arithmetic again.
    if n in cache:
        return cache[n]

    # Add the previous two pages and write this answer down before handing it back.
    result = fib_memo(n - 1, cache) + fib_memo(n - 2, cache)
    cache[n] = result
    return result
```

When the first request for page 3 finishes, the notebook has `{2: 1, 3: 2}`. Page 4 reads the saved 1 for page 2 and writes 3. The second request for page 3 can now read 2 immediately. Page 5 adds 3 + 2 and writes **5**. Pages 0 and 1 are already known, so the function answers those requests directly.

This is **top-down** because you start with the page you want and work back toward the given answers. Writing an answer down for later requests is **memoization**. For page n, it takes O(n) calls and O(n) space, including the active calls.

---

## 3. Bottom-Up DP (Tabulation)

Fill the same notebook in page order. Write 0 and 1 on the first two pages. Page 2 gets 1 + 0, page 3 gets 1 + 1, page 4 gets 2 + 1, and page 5 gets 3 + 2. By the time you need a page, both pages it reads are ready. This is **bottom-up tabulation**.

```python
def fib_dp(n):
    if n <= 1:
        return n
    # Make room for pages 0 through n and write the two given answers.
    dp = [0] * (n + 1)
    dp[0], dp[1] = 0, 1

    # Start at the first blank page and use the two already filled to its left.
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]

    # Read the page you originally came for.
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

Before you try to store an answer, ask what you would need to know to use it later. While walking down a street, it matters how many houses you've considered. To plan a bag, you need both the items available and the weight the bag can carry. Those details identify which question you're answering. Together they are the **state**.

### A first optimization recurrence: House Robber

You're a house robber walking down a street. The houses hold **$2, $7, $9, $3, and $1**. If you rob a house, you have to leave its immediate neighbors alone. How much can you collect?

At the third house, robbing it earns $9 and rules out the second house. You can add the $2 from the first house, for $11. If you leave the third house alone, the best plan through the first two houses is worth $7. Keep both totals as you move on. At the fourth house, you'll need the plan that leaves the third house alone if you want to rob the fourth.

```python
def house_robber(nums):
    # Before reaching any house, both plans have collected $0.
    take, skip = 0, 0
    for x in nums:  # x is the cash in this house.
        # Rob this house using the old plan that left its neighbor alone.
        # Or leave this house alone and keep the better of the old plans.
        # Python calculates both totals from the old take and skip before saving either one.
        take, skip = skip + x, max(take, skip)

    # The street is finished. Return whichever plan collected more.
    return max(take, skip)
```

Each row below shows what `take` and `skip` mean **after** processing that house. Both describe plans for the same stretch of street.

| Cash in this house | Best plan that robs this house | Best plan that leaves this house alone |
| --- | --- | --- |
| $2 | $0 + $2 = $2 | $0 |
| $7 | $0 + $7 = $7 | $2 |
| $9 | $2 + $9 = $11 | $7 |
| $3 | $7 + $3 = $10 | $11 |
| $1 | $11 + $1 = $12 | $11 |

At the $9 house, `skip + x` is 2 + 9. Here the old `skip` was the plan that left the $7 house alone. `max(take, skip)` compares the old plans worth 7 and 2 and keeps 7 for the option of leaving the $9 house alone. The final answer is **$12** from the houses holding $2, $9, and $1.

---

## 5. 0-1 Knapsack — the Canonical 2-D DP

You have a bag that can hold **5 pounds**. One item weighs **2 pounds** and is worth **$5**. A second weighs **3 pounds** and is worth **$6**. You can pack each item once. What is the most value you can carry?

**State:** `dp[i][w]` answers “How much value can I carry from the **first `i` items** if my bag can hold up to `w`?” The bag can have unused room.

Try the 3-pound item in a few different bags. In a **2-pound bag**, it's too heavy. Leave it behind and keep the earlier packing plan worth $5 for that bag. Then try the **3-pound bag**, where this item fits exactly. If it weighs **at or below** the bag's limit, compare the total value if you pick it up with the total value if you leave it. Pick it up if that gives you more value. Otherwise, leave it.

In a **5-pound bag**, leaving the 3-pound item gives the earlier items all 5 pounds, worth $5. Picking it up earns $6 and leaves 2 pounds. The best combination of earlier items for those 2 pounds is worth $5, for a total of **$11**.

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
def knapsack_2d(weights, values, capacity):
    n = len(weights)
    # Row 0 has no items available. Column 0 is a bag that can hold zero pounds.
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Row 1 is the first item round. That item's weight and value are at list index 0.
    for i in range(1, n + 1):
        wt, val = weights[i - 1], values[i - 1]
        for w in range(capacity + 1):  # Try each bag size from zero up to capacity.
            # Start with the earlier packing plan for this bag. Keep it if the item is too heavy.
            dp[i][w] = dp[i - 1][w]
            if wt <= w:
                # If it fits, compare that plan with packing this item and using the leftover
                # room for the best combination of earlier items.
                dp[i][w] = max(dp[i][w], dp[i - 1][w - wt] + val)

    # Read the plan with all items available and the full weight allowance.
    return dp[n][capacity]
```

For two items and a 5-pound bag, there are **three rows** numbered 0–2 and **six columns** numbered 0–5. The `+ 1` in each size makes room for the zero entry. The last cell is `dp[2][5]`, which holds 11.

### 5.1 Collapsing to 1-D — and why RIGHT-TO-LEFT

Notice `dp[i][w]` only ever reads from **row `i-1`**. So we can keep a single row `dp[w]` and overwrite it in place, once per item. But the iteration direction is now load-bearing:

```python
def knapsack_1d(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for wt, val in zip(weights, values):  # Read one item's weight and value together.
        # Start with the biggest bag. Stop after the smallest bag the item fits in.
        for w in range(capacity, wt - 1, -1):
            # Read the leftover allowance before this item can change it.
            dp[w] = max(dp[w], dp[w - wt] + val)
    return dp[capacity]
```

**Why right-to-left?** Each slot is a card with the best value for that weight allowance. Say the current item weighs 2 and is worth 5. If you update the card for room 2 first, it now includes that item. When you get to the card for room 4, reading the fresh room-2 card and adding 5 would put the same item in the bag twice. Work from room 4 down toward room 2 so each smaller allowance still shows the answer from before this item. In the code, the earlier answer is `dp[w - wt]`.

### 5.2 The boolean cousin: Subset Sum

Lay out price tags worth **3, 4, 5, and 2**. Can you pick some of them to make exactly **9**? Draw one checkbox per possible total. When you pick up the 5, look for a mark at 4. If you already knew how to make 4, this new tag lets you make 9. Keep the old marks too, because every tag is optional.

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
            for nxt in range(t + 1, min(N, t + step + 1)):   # move 1: step forward
                if tiles[nxt] <= depth:
                    dp[b][nxt] = True
            for nb in range(b + 1, B):                        # move 2: switch to a later boot
                if boots[nb][0] >= tiles[t]:
                    dp[nb][t] = True                          # now reachable with the new boot
    # Look down the last tile's column. One reachable pair of boots is enough.
    return any(dp[b][N - 1] for b in range(B))
```

Take snow depths `[0, 3, 3, 1, 5, 0]` and boots `[(3, 1), (1, 2)]`. In the first pair, walk one tile at a time to tile 3. You can't land on tile 4 because its snow is 5 deep. Switch boots at tile 3, where the snow is only 1 deep, then step directly to tile 5. You check the depth where you land. The deep tile you step over is fine.

The walk in the first pair puts marks farther along its row. Changing boots marks the second row at tile 3. The scan still has that row ahead of it, so it can use the new mark to reach tile 5. The example returns `True`. The exercise asks for the earliest pair in the given boot order that can finish, which here is index 1.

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
    # There is one way to stand still at step 0 and one way to reach step 1.
    if n <= 1:
        return 1
    dp = [0] * (n + 1)
    dp[0], dp[1] = 1, 1
    for i in range(2, n + 1):
        # Count the routes whose last move was one step or two steps.
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]  # Read the count for the top step.
```

For step 4, stepping up from step 3 extends each of the 3 routes to step 3. Jumping from step 2 extends each of the 2 routes to step 2. Step 4 has **5** routes, and the table reads `[1, 1, 2, 3, 5]`.

**Complexity:** O(n) time, O(n) space (O(1) if you keep only the last two).

---

### Example 2 — Level 2: Unique Grid Paths

**Problem:** A robot at the top-left of an `m × n` grid moves only right or down. How many paths reach the bottom-right?

**Thinking:** At a street corner, ask which direction you came from. If the robot moves only right or down, it could have come from above or from the left, so add the two route counts. Along the top and left edges there is only one straight route.

```python
def unique_paths(m: int, n: int) -> int:
    # Give the top and left edges their one straight route. The inside gets filled next.
    dp = [[1] * n for _ in range(m)]
    for i in range(1, m):
        for j in range(1, n):
            # Add the routes arriving from above and from the left.
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    return dp[m - 1][n - 1]  # Read the bottom-right square.
```

On a 3 × 3 grid, the center gets 1 + 1 routes. The bottom-right square gets 3 from above and 3 from the left. The filled grid reads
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
        return False  # These tags can only make nonnegative totals.
    dp = [False] * (target + 1)
    dp[0] = True  # Start with the amount you can make by picking nothing.
    for x in nums:
        for s in range(target, x - 1, -1):
            if dp[s - x]:  # Is the rest of this total possible using earlier tags?
                dp[s] = True
    return dp[target]  # Read the checkbox for the exact amount you wanted.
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
