# Flood Fill

> **Module 3 — Topic 3**
> Prerequisites: Module 1, Module 2, Recursion Basics and Recursive Backtracking
> (Module 3, Topics 1–2)

---

## The Core Idea

**Flood fill** spreads out from a starting cell to every cell reachable from it
through a chain of neighbors — exactly like the paint-bucket tool filling a
connected region, or water flooding across an island. It is recursion whose
"smaller subproblem" is *a neighbor*, and whose base cases are "off the edge",
"not part of this region", or "already visited". That last one — remembering where
you have been — is what stops the flood from bouncing back and forth forever.

Flood fill answers *connectivity* questions: how big is this blob, how many
separate blobs are there, are these two things connected, can this whole thing be
two-colored.

---

## 1. The Recursive Flood-Fill Template (a Grid)

Take a grid of `1`s (land) and `0`s (water). Starting from a land cell, visit
every land cell connected to it up/down/left/right. The recursion visits the
current cell, then recurses into each of the four neighbors that is in bounds,
is land, and has not been visited yet:

```python
def flood(grid, visited, r, c):
    visited[r][c] = True                     # mark BEFORE recursing (see §2)
    R, C = len(grid), len(grid[0])
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:   # up, down, left, right
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1 and not visited[nr][nc]:
            flood(grid, visited, nr, nc)
```

Three things gate the recursion, and **their order matters**:

1. **Bounds** — `0 <= nr < R and 0 <= nc < C`. This must come *first*: Python's
   `and` short-circuits, so the bounds check protects the `grid[nr][nc]` access
   from an `IndexError`. (Negative indices are especially sneaky — `grid[-1]`
   would silently read the *last* row instead of erroring, giving wrong answers.)
2. **Belongs to the region** — `grid[nr][nc] == 1` (a land cell).
3. **Not visited yet** — `not visited[nr][nc]`.

The `[(-1,0),(1,0),(0,-1),(0,1)]` list is the four **direction offsets** (row
delta, col delta). Looping over them is cleaner than writing four near-identical
`if` blocks, and makes it a one-line change to switch to 8-directional
connectivity if a problem ever needs diagonals.

---

## 2. Marking Visited — and Why "Before You Recurse"

Every flood fill needs to remember visited cells, or it recurses forever (cell A
recurses into neighbor B, which recurses back into A, …). Two common ways:

**A separate `visited` structure** — a 2-D boolean list for a grid, or a `set` of
coordinates. Leaves the original grid untouched:

```python
visited = [[False] * C for _ in range(R)]     # a fresh R x C grid of False
# ... or, for sparse / non-grid data:
visited = set()                               # then: visited.add((r, c)); (r, c) in visited
```

Beware the classic bug `[[False] * C] * R`, which makes `R` references to the
*same* row — writing one row writes them all. The comprehension above builds `R`
independent rows.

**Mutating the grid in place** — overwrite each visited land cell with water
(`grid[r][c] = 0`) so it will never be revisited. Saves memory but destroys the
input; only do it when you are allowed to.

**Mark visited BEFORE the recursive call, not after.** If you mark a cell only
*after* recursing into it, two neighbors can each queue the same cell before
either marks it, and you process it twice (or loop). Marking the instant you
arrive guarantees each cell is handled exactly once.

---

## 3. The Outer Scan — Counting Connected Components

One flood fill visits *one* region. To count *all* regions (connected
components), scan every cell; each time you meet an unvisited cell that belongs to
a region, that is a brand-new component — count it, then flood-fill to swallow the
rest of it so you don't count it again:

```python
def count_islands(grid):
    R, C = len(grid), len(grid[0])
    visited = [[False] * C for _ in range(R)]
    count = 0
    for i in range(R):
        for j in range(C):
            if grid[i][j] == 1 and not visited[i][j]:   # unvisited land = new island
                count += 1
                flood(grid, visited, i, j)              # absorb the whole island
    return count
```

The flood fill is the trick that lets a simple outer loop count components: after
`flood(i, j)` finishes, every cell of that component is marked, so the loop skips
right over them and only trips again on the *next* distinct component.

**To measure a region instead of just detecting it**, have the flood return a
size — `1` for the current cell plus the sizes returned by its recursive calls:

```python
def region_size(grid, visited, r, c):
    visited[r][c] = True
    R, C = len(grid), len(grid[0])
    size = 1                                   # count this cell
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1 and not visited[nr][nc]:
            size += region_size(grid, visited, nr, nc)   # add each neighbor's region
    return size
```

This is the same "sum the branches" idea from Topic 1 (§4), now over grid
neighbors. Tracking the maximum returned size across all components gives you the
largest region.

**Regions of arbitrary equal values:** if a "region" means *maximal group of
equal-valued cells* (not just `1`s), pass the region's value down and recurse only
into neighbors holding that same value: `grid[nr][nc] == grid[r][c]`. The outer
scan then starts a new region at every unvisited cell regardless of its value.

---

## 4. Flood Fill on a Graph (Adjacency), Not a Grid

A grid is just a graph where each cell's neighbors are the four around it. When the
connections are arbitrary — nodes joined by edges — store them as an **adjacency
map** (Module 2): `adj[u]` is the set of nodes directly connected to `u`. Flood
fill is identical; the only change is *where the neighbors come from*:

```python
def build_adj(n, edges):
    adj = {i: set() for i in range(n)}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)                 # undirected: link both directions
    return adj

def flood_graph(adj, visited, u):
    visited.add(u)                    # a set of visited nodes
    for w in adj[u]:                  # neighbors come from the adjacency map
        if w not in visited:
            flood_graph(adj, visited, w)
```

Counting connected components of a graph is the same outer-scan shape as §3: loop
over all nodes, and every unvisited node starts a new component that you flood to
absorb. There are no bounds to check here — `adj[u]` only ever contains real
nodes — so the single gate is `w not in visited`.

---

## 5. Two-Coloring While You Flood — Bipartite Check

Flood fill can *label* as it goes, not just mark. A graph is **bipartite** if you
can color every node one of two colors so that no edge joins two same-colored
nodes (think: split everyone into two teams with all conflicts across teams).
Flood the component assigning alternating colors; if you ever reach an
already-colored neighbor whose color clashes, it is not two-colorable:

```python
def is_bipartite(n, edges):
    adj = build_adj(n, edges)
    color = {}                             # node -> 0 or 1 (also acts as "visited")

    def flood(u, c):
        color[u] = c
        for w in adj[u]:
            if w not in color:
                if not flood(w, 1 - c):    # neighbor gets the opposite color
                    return False
            elif color[w] == c:            # neighbor already colored the SAME -> clash
                return False
        return True

    for i in range(n):                     # every component must be checkable
        if i not in color:
            if not flood(i, 0):
                return False
    return True
```

`1 - c` flips `0`↔`1`, giving neighbors the opposite color. The `color` dict does
double duty: "is this node in `color`?" is the visited test, and its value is the
assigned color. A `False` returned from any recursive call must be propagated
straight up (`if not flood(...): return False`) so one clash aborts the whole
search. This is the engine behind USACO *Decorate* (assigning two sign types
across a graph). Note that a graph with no odd-length cycle is always bipartite;
a triangle (a 3-cycle) is the smallest non-bipartite graph.

---

## 6. The BFS Variant — Flood With a Queue Instead of the Call Stack

Recursion uses the *call stack* to remember where to continue. On a huge region
(tens of thousands of cells in one blob) that stack can exceed Python's recursion
limit and raise `RecursionError`. The fix is to do the identical traversal
*iteratively* with an explicit **queue**, `collections.deque`: pop a cell, look at
its neighbors, enqueue the unvisited ones. Same cells visited, same result — the
work just rides a queue instead of the call stack.

```python
from collections import deque

def flood_bfs(grid, visited, sr, sc):
    R, C = len(grid), len(grid[0])
    visited[sr][sc] = True                 # mark ON ENQUEUE, not on dequeue (§2)
    queue = deque([(sr, sc)])
    while queue:
        r, c = queue.popleft()             # take the next cell to expand
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1 and not visited[nr][nc]:
                visited[nr][nc] = True     # mark the moment you enqueue it
                queue.append((nr, nc))
    # region fully visited when the queue empties
```

`deque` gives O(1) `popleft()` from the front and `append()` to the back (a plain
list's `pop(0)` is O(n)). Marking a cell *as you enqueue it* — never when you
dequeue — is the same rule as §2, and here it is essential: without it the same
cell gets enqueued by several neighbors before it is ever expanded. Use the
recursive version by default (it is shorter and clearer); reach for BFS when the
regions can be large enough to blow the recursion limit.

---

## 7. Labeling Components for Fast Queries

When a problem asks many questions about connectivity — "are `a` and `b` in the
same region?" — flooding fresh for each question is wasteful. Instead, flood
**once** and stamp every node with an integer **component id**: all nodes in the
same component get the same id. Then any "same region?" question is a single O(1)
comparison, `comp[a] == comp[b]`.

```python
def label_components(n, edges):
    adj = build_adj(n, edges)
    comp = [-1] * n                        # comp[node] = which component, -1 = unlabeled
    cid = 0
    for i in range(n):
        if comp[i] == -1:
            stack = [i]                    # (iterative flood; recursion works too)
            comp[i] = cid
            while stack:
                u = stack.pop()
                for w in adj[u]:
                    if comp[w] == -1:
                        comp[w] = cid
                        stack.append(w)
            cid += 1
    return comp
```

You can also *bake extra information into the id's sign or value* while labeling —
for example, give components of one type positive ids and the other type negative
ids, so the sign alone tells you the type without a second lookup. That signed-id
trick is how USACO *Milk Visits* (Silver) answers each query in O(1): the tree
splits into single-breed components, and a path between two farms passes a farm of
the wanted breed unless both endpoints sit in same-breed components of the *other*
breed.

---

## When to Use This

Reach for flood fill when you see:

- **"How big is this blob / region / island?"** → flood one cell, return a size
  (§3).
- **"How many separate blobs / islands / regions / groups?"** → outer scan +
  flood each (§3).
- **"Are these two cells/nodes connected? / is everything connected?"** → flood
  from one, check what got visited (§3, §4).
- **Connections are arbitrary edges, not a grid** → adjacency map, same flood
  (§4).
- **"Split into two groups with no internal conflict"** → two-coloring / bipartite
  (§5).
- **Many connectivity questions on a fixed structure** → label components once,
  compare ids (§7).
- **The region could be enormous** (recursion-limit risk) → BFS with `deque` (§6).

---

## Worked Examples

### Example 1 — Level 1: Paint Bucket

**Problem:** Given a grid, a start cell `(sr, sc)`, and a `new_value`, recolor the
whole connected region of cells that share the start cell's value to `new_value`,
and return the grid. (If the start already holds `new_value`, return it
unchanged.)

**Thinking:** Imagine clicking a paint bucket on a patch of one color. Recolor each square as soon as you reach it, then follow its four sides to any square still wearing the starting color. The new color doubles as your visited mark. If the two colors are already equal, you can return immediately.

```python
def flood_paint(grid, sr, sc, new_value):
    R, C = len(grid), len(grid[0])
    old = grid[sr][sc]
    if old == new_value:
        return grid                        # nothing to do; also prevents infinite loop
    def fill(r, c):
        grid[r][c] = new_value             # recolor = mark visited
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == old:
                fill(nr, nc)
    fill(sr, sc)
    return grid
```

**Trace** on `[[1,1,0],[1,0,0]]`, start `(0,0)`, `new_value=9`: fills `(0,0)`,
`(0,1)`, `(1,0)` → `[[9,9,0],[9,0,0]]`.

**Complexity:** O(R·C) — each cell is recolored at most once.

---

### Example 2 — Level 2: Reachable Open Cells

**Problem:** A maze grid uses `0` for open and `1` for wall. From a start open
cell, return how many open cells are reachable moving up/down/left/right.

**Thinking:** Walk the maze and leave a mark as soon as you enter an open square. That square contributes one. A wall or a square you already marked contributes zero, so looping back cannot count a square twice.

```python
def count_reachable(grid, sr, sc):
    R, C = len(grid), len(grid[0])
    visited = set()
    def flood(r, c):
        visited.add((r, c))
        total = 1                          # this cell
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 0 and (nr, nc) not in visited:
                total += flood(nr, nc)     # add each neighbor's reachable count
        return total
    return flood(sr, sc)
```

**Trace** on `[[0,0,1],[1,0,1]]`, start `(0,0)`: reaches `(0,0)`,`(0,1)`,`(1,1)`
→ `3`.

**Complexity:** O(R·C) time and space.

---

### Example 3 — Level 3: Are Two Nodes Connected?

**Problem:** Given `n` nodes, a list of undirected `edges`, and two nodes `a` and
`b`, return `True` if there is a path from `a` to `b`.

**Thinking:** Start in room `a` and see where the doors can take you. Mark each room you enter. At the end, the mark on room `b` tells you whether a route connects them.

```python
def are_connected(n, edges, a, b):
    adj = {i: set() for i in range(n)}
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    visited = set()
    def flood(u):
        visited.add(u)
        for w in adj[u]:
            if w not in visited:
                flood(w)
    flood(a)
    return b in visited
```

**Trace** on `n=4`, `edges=[(0,1),(1,2)]`, `a=0`, `b=2`: flood from 0 visits
{0,1,2}; `2 in visited` → `True`. With `a=0, b=3`: {0,1,2} does not include 3 →
`False`.

**Complexity:** O(n + E) time — each node and edge examined once.

---

## Quick Reference

> Every block below was explained in a section above — this is just the recap.

### Recursive grid flood fill (§1, §2)

```python
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]     # up, down, left, right
def flood(grid, visited, r, c):
    visited[r][c] = True                       # mark BEFORE recursing
    R, C = len(grid), len(grid[0])
    for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1 and not visited[nr][nc]:
            flood(grid, visited, nr, nc)       # bounds FIRST (short-circuit)

visited = [[False] * C for _ in range(R)]      # NOT [[False]*C]*R (aliased rows!)
```

### Outer scan — count / size of components (§3)

```python
for i in range(R):
    for j in range(C):
        if grid[i][j] == 1 and not visited[i][j]:
            count += 1                          # a new component
            flood(grid, visited, i, j)          # absorb it

size = 1 + sum(region_size(...neighbor...))     # return-a-size variant
# same-value regions: recurse only where grid[nr][nc] == grid[r][c]
```

### Flood on a graph (§4)

```python
adj = {i: set() for i in range(n)}
for u, v in edges:
    adj[u].add(v); adj[v].add(u)               # undirected: both directions
def flood_graph(adj, visited, u):
    visited.add(u)
    for w in adj[u]:
        if w not in visited:
            flood_graph(adj, visited, w)
```

### Two-coloring / bipartite (§5)

```python
def flood(u, c):
    color[u] = c
    for w in adj[u]:
        if w not in color:
            if not flood(w, 1 - c): return False   # opposite color
        elif color[w] == c:        return False    # same-color clash
    return True
```

### BFS variant with a queue (§6)

```python
from collections import deque
visited[sr][sc] = True
queue = deque([(sr, sc)])
while queue:
    r, c = queue.popleft()                      # O(1) front removal
    for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1 and not visited[nr][nc]:
            visited[nr][nc] = True              # mark ON ENQUEUE
            queue.append((nr, nc))
```

### Label components for O(1) queries (§7)

```python
comp = [-1] * n
cid = 0
for i in range(n):
    if comp[i] == -1:
        # flood component i, stamping comp[node] = cid for every node reached
        cid += 1
# later: comp[a] == comp[b]  ->  same component?  (encode a type in the sign if useful)
```
