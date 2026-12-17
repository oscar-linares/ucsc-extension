# Stack and Queue

> **Module 4 — Topic 1**
> Prerequisites: Lists & Strings (Module 1), `dict` (Module 2), BFS with a `visited` set (Module 3 flood fill)

---

## The Core Idea

A **stack** and a **queue** are both just "a list you only touch from the ends," but they differ in *which* end. A **stack** is Last-In-First-Out (LIFO): the last thing you put on is the first thing you take off — like a stack of plates. A **queue** is First-In-First-Out (FIFO): the first thing you put in is the first thing you take out — like a line at a coffee shop. Choosing the right one turns many "process things in a certain order" problems into a few lines of code.

---

## 1. The Stack — LIFO with a Plain `list`

You already know Python lists. A stack *is* a list where you only ever use two operations:

```python
stack = []
stack.append(x)   # PUSH: add x to the top          — O(1)
top = stack.pop() # POP: remove & return the top    — O(1)
stack[-1]         # PEEK: look at the top, don't remove
not stack         # is the stack empty? (True when empty)
```

`list.append` and `list.pop()` (no index) both act on the **end** of the list, and both are O(1). That end is the "top" of the stack.

```
push 1    push 2    push 3    pop -> 3   pop -> 2
[1]       [1,2]     [1,2,3]   [1,2]      [1]
                       ^top
```

The defining property: **the most recently pushed item is the first one popped.** Whenever a problem has a "most recent unmatched / last seen / innermost" flavor, that is a stack.

### The `while stack:` drain loop

The idiom for processing a stack until it is empty:

```python
while stack:            # keeps going until the stack is empty
    item = stack.pop()
    ...
```

`while stack:` is `True` while the list is non-empty and becomes `False` the instant it empties — no length bookkeeping needed.

---

## 2. Stack Application: Bracket Matching

The classic stack problem: are the brackets in a string balanced? Read left to right. Every **opening** bracket is a promise that must be closed later; push it. Every **closing** bracket must match the *most recent* unclosed opener — exactly the thing on top of the stack.

### Single bracket type

With only `(` and `)` you do not even need a stack — a running counter works, because there is only one kind of opener:

```python
def is_balanced(s: str) -> bool:
    balance = 0
    for c in s:
        if c == "(":
            balance += 1
        else:
            balance -= 1
            if balance < 0:      # a ')' with no matching '(' before it
                return False
    return balance == 0          # leftover '(' means unbalanced
```

The `balance < 0` check catches `")("` — a close arriving before any open. The final `balance == 0` catches `"(("` — opens that never closed.

### Multiple bracket types — now you need the stack

With `()`, `[]`, and `{}` mixed, a counter is not enough: `"([)]"` has equal counts but is still wrong because the brackets *cross*. You must remember the exact opener each closer has to match, in order. That "remember the most recent opener" is the stack:

```python
def valid_brackets(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}   # closer -> its opener
    stack = []
    for c in s:
        if c in "([{":
            stack.append(c)                  # remember this opener
        else:                                # c is a closer
            if not stack or stack[-1] != pairs[c]:
                return False                 # nothing to match, or wrong opener
            stack.pop()                      # matched: discard the opener
    return not stack                         # leftover openers = unbalanced
```

Walk `"([)]"`: push `(`, push `[`, then `)` needs `(` on top but sees `[` → `False`. The stack is what makes the crossing detectable — the counter version cannot see it. (The `pairs` dict is the Module 2 mapping trick.)

---

## 3. Stack Application: Evaluating Reverse Polish Notation

Reverse Polish Notation (RPN) writes the operator *after* its operands: `3 4 +` means `3 + 4`. It needs no parentheses, and it evaluates with a single stack. Scan left to right:

- a **number** → push it,
- an **operator** → pop the top two numbers, apply, push the result.

```python
def eval_rpn(tokens: list[str]) -> int:
    stack = []
    for t in tokens:
        if t in "+-*":
            b = stack.pop()          # second operand is popped FIRST
            a = stack.pop()          # first operand is popped SECOND
            if t == "+":
                stack.append(a + b)
            elif t == "-":
                stack.append(a - b)
            else:
                stack.append(a * b)
        else:
            stack.append(int(t))
    return stack[-1]                 # the single remaining value is the answer
```

The subtle part: order. For `["10", "2", "-"]` you pushed `10` then `2`, so you pop `b = 2` then `a = 10`, and compute `a - b = 8`. Popping in the other order would give `2 - 10`. **The second operand comes off the stack first** — that is the LIFO property biting you if you forget it.

---

## 4. The Queue — FIFO with `collections.deque`

A queue serves items in arrival order. You *could* use a list, but `list.pop(0)` (remove from the front) is **O(n)** — Python has to shift every remaining element left. Instead use `collections.deque` ("deck"), a double-ended queue whose front operations are O(1):

```python
from collections import deque

q = deque()
q.append(x)       # ENQUEUE: add to the back    — O(1)
front = q.popleft() # DEQUEUE: remove from front — O(1)
q[0]              # peek at the front
not q             # is the queue empty?
```

| Operation | `list` | `deque` |
|-----------|--------|---------|
| add to back | `append` — O(1) | `append` — O(1) |
| remove from front | `pop(0)` — **O(n)** | `popleft` — **O(1)** |

Rule of thumb: **push and pop the same end → use a `list` as a stack. Push one end, pop the other → use a `deque` as a queue.**

```
enqueue A   enqueue B   enqueue C   popleft -> A   popleft -> B
[A]         [A,B]       [A,B,C]     [B,C]          [C]
 ^front                  ^back
```

### `deque` can also rotate — a circle of people

`deque` has a handy `rotate(-k)` that moves the first `k` items to the back in O(k). This models people standing in a circle. In the *Josephus* elimination game, `n` people stand in a circle and every `k`-th person is removed until none remain:

```python
def elimination_order(n: int, k: int) -> list[int]:
    circle = deque(range(1, n + 1))
    order = []
    while circle:
        circle.rotate(-(k - 1))   # bring the k-th person to the front
        order.append(circle.popleft())   # ...and remove them
    return order
```

`rotate(-(k-1))` steps `k-1` people from front to back, so the `k`-th person is now at the front, ready to be `popleft`-ed. This is a queue where survivors go to the back and the counted-out person leaves.

---

## 5. Queue Application: Breadth-First Search (BFS)

You already used BFS in Module 3's flood fill: a `deque` frontier plus a `visited` set explores a graph level by level. The same template works on any graph given as an adjacency `dict` (Module 2), not just a grid. To count how many nodes are reachable from a start node:

```python
def count_reachable(graph: dict, start) -> int:
    visited = {start}          # a set: O(1) "have I queued this?" checks
    queue = deque([start])
    while queue:
        node = queue.popleft()             # FIFO: closest nodes first
        for neighbor in graph.get(node, []):
            if neighbor not in visited:    # never enqueue a node twice
                visited.add(neighbor)
                queue.append(neighbor)
    return len(visited)
```

Two invariants make BFS correct and O(V + E):

- **Add to `visited` when you *enqueue*, not when you dequeue.** That guarantees each node enters the queue at most once (otherwise a node with two parents gets queued twice).
- `graph.get(node, [])` gives an empty neighbor list for nodes with no outgoing edges, so a sink node does not crash the loop.

To ask *"is there a node from which every other node is reachable?"* you simply run this BFS from each start and check whether `len(visited) == n`. That is a Bronze-level directed-reachability problem (USACO *Factory*) — small graphs make the "BFS from every node" cost acceptable.

---

## When to Use This

Reach for a **stack** when you see:

- **"most recent / last / innermost / undo"** → the LIFO order is the point.
- **matching or nesting** — brackets, tags, function calls → push openers, pop on close (§2).
- **evaluate an expression / postfix / operators on operands** → push operands, pop on operator (§3).
- you need to **reverse** the order of a stream.

Reach for a **queue** (`deque`) when you see:

- **"in the order they arrived / first come first served / process a line"** → FIFO (§4).
- **level-by-level exploration / shortest number of steps / reachable set** → BFS (§5).
- a **circle** where items cycle to the back (`rotate`) (§4).

If you catch yourself writing `list.pop(0)` in a loop, that is an O(n²) smell — switch to a `deque`.

---

## Worked Examples

### Example 1 — Level 1: Reverse With a Stack

**Problem:** Return a new list containing the elements of `items` in reverse order, using a stack.

**Thinking:** Lay the items down like a stack of cards. The last card you put down is on top, so taking one card at a time gives you the reverse order.

```python
def reverse_with_stack(items: list) -> list:
    stack = []
    for x in items:
        stack.append(x)
    result = []
    while stack:
        result.append(stack.pop())
    return result
```

**Trace** on `[1, 2, 3]`: push → `[1, 2, 3]`; drain pops `3`, `2`, `1` → `[3, 2, 1]`.

**Complexity:** O(n) time, O(n) space.

---

### Example 2 — Level 2: Balanced Parentheses

**Problem:** Given a string of only `(` and `)`, return `True` if every parenthesis is matched and correctly ordered.

**Thinking:** Imagine opening and closing identical boxes. A closer needs a box that is still open. If there is none, the sequence has already failed. When the line ends, every opened box must be closed.

```python
def is_balanced(s: str) -> bool:
    balance = 0
    for c in s:
        if c == "(":
            balance += 1
        else:
            balance -= 1
            if balance < 0:
                return False
    return balance == 0
```

**Trace** on `")("`: first `)` makes `balance = -1` → return `False`. On `"(()"`: balance ends at `1` ≠ 0 → `False`.

**Complexity:** O(n) time, O(1) space (the counter replaces the stack because there is only one bracket type).

---

### Example 3 — Level 3: Evaluate Postfix

**Problem:** Given a list of tokens in Reverse Polish Notation using `+`, `-`, `*`, return the integer result.

**Thinking:** Keep each unfinished number on a slip. When you see an operator, pick up the two latest slips. The one you picked up first goes on the right of the operation. In the example, that makes the last step 20 minus 2.

```python
def eval_rpn(tokens: list[str]) -> int:
    stack = []
    for t in tokens:
        if t in "+-*":
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b if t == "+" else a - b if t == "-" else a * b)
        else:
            stack.append(int(t))
    return stack[-1]
```

**Trace** on `["4", "5", "*", "2", "-"]`: push 4, push 5, `*` → pop 5, 4, push 20; push 2, `-` → pop 2, 20, push 18. Result `18`.

**Complexity:** O(n) time, O(n) space.

---

## Quick Reference

> Every block below was explained above — this is just the recap.

### Stack (LIFO) — a plain `list`

```python
stack = []
stack.append(x)      # push, O(1)                 — §1
x = stack.pop()      # pop the top, O(1)          — §1
stack[-1]            # peek                        — §1
while stack: ...     # drain until empty           — §1
```

### Queue (FIFO) — `collections.deque`

```python
from collections import deque
q = deque()
q.append(x)          # enqueue at back, O(1)      — §4
x = q.popleft()      # dequeue from front, O(1)   — §4
q.rotate(-k)         # move k items front->back    — §4
```

### Bracket matching (§2)

```python
pairs = {")": "(", "]": "[", "}": "{"}
stack = []
for c in s:
    if c in "([{":
        stack.append(c)
    elif not stack or stack.pop() != pairs[c]:
        return False
return not stack
```

### Evaluate RPN (§3)

```python
for t in tokens:
    if t in "+-*":
        b = stack.pop(); a = stack.pop()   # second operand first!
        stack.append(apply(a, t, b))
    else:
        stack.append(int(t))
```

### BFS reachability with a `deque` (§5)

```python
visited = {start}
queue = deque([start])
while queue:
    node = queue.popleft()
    for nb in graph.get(node, []):
        if nb not in visited:
            visited.add(nb)          # mark on ENQUEUE
            queue.append(nb)
```
