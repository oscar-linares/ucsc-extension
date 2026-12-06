# Module 5 — Advanced Binary Search · Dynamic Programming · Weighted Graph Algorithms

UCSC course reference: `module5/` (Class 9, Class 10). **This is the hardest module in the course.**

Ceiling: **Silver**. Every Class 9/10 reference problem is Silver except `talent.py` (Gold), which is treated as an optional stretch and is **not** used as a required ceiling.

## Concept breakdown

The `Covers:` line names three topics, and each is its own atomic concept:

| Folder | Concept | Core skills | Silver ceiling |
|--------|---------|-------------|----------------|
| `01-advanced-binary-search` | Advanced Binary Search | range counting, prefix-anchored search, **binary search on the answer** (monotone predicate + boundary search), predicate-with-inner-simulation (sum / greedy / heap) | Cow Dance (`cowdance.py`) |
| `02-dynamic-programming` | Dynamic Programming | overlapping subproblems, top-down memoization vs bottom-up tabulation, state design, 0-1 knapsack (2-D → 1-D right-to-left), boolean subset sum, **2-D state DP** | Snow Boots (`snowboots.py`) |
| `03-weighted-graph-algorithms` | Weighted Graph Algorithms | dict-of-dicts adjacency, **Dijkstra** (heap + `visited` + lazy deletion), multi-attribute tuple tie-breaking, **Prim's MST**, maximum spanning tree via negation, XOR weights on the fly | Cow Route (`routing.py`) & Superbull (`superbull.py`) |

### Why three concepts (and no finer split)

The three topics are kept separate because they answer completely different questions and share almost no recognition signal: "smallest feasible value" (binary search) vs "best/count over overlapping choices" (DP) vs "cheapest path/tree in a weighted graph" (graphs). A student can master any one without the others.

Within each concept I deliberately did **not** split further, even though each bundles two sub-patterns:

- **Binary search** keeps `bisect`-based search (range/prefix) together with binary-search-on-the-answer, because the latter is taught *as a generalization of the former* (same "find the boundary" mental model) and the reference problem (Cow Dance) needs the answer-search variant.
- **DP** keeps counting DP, knapsack, and 2-D-state DP in one concept because they are one skill (define a state, write the recurrence, choose a fill order) applied at growing complexity — splitting would fracture a single mental model.
- **Weighted graphs** keeps Dijkstra and Prim together on purpose: they are *the same min-heap + `visited` engine* with only the heap key changed (`cost + edge` vs `edge`). Teaching them side by side is the whole point — the `.md` makes the one-line difference explicit.

## Scope rule (what each concept may use)

Every exercise uses only its own concept file plus earlier modules:

- **Binary search** reuses `bisect` (Module 1) and, at the ceiling, `heapq` (Module 4) as the inner-predicate engine.
- **DP** reuses recursion/memoization intuition (Module 3) and lists/2-D lists (Modules 1–2). No graphs, no binary search.
- **Weighted graphs** reuses `dict`/`set` (Module 2), the `visited`-set traversal idea (Modules 3–4), and `heapq` with `(priority, value)` tuples (Module 4). No DP, no binary-search-on-the-answer.

## Exercises

| Concept folder | .md | # exercises | Level range | Ceiling calibrated to |
|----------------|-----|-------------|-------------|------------------------|
| `01-advanced-binary-search` | ✓ | 8 | 1–5 | Cow Dance (`cowdance.py`) — binary search on the answer with a heap-simulation predicate |
| `02-dynamic-programming` | ✓ | 7 | 1–5 | Snow Boots (`snowboots.py`) — 2-D `(boot, tile)` state DP |
| `03-weighted-graph-algorithms` | ✓ | 6 | 1–5 | Cow Route (`routing.py`, multi-attribute Dijkstra) & Superbull (`superbull.py`, max-spanning-tree + XOR) |

## Judgment calls, bridges, and ramp notes

Because this is the hardest module, the Level 3 → 4 → 5 ramp got extra bridge exercises.

**`01-advanced-binary-search` (8 exercises).** The concept fuses two sub-skills (`bisect` search, then binary-search-on-the-answer), so it needs more rungs:
- ex01–ex02: range counting (recap of Module 1, single then multi-query).
- ex03–ex04: prefix-anchored search (first match, then k-th match / autocomplete).
- **ex05 is a bridge**: binary search on the answer with a trivial O(1) predicate (triangular-number staircase). It isolates the false→true boundary loop *before* a real predicate appears, so the jump into ex06 is one wrinkle, not a cliff.
- ex06 (Koko eating speed): predicate is an O(n) per-element sum. ex07 (split array): predicate is an O(n) greedy grouping. ex08 (Cow Dance, **Level 5**): predicate is a heap simulation — the Silver ceiling. Each step adds exactly one new idea to the predicate.

**`02-dynamic-programming` (7 exercises).** Knapsack is the danger zone, so it is approached in stages:
- ex01 (climbing stairs) → ex02 (house robber, introduces max take/skip) → ex03 (grid paths, introduces a 2-D table).
- **ex04 (subset sum) is a bridge into knapsack**: it teaches the 1-D right-to-left sweep with a *boolean* cell before ex05 adds weights and values. Without it, jumping straight to ex05 (0-1 knapsack) would be a cliff.
- ex06 (minimum partition difference) applies subset-sum reasoning to an optimization, bridging toward the harder 2-D state.
- ex07 (Snow Boots, **Level 5**): genuine 2-D `(boot, tile)` state with transitions on both axes — the Silver ceiling.

**`03-weighted-graph-algorithms` (6 exercises).** Two algorithms share one engine, so exercises interleave to smooth the ramp:
- ex01 (build adjacency) → ex02 (Dijkstra cost to a target) → ex03 (Dijkstra to all nodes).
- ex04 (Prim MST, Level 3) reuses the exact ex02/03 skeleton with a different heap key, so it lands at the same level rather than as a jump.
- ex05 (multi-attribute Dijkstra, **Level 4**): tuple tie-break `(cost, hops)` — the Cow Route Silver ceiling.
- ex06 (Superbull, **Level 5**): maximum spanning tree via negation + XOR weights on a complete graph — the Superbull Silver ceiling.
- Level sequence L1, L2, L3, L3, L4, L5 has no missing rung; the two L3s introduce the two algorithms.

**No forced Level 5, and none capped below it.** All three concepts have a genuine on-topic Silver reference problem, so all three reach Level 5 honestly. `talent.py` (Gold, 1-D knapsack) was intentionally **not** used as a ceiling — the module spec designates it a stretch only; ex05 (0-1 knapsack) and ex06 (min partition) in the DP concept already cover the knapsack pattern at Silver depth.

**All expected values were hand-verified** with throwaway reference implementations, including a Prüfer-sequence brute-force cross-check of the maximum-spanning-tree answers for `03/ex06`.

## Test harness

Every exercise ends with a `check(label, got, expected)` helper. It prints `PASS` on success and, on failure, prints **both** the value your function returned and the expected value (using `!r`), so you get feedback either way. Run an exercise with:

```bash
uv run python claude_tutor/module5/01-advanced-binary-search/exercises/ex01.py
```

The unsolved stub returns `None`, so a fresh file prints one `FAIL` line per test until you implement the function.
