# Recursion Basics

> **Module 3 — Topic 1**
> Prerequisites: Complexity Analysis, Lists & Strings (Module 1), Dict & Set (Module 2)

---

## The Core Idea

**Recursion** is when a function solves a problem by calling *itself* on a smaller
version of the same problem. You describe the answer for the current input in
terms of the answer for a slightly smaller input, and you say where the shrinking
stops. That's it — a rule for shrinking, plus a place to stop.

Recursion is the right tool when a problem **breaks down into smaller copies of
itself**: "the factorial of `n` is `n` times the factorial of `n-1`", "the number
of paths from here is the sum of the paths from each place I can step to".

---

## 1. The Two Parts Every Recursion Needs

Every recursive function has exactly two kinds of case:

1. **Base case** — the smallest input, where the answer is known directly with no
   further recursion. This is the *stop* sign.
2. **Recursive case** — the answer expressed in terms of a *smaller* subproblem,
   which you get by calling the function again.

```python
def factorial(n: int) -> int:
    if n == 0:            # base case: 0! is defined as 1
        return 1
    return n * factorial(n - 1)   # recursive case: n! = n * (n-1)!
```

Read `factorial(3)` out loud: "3 times factorial of 2", and `factorial(2)` is "2
times factorial of 1", and so on until `factorial(0)` returns `1` with no further
call. **The base case is what makes recursion terminate.** Forget it (or write a
recursive call that doesn't move toward it) and you get infinite recursion —
Python stops you with a `RecursionError`.

**The two questions to always answer:**

- *What is the smallest input, and what is its answer?* → base case
- *If I already had the answer for a smaller input, how would I build mine?* →
  recursive case

You do **not** trace the whole thing in your head. You trust that the recursive
call returns the right answer for the smaller input (this leap of faith is
sometimes called the "recursive contract"), and you only write the one step that
combines it.

---

## 2. The Call Stack — How Recursion Actually Runs

Each function call gets its own **stack frame**: a private box holding that call's
arguments and local variables. When `factorial(3)` calls `factorial(2)`, the frame
for `factorial(3)` is *paused* and kept on a stack; a fresh frame for
`factorial(2)` runs on top. Calls **push** frames; returns **pop** them.

```
call factorial(3)
  push factorial(3)          n=3, waiting on factorial(2)
    push factorial(2)        n=2, waiting on factorial(1)
      push factorial(1)      n=1, waiting on factorial(0)
        push factorial(0) -> returns 1        (base case, pop)
      factorial(1) = 1 * 1 = 1                 (pop)
    factorial(2) = 2 * 1 = 2                    (pop)
  factorial(3) = 3 * 2 = 6                      (pop)
returns 6
```

The stack **deepens** as calls push, then **unwinds** as each returns and its
result flows back into the paused frame above it. The maximum depth is how many
frames are stacked at once — here 4. Python caps this depth (default ~1000); very
deep recursion raises `RecursionError`. For the problems in this module, depth
stays small.

**Complexity intuition:** the number of *frames* over the whole run is the time
cost; the *maximum depth* at any instant is the extra space cost. `factorial(n)`
makes `n` calls (**O(n)** time) and reaches depth `n` (**O(n)** stack space).

---

## 3. Shrinking Toward the Base Case

The recursive call must always move *closer* to the base case, or you never stop.
Common ways to shrink:

| Shrink move | Example | Base case |
|-------------|---------|-----------|
| Subtract 1 from a number | `factorial(n-1)`, `power(b, e-1)` | `n == 0` |
| Drop a digit | `sum_of_digits(n // 10)` | `n < 10` |
| Peel both ends of a string | `is_palindrome(s[1:-1])` | `len(s) <= 1` |
| Move one step in a grid | `count_paths(r-1, c)` | reached the goal |

**Sum of digits** — chip one digit off the end each call:

```python
def sum_of_digits(n: int) -> int:
    if n < 10:                       # base case: a single digit is its own sum
        return n
    return n % 10 + sum_of_digits(n // 10)   # last digit + sum of the rest
```

`n % 10` is the last digit; `n // 10` removes it. `1234` → `4 + sum_of_digits(123)`
→ `4 + 3 + sum_of_digits(12)` → … → `4+3+2+1 = 10`.

**Palindrome check** — peel one character off *each* end:

```python
def is_palindrome(s: str) -> bool:
    if len(s) <= 1:          # base case: '' and single chars read the same both ways
        return True
    if s[0] != s[-1]:        # ends disagree -> not a palindrome, stop early
        return False
    return is_palindrome(s[1:-1])   # ends match -> recurse on the middle
```

`s[1:-1]` drops the first and last characters, so the string shrinks by 2 each
call and reaches length 0 or 1. Notice two ways to stop: the `len <= 1` success
base case, and the `s[0] != s[-1]` early failure.

---

## 4. Tree Recursion — More Than One Recursive Call

So far each call made **one** recursive call (a straight line down the stack).
**Tree recursion** is when a single call makes **two or more** recursive calls,
so the calls branch out like a tree.

**Climbing stairs** — you can take 1 or 2 steps at a time; how many distinct ways
to climb `n` stairs? From the bottom your first move is either a 1-step (leaving
`n-1` to climb) or a 2-step (leaving `n-2`). Those are the only options and they
don't overlap, so:

```python
def count_stairs(n: int) -> int:
    if n < 0:            # overshot the top: this path doesn't count
        return 0
    if n == 0:           # landed exactly on top: one complete way
        return 1
    return count_stairs(n - 1) + count_stairs(n - 2)   # two branches, summed
```

The recurrence `ways(n) = ways(n-1) + ways(n-2)` is the Fibonacci pattern. The two
recursive calls make the call *tree* branch:

```
              count_stairs(4)
             /              \
     count_stairs(3)      count_stairs(2)
       /      \             /      \
   cs(2)     cs(1)       cs(1)    cs(0)
   /   \
 cs(1) cs(0)
```

**Why we "sum" the branches:** each branch counts a *disjoint* set of ways (ways
that start with a 1-step vs. ways that start with a 2-step), so the total is their
sum. Whenever a problem asks "how many ways / how many total" and each first move
leads to an independent subproblem, you **sum the recursive results**.

**Cost warning:** plain tree recursion can be exponential — `count_stairs(n)`
makes about `2^n` calls because it recomputes the same subproblems (e.g.
`count_stairs(2)` above appears twice). That's fine for small `n`; making it fast
by *caching* repeated subproblems is a later topic (memoization, Module 5).

---

## 5. Tree Recursion on a Grid — Counting Paths

The path-counting idea generalizes to 2D. Count the paths from the top-left
`(0,0)` to the bottom-right `(R-1, C-1)` of a grid, moving only **down** or
**right**. From any cell, every path either steps down or steps right, so the
paths through this cell are the paths from the cell below plus the paths from the
cell to the right:

```python
def count_grid_paths(rows: int, cols: int) -> int:
    if rows == 1 or cols == 1:   # base case: only one straight path along an edge
        return 1
    return count_grid_paths(rows - 1, cols) + count_grid_paths(rows, cols - 1)
```

When there is only one row (or one column) left, there is exactly one way to walk
the rest (straight along the edge) — that's the base case. Otherwise sum the two
branches: shrink a row (step down) or shrink a column (step right).

**Adding obstacles** is one small wrinkle: pass explicit coordinates, return `0`
for a blocked or out-of-bounds cell (a "dead" branch contributes nothing to the
sum), and use the goal cell as the base case:

```python
def count_paths(grid: list[list[int]]) -> int:
    R, C = len(grid), len(grid[0])
    def walk(r: int, c: int) -> int:
        if r >= R or c >= C or grid[r][c] == 1:   # off-grid or blocked -> dead end
            return 0
        if r == R - 1 and c == C - 1:             # reached the goal -> one path
            return 1
        return walk(r + 1, c) + walk(r, c + 1)    # step down + step right
    return walk(0, 0)
```

Defining `walk` *inside* `count_paths` lets it read `grid`, `R`, and `C` directly
(a **closure**) instead of passing them through every call — a pattern you'll see
constantly in the next two topics.

---

## When to Use This

Reach for recursion when you see:

- **A definition that refers to itself** — "n! = n·(n-1)!", "the total is this
  step plus the total of the rest" → base case + recursive case (§1).
- **A problem that shrinks by a fixed move** — minus one, drop a digit, peel the
  ends, step one cell → §3.
- **"How many ways / how many total" where each first choice leads to an
  independent subproblem** → tree recursion, **sum the branches** (§4).
- **Counting routes through a grid** with a small number of moves per cell → grid
  tree recursion; blocked/out-of-bounds returns `0` (§5).

---

## Worked Examples

### Example 1 — Level 1: Integer Power

**Problem:** Compute `base ** exp` for `exp >= 0`, using recursion (not `**`).

**Thinking:** To multiply three copies of 2, hold onto one 2 and ask for the product of the other two. Each call sets one copy aside. When there are no factors left, return 1 so the waiting calls can multiply their factors back in.

```python
def power(base: int, exp: int) -> int:
    if exp == 0:
        return 1
    return base * power(base, exp - 1)
```

**Trace** `power(2, 3)`: `2 * power(2,2)` = `2 * (2 * power(2,1))` =
`2 * 2 * (2 * power(2,0))` = `2 * 2 * 2 * 1 = 8`.

**Complexity:** O(exp) time (one call per unit of exponent), O(exp) stack depth.

---

### Example 2 — Level 2: Count Down to a List

**Problem:** Return the list `[n, n-1, ..., 1, 0]` built by recursion.

**Thinking:** Imagine lining up cards in countdown order. Keep the first card in your hand while the smaller countdown gets arranged. On the way back up, put your card in front of that row. Below zero there are no cards left to arrange.

```python
def countdown(n: int) -> list[int]:
    if n < 0:                      # base case: nothing left to add
        return []
    return [n] + countdown(n - 1)  # current value, then the rest
```

**Trace** `countdown(2)`: `[2] + countdown(1)` = `[2] + ([1] + countdown(0))` =
`[2] + [1] + ([0] + countdown(-1))` = `[2] + [1] + [0] + [] = [2, 1, 0]`.

**Complexity:** O(n) calls; each `[n] + ...` copies the growing list, so O(n²)
time overall, O(n) depth. (The point here is the *shape* of the recursion, not
the fastest way to build a list.)

---

### Example 3 — Level 3: Count Ways to Make an Amount

**Problem:** Using unlimited 1- and 2-unit coins, how many *ordered* sequences of
coins sum exactly to `amount`? (Paying `1` then `2` is different from `2` then
`1`.)

**Thinking:** Pick the first coin. Paying with a 1 leaves a different set of sequences from paying with a 2, so add their counts. An exact payment finishes one sequence. Paying too much makes that branch worth zero.

```python
def count_ways(amount: int) -> int:
    if amount < 0:      # overshot -> this sequence is invalid
        return 0
    if amount == 0:     # paid the exact amount -> one valid sequence
        return 1
    return count_ways(amount - 1) + count_ways(amount - 2)
```

**Trace** `count_ways(3)`: `count_ways(2) + count_ways(1)` = `(count_ways(1)+
count_ways(0)) + count_ways(1)` = `((1)+(1)) + (1)` … working it out gives `3`
(the sequences `1+1+1`, `1+2`, `2+1`).

**Complexity:** O(2^amount) time (branching tree with repeated subproblems),
O(amount) stack depth. Small inputs only.

---

## Quick Reference

> Every block below was explained in a section above — this is just the recap.

### The recursion skeleton (§1)

```python
def f(input):
    if <smallest input>:          # BASE CASE — answer known directly, no recursion
        return <known answer>
    return <combine f(smaller input)>   # RECURSIVE CASE — must shrink toward base
```

### Ways to shrink toward the base case (§3)

```python
f(n - 1)          # subtract one
f(n // 10)        # drop the last digit   (n % 10 is that digit)
f(s[1:-1])        # peel both ends of a string
walk(r + 1, c)    # step one cell in a grid
```

### Tree recursion — sum disjoint branches (§4, §5)

```python
# "how many ways / how many total", each first move independent
def ways(n):
    if n < 0:  return 0      # invalid / overshoot branch contributes nothing
    if n == 0: return 1      # one complete way
    return ways(n - 1) + ways(n - 2)   # sum the branches

# grid path counting (down/right), blocked or off-grid -> 0
def walk(r, c):
    if r >= R or c >= C or grid[r][c] == 1: return 0
    if r == R - 1 and c == C - 1:           return 1
    return walk(r + 1, c) + walk(r, c + 1)
```

### Cost rule of thumb (§2)

- **Single recursive call** (straight line): O(n) time, O(n) stack depth.
- **Two+ calls with no caching** (branching tree): can be O(2^n) time; depth is
  the longest root-to-base path.
