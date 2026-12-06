# Agent Prompt — DSA Course Module Builder

Use this guide when asked to author or extend a PythonDSA learning module. Resolve paths from the repository root.

---

## Your Role

You are a DSA expert tutor.

---

## Your Task

Build a self-contained DSA learning module. This is part of an ongoing course; Module 1 already exists as a reference for the expected format and quality. Read it before you start.

**Reference path (read before writing anything):**
```
claude_tutor/module1/
```

Read at least one concept `.md` file and two or three exercise `.py` files from Module 1 to calibrate your format and difficulty.

---

## Course Context

**Student profile:**
- Experienced Python data scientist (fluent: loops, functions, list/dict/set, comprehensions, pandas, numpy)
- New to DSA and algorithmic thinking
- Goal: senior SWE at top tech companies (Anthropic, Google, Meta, Amazon, etc.)
- Learns best from atomic concepts + scaffolded practice

**What the student has already covered (do NOT re-explain these):**

Prerequisites are **cumulative**. When building Module N, the student already knows every concept from Modules 1 … N-1. Include only the modules *before* your target module — the per-module spec blocks below restate this as "Prerequisites" so you don't have to cross-reference.

- **Module 1:** Big-O complexity analysis, lists/strings/tuples, sorting with `key=`, binary search with `bisect`. Refer to `claude_tutor/module1/`.
- **Module 2:** `dict`, `set`, `Counter`, `defaultdict`, `frozenset`; frequency counting, seen-set deduplication, group-by aggregation. Refer to `claude_tutor/module2/`.
- **Module 3:** recursion (base/recursive case, call stack), tree recursion, recursive backtracking (choose/recurse/unchoose), flood fill with a `visited` set.
- **Module 4:** stack (`list`), queue (`collections.deque`), monotonic stack, next/previous-greater-element, `heapq` min/max-heap and priority-queue patterns.

Refer to the completed `claude_tutor/module1/` and `claude_tutor/module2/` folders for the exact vocabulary and depth the student has seen.

**Course rules enforced in ALL exercises:**
1. Each exercise may ONLY use concepts taught in its own concept file plus all concepts from earlier modules
2. Difficulty is Level 1–5 per the scale below
3. No solution in the file — only a function stub with `pass`

---

## Module to Build

**Work on one module per run.** Modules 1–5 already have material in `claude_tutor/`. For additions, inspect the target module and extend the existing concept directories and exercise numbering. Use the relevant spec block below for scope and difficulty. For Module 1, use its existing concept folders and `learning-objectives.md`.

**Output folder (all modules):** `claude_tutor/module[N]/`

Each spec block gives you the same six things: the UCSC reference folder, the cumulative prerequisites, the **difficulty ceiling** (the USACO division the Level-5 exercises target), the learning objectives (verbatim from `learning-objectives.md`), a **suggested atomic-concept breakdown**, and the Level-5 reference problems. The suggested breakdown is a starting point — apply the atomic-concept rules in Step 2 and document your final decision in the module's `README.md`.

> **Difficulty ceiling drives Level 5.** The Level-5 exercises for a module target its ceiling division (see the "Difficulty Scale" section). If the ceiling is Silver, push Level 5 to Silver — do not cap at Bronze.

> **Concept-count reminder:** derive the number of concepts from the module's **`Covers:` line**, not from the count of `### Topic:` headings in `learning-objectives.md`. A single Topic heading can bundle several distinct concepts (Module 3's one "Recursion" heading → three concepts).

---

### Module 2 — Class 3, Class 4, Assignment 2

**UCSC course reference folder:** `module2/`
**Covers:** Hashing (dict, set)
**Prerequisites (already covered):** Module 1.

**Objectives:**
1. `dict` creation, access, update; `.get(key, default)`, `.setdefault()`, iteration
2. `collections.Counter` for frequency maps; `collections.defaultdict`
3. `set`: `add`, `remove`, `in` membership test, `|` union, `&` intersection, `-` difference
4. Hash collision concepts: why average-case O(1), worst-case O(n)
5. Common patterns: frequency counting, seen-set deduplication, group-by aggregation

**Key Python constructs:** `dict`, `set`, `Counter`, `defaultdict`, `frozenset`

**Atomic-concept breakdown (as built — 2 concepts):**
- `01-dict-basics` — creation, access, `.get()`, `.setdefault()`, `Counter`, `defaultdict`
- `02-set-operations` — membership, union, intersection, difference, deduplication

**Reference Problems (Level 5 Ceiling):**

| File | Core Concept |
|------|--------------|
| `module2/class3/guess_sol.py` | Dict frequency map |
| `module2/class3/notlast_sol.py` | Set membership tracking |
| `module2/class3/cowroute_sol.py` | Set-based route deduplication |
| `module2/class4/fairphoto_sol.py` | Dict grouping + sorting |
| `module2/class4/mowing_sol.py` | Coordinate hashing |
| `module2/assignment2/prob1_sol.py` | Dict + modular arithmetic + set |

---

### Module 3 — Class 5, Class 6, Class 7, Assignment 3

**UCSC course reference folder:** `module3/`
**Covers:** Recursion · Recursive Backtracking · Flood Fill
**Prerequisites (already covered — do NOT re-explain):** Modules 1–2 (complexity, lists/strings/tuples, sorting, binary search, `dict`/`set`/`Counter`/`defaultdict`).
**Difficulty ceiling: Silver.** All of `class5`/`class6`/`assignment3` are Bronze, but `class7` (flood fill) includes **Milk Visits (Silver)** — so the flood-fill concept's Level-5 exercises should reach Silver. Recursion and backtracking concepts top out at Bronze; that is fine (their reference problems are Bronze).

**Objectives (from `learning-objectives.md`):**
1. Identify base case and recursive case
2. Call stack visualization: each call pushes a frame, returns unwind it
3. Classic recursive problems: factorial, fibonacci, power, sum of digits
4. Tree recursion: multiple recursive calls from one frame
5. Recursive backtracking: choose → recurse → unchoose (state restoration)
6. Flood fill: recursive grid traversal marking visited cells

**Key Python constructs:** recursive `def`, `nonlocal`, default mutable arguments (avoid!), `visited` set

**Suggested atomic-concept breakdown (3 concepts — matches the `Covers:` line):**
- `01-recursion-basics` — base case, recursive case, call-stack visualization, tree recursion (factorial, fibonacci, power, sum of digits, grid path counting)
- `02-recursive-backtracking` — choose/recurse/unchoose, state restoration, permutations & pair combinations, cycle detection during a walk
- `03-flood-fill` — recursive grid/graph traversal, `visited` set, connected-component counting, the DFS recursive template, **plus the BFS-with-`deque` variant** (`flood_fill_queue.py`); ceiling is Silver (Milk Visits). *This concept absorbs all of `class7`.*

**Reference Problems (Level 5 Ceiling):**

| File | Core Concept | Ceiling |
|------|--------------|---------|
| `module3/class5/hopscotch_sol.py` | Recursive grid path counting | Bronze |
| `module3/class5/meeting_sol.py` | Recursive enumeration | Bronze |
| `module3/class5/palpath_sol.py` | Recursive path problem on a grid | Bronze |
| `module3/class6/lineup_sol.py` | Permutation via backtracking | Bronze |
| `module3/class6/wormhole_sol.py` | Pair-combination backtracking + cycle detection | Bronze |
| `module3/assignment3/scode_sol.py` | Recursive string construction | Bronze |
| `module3/class7/flood_fill_01.py` | Recursive DFS flood fill (teaching template) | — |
| `module3/class7/flood_fill_queue.py` | BFS flood fill with `deque` (avoids recursion limits) | — |
| `module3/class7/cowart_03.py` | Flood fill + input transform; DFS connected components | Bronze |
| `module3/class7/decorate_02.py` | Flood fill on a sparse graph; bipartite 2-coloring | Bronze |
| `module3/class7/milkvisits_sol.py` | Flood fill on a tree; signed component IDs | **Silver** |

---

### Module 4 — Class 8, Assignment 4

**UCSC course reference folder:** `module4/`
**Covers:** Stack · Queue · Heaps
**Prerequisites (already covered — do NOT re-explain):** Modules 1–3 (including recursion, backtracking, and **flood fill / BFS with a `visited` set** — all of which moved to Module 3).
**Difficulty ceiling: Silver.** Every `class8` reference problem (Convention II, Fence Paint, Frisbee, Interview) is Silver; `assignment4/milkfactory.py` (Factory) is Bronze. Push the monotonic-stack and heap concepts' Level-5 exercises to Silver.

> **Note:** flood fill now lives entirely in **Module 3** — do NOT create a flood-fill concept here. The only queue-flavored reference problem in this module is `assignment4/milkfactory.py` (BFS on a directed graph), a good **queue** anchor for `01-stack-and-queue`.

**Objectives (from `learning-objectives.md`):**

*Stack and Queue*
1. Stack (LIFO): `list` with `.append()` / `.pop()`
2. Queue (FIFO): `collections.deque` with `.append()` / `.popleft()`
3. Monotonic stack: maintain sorted invariant while scanning left-to-right
4. Next Greater Element and Previous Greater Element patterns
5. Stack applications: bracket matching, expression evaluation, undo history

*Heaps*
1. Min-heap concept: smallest element always at root, O(log n) push/pop
2. `heapq.heappush`, `heapq.heappop`, `heapq.heapify`
3. Max-heap using negation: `heappush(h, -val)`
4. Priority queue patterns: k-largest, k-smallest, merge k-sorted-lists
5. Heap vs sorted list trade-offs

**Key Python constructs:** `list` as stack, `collections.deque`, `while stack:`, `heapq`, tuple comparison `(priority, value)`

**Suggested atomic-concept breakdown (3 concepts — matches the `Covers:` line):**
- `01-stack-and-queue` — LIFO with `list`, FIFO with `deque`, bracket matching / expression eval / undo history, BFS traversal (anchor: `assignment4/milkfactory.py`)
- `02-monotonic-stack` — the monotonic invariant, Next/Previous-Greater-Element, span/distance queries. *Split from `01` because it has a distinct "how to recognize when to use it" signal — it is the star pattern of this module's reference set (`fencepaint.py`, `frisbee.py`).*
- `03-heaps` — `heapq` push/pop/heapify, max-heap via negation, `(priority, value)` tuples, k-largest / k-smallest / merge-k-sorted, heap-as-simulation

**Reference Problems (Level 5 Ceiling):**

| File | Problem | Core Concept |
|------|---------|--------------|
| `module4/class8/fencepaint.py` | Fence Painting (cpid 1087) | Monotonic stack → prefix/suffix stroke arrays |
| `module4/class8/frisbee.py` | Frisbee (cpid 1183) | Two-pass monotonic decreasing stack; next/prev-greater distance |
| `module4/class8/convention.py` | Convention II (cpid 859) | Min-heap priority-queue simulation; time-jump when queue empty |
| `module4/class8/interview.py` | Interview (cpid 1422) | Heap simulation + backward group merging |
| `module4/assignment4/milkfactory.py` | Factory (cpid 940) | BFS/queue on a directed graph (queue anchor, Bronze) |

---

### Module 5 — Class 9, Class 10

**UCSC course reference folder:** `module5/`
**Covers:** Advanced Binary Search · Dynamic Programming · Weighted Graph Algorithms
**Prerequisites (already covered — do NOT re-explain):** Modules 1–4 (including `bisect` binary search from Module 1, recursion/memoization intuition from Module 3, and `heapq` from Module 4 — Dijkstra/Prim reuse the heap).
**Difficulty ceiling: Silver** (with a Gold stretch). Every Class 9/10 reference problem is Silver except `talent.py` (Gold). Target Level 5 at Silver; use the Gold problem only as an optional stretch, never as the required ceiling.

> **⚠️ This is the hardest module.** DP and weighted-graph algorithms are the heaviest concepts in the course, and one reference problem (`talent.py`) is **Gold**, above the Bronze ceiling used elsewhere. Expect the Level 3 → 4 → 5 ramp to need extra bridge exercises (see "Difficulty Ramp"). Calibrate each concept's Level-5 exercise to the **Silver** reference problem for that concept; treat the Gold problem as an optional stretch only.

**Objectives (from `learning-objectives.md`):**

*Advanced Binary Search (Class 9)*
1. Range counting on a sorted array: count elements in `[A, B]` as `bisect_right(arr, B) - bisect_left(arr, A)`
2. Prefix-based binary search: find the first word starting with a prefix by searching for the prefix string directly
3. **Binary search on the answer**: define a monotone boolean predicate `possible(k)`, then binary search the false→true boundary (`Klow` / `Khigh`)
4. Combining binary search with an inner simulation (heap or greedy scan) to evaluate the predicate in O(n log n)
5. Choosing search boundaries: `Klow = 1` (almost never valid), `Khigh = N` (always valid)

*Dynamic Programming (Class 10)*
1. Recognize overlapping subproblems: same sub-call computed repeatedly → cache it
2. Top-down DP (memoization): `cache` dict, check before recursing, store on return
3. Bottom-up DP (tabulation): derive recurrence, identify base cases, fill a table iteratively
4. 0-1 Knapsack — 2D table: `dp[i][w] = max(dp[i-1][w], dp[i-1][w - wt] + val)`
5. 1D space optimization: iterate the weight dimension **right-to-left** to avoid reusing an item
6. State design: what the axes mean, what a cell value means, how the recurrence transfers between cells
7. 2D state DP (Snow Boots): `dp[boot][tile]` — two dimensions; transitions within a row (move forward) and across rows (switch boots)

*Weighted Graph Algorithms (Class 10)*
1. Graph representation: adjacency dict `graph[u][v] = (cost, hops)` for weighted, multi-attribute edges
2. **Dijkstra's algorithm**: min-heap `(cost, …, node)`, `visited` dict, lazy deletion (skip if already finalized)
3. Multi-attribute shortest path: store tuples in the heap so tuple comparison handles tie-breaking
4. **Prim's Maximum Spanning Tree**: same heap structure; negate weights for a max-heap; `max_edge[v]` tracks the best edge into each unvisited node
5. XOR edge weights: `ids[u] ^ ids[v]` computed on-the-fly, no explicit edge list

**Key Python constructs:** `bisect_left`/`bisect_right`, `heapq`, `dict` cache, `@functools.lru_cache`, 1-D and 2-D `dp` lists, reverse `range`, negation trick `-weight`, `float('-inf')` sentinel

**Suggested atomic-concept breakdown (3 concepts — matches the `Covers:` line):**
- `01-advanced-binary-search` — range counting, prefix-anchored search, **binary search on the answer** (predicate + monotonicity), predicate-with-inner-simulation
- `02-dynamic-programming` — overlapping subproblems, memoization vs tabulation, 0-1 knapsack (2D → 1D right-to-left), state design, 2D-state DP
- `03-weighted-graph-algorithms` — adjacency dict, Dijkstra with a heap + `visited`, multi-attribute tuple tie-breaking, Prim's Max-Spanning-Tree, XOR-weight-on-the-fly

**Reference Problems (Level 5 Ceiling):**

| File | Problem | Core Concept |
|------|---------|--------------|
| `module5/class9/haybales.py` | Hay Bales (cpid 666) | Range counting with `bisect_left`/`bisect_right` |
| `module5/class9/autocomplete.py` | Autocomplete (cpid 395) | Prefix-anchored binary search |
| `module5/class9/cowdance.py` | Cow Dance (cpid 690) | Binary search on the answer; heap simulation as the predicate |
| `module5/class10/snowboots.py` | Snow Boots (cpid 811) | 2D DP on `(boot, tile)` state |
| `module5/class10/talent.py` | Talent Show (cpid 839) | 1D knapsack DP — **Gold, stretch only** |
| `module5/class10/superbull.py` | Superbull (cpid 531) | Prim's Max Spanning Tree; XOR weights; max-heap via negation |
| `module5/class10/routing.py` | Cow Route (cpid 512) | Dijkstra with two-attribute edges `(cost, hops)` |

---

## Step 1 — Read the Reference Solutions

Before writing anything, read every `.py` file in the UCSC course reference folder for this module. These are the Level 5 ceiling problems. Understanding them is mandatory for calibrating your exercises.

For each reference problem, note:
- What data structures and algorithms it uses
- What the key insight is (the non-obvious step)
- What Python constructs it depends on

---

## Step 2 — Determine Atomic Concepts

Break the module's topics into atomic concepts using these rules:

**Split a topic if:**
- It has two distinct "how to recognize when to use it" patterns
- Exercises for the two parts require different prerequisite knowledge
- A student could understand one without understanding the other

**Do NOT split if:**
- The two parts are always used together
- One is just a special case of the other

**Typical Module 2 breakdown example (Hashing):**
- `01-dict-basics` — creation, access, .get(), .setdefault(), Counter, defaultdict
- `02-set-operations` — membership, union, intersection, difference, deduplication

**Typical Module 3 breakdown example (Recursion):**
- `01-recursion-basics` — base case, recursive case, call stack visualization
- `02-recursive-backtracking` — choose/recurse/unchoose, state restoration
- `03-flood-fill` — grid traversal, visited set, DFS recursive template

Document your breakdown decision in the module's `README.md` (one paragraph explaining what you split, what you kept together, and why).

---

## Step 3 — Create the Files

For each atomic concept, create:

```
claude_tutor/module[N]/[NN]-[concept-name]/
  [concept-name].md          ← teaching document
  exercises/
    ex01.py                  ← Level 1
    ex02.py                  ← Level 2
    ...
    exNN.py                  ← Level 5
```

Number of exercises per concept (guidance, not a quota — see "Do NOT Force a Level 5"):
- Simple concept (one pattern, one data structure): ~5 exercises
- Compound concept (2–3 patterns or tricky edge cases): ~6–8 exercises
- These are starting points. A smooth, on-topic ramp of 4 exercises is better than a padded ramp of 6. Add a bridge exercise when the difficulty jumps; drop an exercise when it would be off-topic, repetitive, or a forced Level 5.

---

## Concept .md File Format

Every concept file must have these sections in this order:

```markdown
# [Concept Name]

## The Core Idea
[2–3 sentence plain-English explanation. No jargon yet.]

## [Section covering theory — use subsections freely]
[Theory with annotated code snippets. Use tables for complexity comparisons.
Use ASCII diagrams for data structure visualizations where helpful.]

## When to Use This
[Problem recognition signals — a short bulleted list of "you should reach for this
concept when you see..."]

## Worked Examples

### Example 1 — Level 1: [Problem Name]
[Full worked example: problem statement → thinking process → code → complexity]

### Example 2 — Level 2: [Problem Name]
[...]

### Example 3 — Level 3: [Problem Name]
[...]

## Quick Reference
[Compact cheat-sheet of the key patterns/templates from this concept.
 RECAP ONLY — every block here must already have been explained in a section
 above. A student should never meet a technique for the first time in the
 cheat-sheet. See the "explain every reference block" rule below.]
```

Rules:
- Examples cover Levels 1–3 only. Level 4–5 difficulty is reserved for exercises.
- Every code snippet must run correctly.
- Explain the WHY, not just the WHAT. "We use `mid+1` instead of `mid` to avoid an infinite loop when lo == hi" is good. "We update lo" is not.
- **Explain every reference block.** Every pattern, template, or code block that appears in the "Quick Reference" / "Patterns to memorize" section MUST have its logic walked through in a body section above. The cheat-sheet is a recap, not an introduction.
  - **Counter-example to avoid (from Module 1):** `lists-and-strings.md` lists the frequency-counting trick `freq[ord(ch) - ord('a')] += 1` under "Patterns to memorize," but nowhere in the body does it explain *why* `ord(ch) - ord('a')` maps a lowercase letter to an index 0–25 (`ord('a')` is 97, so `ord('a') - ord('a') == 0`, `ord('z') - ord('a') == 25`). Any reader who hadn't seen the trick before is stuck.
  - **The fix:** for each cheat-sheet block, ask "could a student who only read the body sections derive this?" If not, add a subsection above that teaches it before it appears in the recap.

---

## Exercise .py File Format

```python
"""
[Problem Name] — Level X

[Problem description: 3–5 sentences. State input types, output type, and what to return.]

Examples:
  function_name(arg1, arg2) → expected_result
  function_name(arg1, arg2) → expected_result

Constraints:
  - [size constraint, e.g.: len(lst) <= 1000]
  - [expected complexity, e.g.: O(n) time]
  - [any other constraint]
"""


def function_name(arg1, arg2):
    # your solution here
    pass


# --- tests ---
def check(label, got, expected):
    """Report one test. Prints PASS on success, and on failure shows BOTH the
    value the function returned and the value that was expected."""
    if got == expected:
        print(f"{label}: PASS")
    else:
        print(f"{label}: FAIL  |  got: {got!r}  |  expected: {expected!r}")


check("1", function_name(arg1, arg2), expected_result)
check("2 (edge: empty input)", function_name(arg1, arg2), expected_result)
# ... one check() per example/edge case ...
```

### Test Harness Rules (required — this is feedback the student relies on)

- **Every exercise ends with this `check()`-based harness.** Never use the bare
  `if cond: print('success') else: print('failure')` pattern — it hides what went wrong.
- **Feedback on success AND failure.** Every test prints a line whether it passes or
  fails. On failure the line MUST surface both the actual value (`got`) and the
  `expected` value, so the student can diff them without reading the test source.
- **Use `!r` (repr)** in the output so `"3"` vs `3` and `[1, 2]` vs `(1, 2)` are
  visually distinguishable.
- **Label each test meaningfully.** Use `"1"`, `"2"`, ... and append a short note for
  edge cases, e.g. `check("4 (edge: single element)", ...)`. This tells the student
  which scenario broke.
- Running the unsolved stub must produce one `FAIL` line per test (the stub returns
  `None`), never a crash from the harness itself.

Rules:
- Function name must describe the problem, not be generic (no `solve`, `answer`, `main`)
- Every test value must be hand-verified before writing it (compute manually or with a tiny reference script)
- Stubs contain ONLY `pass` — never include the solution
- Include `import bisect` / `import collections` / etc. only when the concept being taught requires it

---

## Difficulty Scale

| Level | Label | What it looks like |
|-------|-------|--------------------|
| 1 | Trivial | Single concept, 3–5 lines, obvious approach |
| 2 | Easy | One variation or extension beyond the obvious |
| 3 | Medium | Combines 2–3 ideas from the same concept file |
| 4 | Hard | Non-obvious insight, careful edge-case handling, or a second concept used as a tool |
| 5 | Module ceiling | Matches the complexity of the module's hardest reference problem |

**Level 5 is set by the module, not fixed at Bronze.** The Level-5 ceiling is whatever USACO **division the module's hardest on-topic reference problem belongs to** — Bronze, Silver, or Gold. Each module spec block states its ceiling division explicitly:

| Module | Ceiling division | Set by |
|--------|------------------|--------|
| 1 | Bronze | Module 1 reference problems |
| 2 | Bronze | Module 2 reference problems |
| 3 | **Silver** | `milkvisits_sol.py` (Milk Visits, Silver) |
| 4 | **Silver** | `class8/*` (Convention II, Fence Paint, Frisbee, Interview — all Silver) |
| 5 | **Silver** | `class9/*` + `class10/*` Silver problems (`talent.py` is Gold — stretch only) |

If the module's ceiling is Silver, the Level-5 exercises should reach **Silver** complexity — do NOT cap them at Bronze. If it is Bronze, do not push them to Silver.

**Level 5 calibration:** The Level 5 exercises should feel like a scaled-down or clarified version of the UCSC reference problems you read in Step 1 — *at that module's ceiling division*. The student should reach for the exact pattern taught in the concept file, not a new pattern.

---

## Difficulty Ramp — Smooth Staircase, Not a Cliff (Critical)

The exercises in a concept must form a **staircase**: each step adds exactly ONE new wrinkle over the previous one (a new edge case, one more idea to combine, a tighter complexity target, less scaffolding). Difficulty should never jump like a ladder with a missing rung.

**The Level 3 → Level 4 transition is the danger zone.** Level 4 introduces a non-obvious insight, and it is easy to make the first Level-4 exercise a cliff.

- **Real feedback from Module 1 (complexity analysis):** the student solved the Level-3 exercise in ~10 minutes and the very next (Level-4) exercise took ~45 minutes — a 4–5× spike. That gap is too big.
- **The fix:** when the jump from your hardest Level-3 exercise to your first Level-4 exercise feels like a cliff, insert an **intermediate (Level 3.5 / second Level-4) exercise** that bridges them — same insight, but smaller scope or more scaffolding in the docstring. It is fine to have two exercises at the same level if that smooths the ramp.
- **Calibration target:** consecutive exercises should differ by roughly one "aha," not several. If you suspect a student would take 4× longer on exercise N+1 than on exercise N, add a bridge.

## Concept Relevance — Every Exercise Must Exercise THE Concept (Critical)

- **On-topic only.** The intended solution to each exercise must reach for the core pattern of the concept being taught. If an exercise can be solved cleanly *without* touching the concept (e.g., a "sorting" exercise that is really just iteration, or a "hashing" exercise that needs no map/set), it does not belong in that concept's folder.
  - **Real feedback from Module 1 (sorting):** exercises 1–4 were on-target; ex05 "had not much to do with sorting and was repetitive," and ex06 was "a great exercise but doesn't have much to do with sorting." Those slots should have been on-topic sorting problems — or omitted.
- **No repetition.** Each exercise must add something the previous ones did not. If two exercises drill the same skill with no new wrinkle, cut one or replace it.
  - **Real feedback from Module 1 (lists & strings):** ex01–ex03 were great; ex04–ex06 were "good but a bit repetitive." Aim for distinct scenarios, not minor restatements.

## Do NOT Force a Level 5

The Level-5 ceiling is a **target, not a quota**. If a concept has no natural problem at the module's ceiling division (see the module spec) that stays on-topic, **stop at Level 4** rather than bolt on an unrelated or repetitive problem just to reach Level 5.

- A focused L1–L4 ramp of 4–5 on-topic exercises beats a 6-exercise ramp padded with off-topic filler.
- The same applies at any level: never pad to hit an exercise count. Smoothness and relevance always win over quantity.
- When you stop below Level 5 (or below the suggested exercise count) for a concept, **say so in the README** and explain why no on-topic problem existed at that level.

---

## Concept Scope Rule (Critical)

Each exercise must respect this dependency chain: it may use concepts from its own concept file + all earlier concepts in the course, but NEVER concepts from later concept files in this module or any future module.

Example for Module 2, concept `01-dict-basics`:
- ✅ May use: loops, lists, strings, tuples, sorted(), bisect (all from Module 1)
- ✅ May use: dict, Counter, defaultdict (this concept file)
- ❌ Must NOT use: set operations (that's `02-set-operations`, a later concept in this module)
- ❌ Must NOT use: recursion, stacks, heaps (later modules)

---

## Quality Checks Before Submitting

Run these checks yourself before reporting completion:

1. **Syntax:** every `.py` file parses without error (`ast.parse()` or just run `python -c "import ast; ast.parse(open('file.py').read())"`)
2. **Tests:** every test has a correct expected value (verify with a reference implementation), and every exercise ends with the `check()` harness that prints PASS/FAIL and shows got-vs-expected on failure.
3. **Scope:** no exercise introduces a concept the student hasn't seen yet
4. **Completeness:** every concept in the module has a folder with both a `.md` and its exercises (count driven by ramp/relevance, not a fixed minimum)
5. **Format:** concept `.md` follows the template; exercises follow the stub + harness format
6. **Cheat-sheet coverage:** every block in the concept's Quick Reference / "Patterns to memorize" is explained in a body section above it (no first introductions in the recap).
7. **Smooth ramp:** no Level 3 → 4 (or any) cliff — consecutive exercises differ by ~one wrinkle; a bridge exercise was added if a jump was too steep.
8. **Relevance:** every exercise genuinely exercises the concept; none is off-topic, repetitive, or a forced Level 5. Any concept that stops below Level 5 is noted in the README with a reason.

---

## Final Deliverable

After creating all files, output a summary table:

| Concept folder | .md ✓ | # exercises | Level range | Ceiling calibrated to (or why it stops below L5) |
|----------------|-------|-------------|-------------|--------------------------------------------------|
| `01-...` | ✓ | 6 | 1–5 | [reference problem name] |
| `02-...` | ✓ | 4 | 1–4 | no on-topic USACO-Bronze problem at L5 — capped at L4 |

Then list any judgment calls you made (splits, merges, ordering choices, any concept capped below Level 5, any bridge exercises added to smooth the ramp) so the course author can review them.
