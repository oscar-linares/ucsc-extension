# Learning Objectives — PythonDSA Course

## Agent Context

This file maps course modules to their scope, learning objectives, and difficulty anchors.

**Use it when:**
- **Generating practice problems** — match concepts to objectives; calibrate difficulty against the reference problems listed per module
- **Tutoring** — scope hints to the relevant module's listed objectives only
- **Reviewing solutions** — assess against what the student is expected to know at that point

**Student profile:** Experienced Python data scientist; fluent with data wrangling and modeling; new to DSA and competitive programming. Needs concept-building problems that scaffold from trivial to USACO Bronze difficulty.

**Difficulty scale (1–5):**

| Level | Label | Description |
|-------|-------|-------------|
| 1 | Trivial | Single concept, direct application, 3–5 lines of code |
| 2 | Easy | One step beyond the obvious; slight variation on Level 1 |
| 3 | Medium | Combines 2–3 objectives from the same module |
| 4 | Hard | Requires non-obvious insight, optimization, or careful state tracking |
| 5 | USACO Bronze | Matches the complexity of the reference problems listed below |

---

## Module 1 — Class 1, Class 2, Assignment 1

**Folder:** `module1/`  
**Covers:** Complexity Analysis · Lists and Strings · Binary Search and Sorting

### Topic: Complexity Analysis

**Objectives:**
1. Competitive programming I/O patterns (read from stdin, write to file)
2. Asymptotic analysis: recognize O(1), O(n), O(n²), O(n log n)
3. Brute force: enumerate all possibilities via nested loops

**Key Python constructs:** nested `for` loops, `range()`

---

### Topic: Lists and Strings

**Objectives:**
1. List creation, indexing (`lst[i]`), slicing (`lst[a:b:step]`)
2. List comprehensions
3. Common list operations: `insert`, `pop`, `remove`, `reverse`, `count`, `sort`
4. String operations: `split`, `join`, `strip`, `replace`, `find`, `startswith`, `endswith`
5. Tuples: immutable sequences, tuple unpacking, use as dict keys

**Key Python constructs:** `list`, `str`, `tuple`, `len()`, `enumerate()`, `zip()`

---

### Topic: Binary Search and Sorting

**Objectives:**
1. Binary search: halving the search space, `lo / hi / mid` pointer pattern
2. `bisect.bisect_left`, `bisect.bisect_right` from the `bisect` module
3. `sorted()` and `list.sort()` with `key=` parameter
4. Lambda functions as sort keys
5. Multi-key sorting

**Key Python constructs:** `bisect`, `lambda`, `sorted(..., key=..., reverse=True)`

---

### Reference Problems — Module 1 (Level 5 Ceiling)

| File | Core Concept |
|------|--------------|
| `module1/class1/paint_sol.py` | Range overlap counting via brute-force scan |
| `module1/class1/speeding_sol.py` | Interval scanning, cumulative tracking |
| `module1/class2/gym_sol.py` | Multi-pass list scanning, O(n²) brute force |
| `module1/class2/photo_sol.py` | Binary search on a sorted list |
| `module1/assignment1/cbarn_sol.py` | Circular array, modular indexing |
| `module1/assignment1/censor_sol.py` | String manipulation, sliding removal |

---

## Module 2 — Class 3, Class 4, Assignment 2

**Folder:** `module2/`  
**Covers:** Hashing (dict, set)

### Topic: Hashing

**Objectives:**
1. `dict` creation, access, update; `.get(key, default)`, `.setdefault()`, iteration
2. `collections.Counter` for frequency maps; `collections.defaultdict`
3. `set`: `add`, `remove`, `in` membership test, `|` union, `&` intersection, `-` difference
4. Hash collision concepts: why average-case O(1), worst-case O(n)
5. Common patterns: frequency counting, seen-set deduplication, group-by aggregation

**Key Python constructs:** `dict`, `set`, `Counter`, `defaultdict`, `frozenset`

---

### Reference Problems — Module 2 (Level 5 Ceiling)

| File | Core Concept |
|------|--------------|
| `module2/class3/guess_sol.py` | Dict frequency map |
| `module2/class3/notlast_sol.py` | Set membership tracking |
| `module2/class3/cowroute_sol.py` | Set-based route deduplication |
| `module2/class4/fairphoto_sol.py` | Dict grouping + sorting |
| `module2/class4/mowing_sol.py` | Coordinate hashing |
| `module2/assignment2/prob1_sol.py` | Dict + modular arithmetic + set |

---

## Module 3 — Class 5, Class 6, Class 7, Assignment 3

**Folder:** `module3/`  
**Covers:** Recursion · Recursive Backtracking · Flood Fill

### Topic: Recursion

**Objectives:**
1. Identify base case and recursive case
2. Call stack visualization: each call pushes a frame, returns unwind it
3. Classic recursive problems: factorial, fibonacci, power, sum of digits
4. Tree recursion: multiple recursive calls from one frame
5. Recursive backtracking: choose → recurse → unchoose (state restoration)
6. Flood fill: recursive grid traversal marking visited cells

**Key Python constructs:** recursive `def`, `nonlocal`, default mutable arguments (avoid!), `visited` set

---

### Reference Problems — Module 3 (Level 5 Ceiling)

| File | Core Concept |
|------|--------------|
| `module3/class5/hopscotch_sol.py` | Recursive grid path counting |
| `module3/class5/meeting_sol.py` | Recursive enumeration |
| `module3/class5/palpath_sol.py` | Recursive path problem on a grid |
| `module3/class6/lineup_sol.py` | Permutation via backtracking |
| `module3/class6/wormhole_sol.py` | Pair-combination backtracking + cycle detection |
| `module3/class7/flood_fill_01.py` | Islands (teaching demo) — recursive DFS flood fill on a grid; foundational template |
| `module3/class7/flood_fill_queue.py` | Islands (teaching demo) — BFS flood fill with `deque`; avoids recursion-limit issues |
| `module3/class7/cowart_03.py` | [Cow Art (cpid 414)](https://usaco.org/index.php?page=viewproblem2&cpid=414) — flood fill + input transformation; recursive DFS |
| `module3/class7/cowart_queue_04.py` | [Cow Art (cpid 414)](https://usaco.org/index.php?page=viewproblem2&cpid=414) — same problem, BFS queue; DFS↔BFS equivalence for connected-component counting |
| `module3/class7/decorate_02.py` | [Decorating the Field (cpid 432)](https://usaco.org/index.php?page=viewproblem2&cpid=432) — flood fill on a sparse graph; bipartite 2-coloring invariant check |
| `module3/class7/milkvisits_sol.py` | [Milk Visits Silver Dec19 (cpid 968)](https://usaco.org/index.php?page=viewproblem2&cpid=968) — flood fill on a tree; signed component IDs (+H / −G); **Silver ceiling** |

---

## Module 4 — Class 8, Assignment 4

**Folder:** `module4/`  
**Covers:** Stack · Queue · Heaps

### Topic: Stack and Queue

**Objectives:**
1. Stack (LIFO): `list` with `.append()` / `.pop()`
2. Queue (FIFO): `collections.deque` with `.append()` / `.popleft()`
3. Monotonic stack: maintain sorted invariant while scanning left-to-right
4. Next Greater Element and Previous Greater Element patterns
5. Stack applications: bracket matching, expression evaluation, undo history

**Key Python constructs:** `list` as stack, `collections.deque`, `while stack:`

---

### Topic: Heaps

**Objectives:**
1. Min-heap concept: smallest element always at root, O(log n) push/pop
2. `heapq.heappush`, `heapq.heappop`, `heapq.heapify`
3. Max-heap using negation: `heappush(h, -val)`
4. Priority queue patterns: k-largest, k-smallest, merge k-sorted-lists
5. Heap vs sorted list trade-offs

**Key Python constructs:** `heapq`, tuple comparison `(priority, value)`

---

### Reference Problems — Module 4 (Level 5 Ceiling)

| File | Problem | Core Concept |
|------|---------|--------------|
| `module4/class8/convention.py` | [Convention II Silver Dec18 (cpid 859)](https://usaco.org/index.php?page=viewproblem2&cpid=859) | Min-heap priority queue simulation; seniority ordering; time-jump when queue is empty |
| `module4/class8/fencepaint.py` | [Fence Painting Silver Jan21 (cpid 1087)](https://usaco.org/index.php?page=viewproblem2&cpid=1087) | Monotonic stack to build prefix/suffix stroke arrays; O(1) range queries |
| `module4/class8/frisbee.py` | [Frisbee Silver Jan22 (cpid 1183)](https://usaco.org/index.php?page=viewproblem2&cpid=1183) | Two-pass monotonic decreasing stack; next/previous greater element distance |
| `module4/class8/interview.py` | [Interview Silver Open24 (cpid 1422)](https://usaco.org/index.php?page=viewproblem2&cpid=1422) | Heap simulation + backward group merging to enumerate all possible outcomes |
| `module4/assignment4/milkfactory.py` | [Factory Bronze Open19 (cpid 940)](https://usaco.org/index.php?page=viewproblem2&cpid=940) | BFS/flood fill on a directed graph; find the unique node that can reach all others |

---

## Module 5 — Class 9, Class 10

**Folder:** `module5/`  
**Covers:** Advanced Binary Search · Dynamic Programming · Weighted Graph Algorithms

### Topic: Advanced Binary Search (Class 9)

**Objectives:**
1. Range counting on a sorted array using `bisect_left` / `bisect_right`: count elements in `[A, B]` as `bisect_right(arr, B) - bisect_left(arr, A)`
2. Prefix-based binary search: find the first word that starts with a given prefix by searching for the prefix string directly
3. **Binary search on the answer**: define a boolean predicate `possible(k)`, establish that the predicate is monotone (false → true), then binary search for the boundary; `Klow` + `Khigh` pointer pattern
4. Combining binary search with an inner simulation (e.g., heap or greedy scan) to evaluate the predicate in O(n log n)
5. Choosing search boundaries: `Klow = 1` (almost never valid), `Khigh = N` (always valid)

**Key Python constructs:** `bisect.bisect_left`, `bisect.bisect_right`, `heapq` inside predicate function

---

### Topic: Dynamic Programming (Class 10)

**Objectives:**
1. Recognize overlapping subproblems: same sub-call computed repeatedly → cache it
2. Top-down DP (memoization): add a `cache` dict; check before recursing; store result on return
3. Bottom-up DP (tabulation): derive recurrence, identify base cases, fill a table iteratively
4. 0-1 Knapsack pattern — 2D table: `dp[i][w] = max(dp[i-1][w], dp[i-1][w - wt] + val)`
5. 1D space optimization: iterate the weight dimension **right-to-left** to prevent using the same item twice
6. State design: what the axes represent, what the cell value means, and how the recurrence transfers between cells
7. 2D state DP (Snowboots): `dp[boot][tile]` — two independent dimensions; transitions that propagate both within a row (move forward) and across rows (switch boots)

**Key Python constructs:** `dict` cache, `@functools.lru_cache`, 1-D and 2-D `dp` lists, reverse `range`

---

### Topic: Weighted Graph Algorithms (Class 10)

**Objectives:**
1. Graph representation: adjacency dict `graph[u][v] = (cost, hops)` for weighted, multi-attribute edges
2. **Dijkstra's algorithm**: min-heap `(cost, ..., node)`, `visited` dict for finalized shortest paths, lazy deletion (skip if already in `visited`)
3. Multi-attribute shortest path: store tuples in the heap so Python's tuple comparison handles tie-breaking automatically
4. **Prim's algorithm for Maximum Spanning Tree**: same heap structure as Dijkstra; negate weights to simulate a max-heap; `max_edge[v]` tracks the best known edge into each unvisited node
5. XOR edge weights: `ids[u] ^ ids[v]` as a weight function — no explicit edge list needed, compute on-the-fly inside the MST loop

**Key Python constructs:** `heapq`, negation trick `-weight`, `visited` set/dict, `float('-inf')` sentinel

---

### Reference Problems — Module 5 (Level 5 Ceiling)

| File | Problem | Core Concept |
|------|---------|--------------|
| `module5/class9/haybales.py` | [Hay Bales Silver Dec16 (cpid 666)](https://usaco.org/index.php?page=viewproblem2&cpid=666) | Range counting on a sorted array with `bisect_left` / `bisect_right`; Q queries in O(Q log N) |
| `module5/class9/autocomplete.py` | [Autocomplete Silver Feb16 (cpid 395)](https://usaco.org/index.php?page=viewproblem2&cpid=395) | Prefix-anchored binary search; `bisect_left` finds insertion point, offset selects k-th match |
| `module5/class9/cowdance.py` | [Cow Dance Silver Jan17 (cpid 690)](https://usaco.org/index.php?page=viewproblem2&cpid=690) | Binary search on the answer (min valid K); heap simulation as the predicate; O(N log²N) total |
| `module5/class10/snowboots.py` | [Snow Boots Silver Feb18 (cpid 811)](https://usaco.org/index.php?page=viewproblem2&cpid=811) | 2D DP on `(boot, tile)` state space; two transition types per cell (move forward, switch boots) |
| `module5/class10/superbull.py` | [Superbull Silver Feb15 (cpid 531)](https://usaco.org/index.php?page=viewproblem2&cpid=531) | Prim's Maximum Spanning Tree; XOR edge weights computed on-the-fly; max-heap via negation |
| `module5/class10/routing.py` | [Cow Route Silver Jan15 (cpid 512)](https://usaco.org/index.php?page=viewproblem2&cpid=512) | Dijkstra with two-attribute edges `(cost, hops)`; tuple comparison for tie-breaking |
| `module5/class10/talent.py` | [Talent Show Gold Open18 (cpid 839)](https://usaco.org/index.php?page=viewproblem2&cpid=839) | 1D knapsack DP (minimize weight for each talent total); Gold-level; iterate talent right-to-left |
