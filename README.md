# Module 3 — Recursion, Recursive Backtracking, Flood Fill

UCSC course reference: `module3/` (Class 5, Class 6, Class 7, Assignment 3).
**Difficulty ceiling: Silver** — set by `class7/milkvisits_sol.py` (Milk Visits,
USACO Silver). Recursion and backtracking top out at Bronze (their reference
problems are Bronze); flood fill reaches Silver.

## Concept breakdown

The module's `Covers:` line names three ideas, and they split cleanly into three
atomic concepts because each has a distinct recognition signal and each builds on
the previous one:

| Folder | Concept | Core skills |
|--------|---------|-------------|
| `01-recursion-basics` | Recursion | base case / recursive case, call stack, shrinking toward the base, single-call recursion, tree recursion (two+ calls, "sum the branches"), grid path counting |
| `02-recursive-backtracking` | Backtracking | choose → recurse → unchoose, state restoration, copy-on-record, `taken` flags vs. `start` index (order matters vs. not), `nonlocal` counting, perfect matchings, cycle-walk |
| `03-flood-fill` | Flood fill | recursive DFS on a grid, `visited` set/matrix, outer scan for connected components, region sizing, same-value regions, flood fill on an adjacency graph, bipartite 2-coloring, component labeling for O(1) queries, BFS-with-`deque` variant |

### Why split into these three (and not more or fewer)

- **Recursion vs. backtracking.** Plain recursion (Topic 1) *computes and returns*
  a value from a shrinking input; backtracking (Topic 2) *builds* a solution by
  making and undoing choices. A student can fully understand factorial and grid
  path counting without ever meeting the choose/unchoose ritual, and the
  recognition signals differ ("a self-referential definition" vs. "enumerate all
  arrangements / find one that satisfies a rule"). They are used in different
  situations, so they are separate concepts.
- **Backtracking vs. flood fill.** Both are recursion over a branching structure,
  but flood fill's defining move is *marking visited so you never revisit*, and its
  questions are about *connectivity* (how big, how many, connected?). Backtracking
  deliberately *revisits* the same items along different branches (that is what
  `unchoose` enables). Different core mechanic, different problem signal → separate
  concept.
- **Not split further.** Tree recursion stays inside `01` because it is the same
  base/recursive-case machinery with more than one recursive call, not a separate
  recognizable technique. The grid DFS and the BFS-with-`deque` variant stay
  together in `03` because they are the *same traversal* — BFS is introduced only
  as the "avoids the recursion limit on huge regions" alternative, per the module
  spec (this concept absorbs all of `class7`).

## Scope rule (what each concept may use)

Every exercise uses only its own concept file plus everything from earlier
concepts/modules (Module 1: complexity, lists/strings/tuples, sorting, `bisect`;
Module 2: `dict`/`set`/`Counter`/`defaultdict`). Concretely:

- `01-recursion-basics` — recursion only; no choose/unchoose, no `visited`-set
  traversal.
- `02-recursive-backtracking` — recursion + backtracking; the cycle-walk exercises
  use a `set` (Module 2) to detect repeats, not the grid flood-fill of Topic 3.
- `03-flood-fill` — all of the above plus flood fill. Per the module spec, this
  concept is where `collections.deque` (BFS) is introduced, even though the queue
  as a data structure is formally a Module 4 topic; it appears only as the
  large-region alternative to recursive DFS, and no exercise *requires* it.

## Exercises

| Concept folder | .md | # exercises | Level range | Ceiling calibrated to (UCSC reference) |
|----------------|-----|-------------|-------------|-----------------------------------------|
| `01-recursion-basics` | ✓ | 8 | 1–5 | `hopscotch_sol.py` (recursive grid path counting, Bronze) |
| `02-recursive-backtracking` | ✓ | 8 | 1–5 | `wormhole_sol.py` (pair-matching backtracking + cycle detection, Bronze) |
| `03-flood-fill` | ✓ | 7 | 1–5 | `milkvisits_sol.py` (single-breed components on a tree + queries, **Silver**) |

### Ramp & relevance notes (per the agent spec)

- **Bridges added in `01` (recursion).** `ex06` (grid path counting, down/right)
  and `ex07` (the same with obstacles, coordinate-based recursion) sit between the
  1-D tree recursion of `ex05` (climbing stairs) and the Level-5 `ex08`
  (Hopscotch, sum over all legal jump targets). Each step adds exactly one wrinkle:
  1-D → 2-D counting → blocked cells / explicit coordinates → arbitrary jump set.
- **Bridge added in `02` (backtracking).** `ex07` (`traps_traveler`, a pure
  cycle-detecting walk with a `visited` set) is a deliberate bridge between the
  perfect-matching enumeration of `ex06` and the Level-5 `ex08` (Wormhole). The
  ceiling problem = matching enumeration (`ex06`) **combined with** the cycle walk
  (`ex07`), so each piece is practiced in isolation before being combined — this
  avoids a cliff at the Bronze ceiling.
- **`03` grid → graph step.** `ex01`–`ex04` are grid flood fills; `ex05`
  (`count_components`) moves the identical idea onto an adjacency map, and `ex06`
  (`is_bipartite`) adds coloring/conflict detection, before the Silver `ex07`
  (`milk_visits`) adds single-breed component labeling on a tree plus queries.
- **Every concept reaches Level 5 honestly.** All three had an on-topic reference
  problem at their ceiling division (Hopscotch/Wormhole at Bronze, Milk Visits at
  Silver), so none needed a forced or padded Level 5, and none stops below Level 5.
- **Worked examples never duplicate an exercise.** Each concept `.md` uses distinct
  problems for its Level 1–3 worked examples (e.g. flood fill teaches with
  paint-bucket, maze reachability, and node-connectivity, none of which is an
  exercise) so no exercise is solved for the student inside the notes.

## Judgment calls

- **Kept tree recursion inside `01`** rather than making it a fourth concept: it is
  the same base/recursive-case skeleton with more than one recursive call, and the
  module `Covers:` line names three concepts, not four.
- **Introduced `deque`/BFS in `03` only as an alternative**, following the module
  spec's instruction that this concept absorbs `class7` (which includes
  `flood_fill_queue.py`). Exercises are all solvable with the recursive DFS
  template; test inputs are kept small so recursion depth is never a problem.
- **`milk_visits` (`03/ex07`) uses two breeds** (H/G), matching the USACO Silver
  problem, and the docstring offers both the efficient component-labeling solution
  and the simpler per-query path-walk, so the ceiling is reachable without a new
  technique.
- **Backtracking exercises apply the templates taught in the body sections**
  (permutations, combinations, perfect matchings), consistent with the Module 2
  precedent where the concept `.md` teaches a template and the exercise asks the
  student to reproduce/adapt it on a concrete problem. The genuinely new problems
  (`all_strings`, `count_subsets_with_sum`, `count_valid_lineups`,
  `traps_traveler`, `wormhole`) require adapting or combining those templates.

## Test harness

Every exercise ends with a `check(label, got, expected)` helper that prints `PASS`
on success and, on failure, prints **both** the returned value and the expected
value (using `!r`) so you can diff them without reading the test. The unsolved stub
returns `None`, so a fresh file prints one `FAIL` line per test until you implement
the function. Run an exercise with:

```bash
uv run python claude_tutor/module3/01-recursion-basics/exercises/ex01.py
```
