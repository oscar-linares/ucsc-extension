# Module 4 — Stack · Queue · Heaps

UCSC course reference: `module4/` (Class 8, Assignment 4).
Difficulty ceiling: **Silver** (set by the `class8/*` problems: Convention II, Fence Paint, Frisbee, Interview).

## Concept breakdown

The module's `Covers:` line names three things, and they split cleanly into three atomic concepts:

| Folder | Concept | Core skills |
|--------|---------|-------------|
| `01-stack-and-queue` | LIFO & FIFO containers | `list` as a stack (push/pop/peek), bracket matching, RPN evaluation, `collections.deque` as a queue, `rotate`, BFS reachability on an adjacency dict |
| `02-monotonic-stack` | The monotonic-stack pattern | the decreasing/increasing invariant, Next/Previous-Greater-Element, distance-to-greater, span queries, two-pass both-sides distance sums |
| `03-heaps` | `heapq` and priority queues | `heappush`/`heappop`/`heapify`, max-heap via negation, `(priority, tie-break, value)` tuples, k-largest/k-smallest, k-th largest with a size-k heap, merge-k-sorted, heap-driven simulation |

### Why split here (and not differently)

- **`01-stack-and-queue` is kept as ONE concept even though it holds two data structures.** Stack (LIFO) and queue (FIFO) are the same idea — "a list you only touch from the ends" — differing only in *which* end. They are introduced together, contrasted directly (the "push/pop the same end vs. opposite ends" decision), and a student learning one naturally frames the other by contrast. Splitting them would duplicate that shared framing. BFS lives here (not in a separate concept) because it is just "a queue with a visited set," and the queue is its whole engine — the `visited`/BFS machinery itself is a Module 3 prerequisite.

- **`02-monotonic-stack` is split OUT of the stack concept** even though it uses a plain `list` as its stack. It has a completely distinct recognition signal ("for each element, find its nearest larger/smaller neighbor" / "a brute force that rescans left or right") that a student can miss entirely while being fluent with ordinary stacks. It is the star pattern of this module's Silver reference set (`frisbee.py`, `fencepaint.py`), and it demands its own worked build-up from next-greater to the two-pass distance sum. This matches the spec's "split if it has a distinct how-to-recognize signal."

- **`03-heaps` is its own concept.** A heap is a different data structure with different guarantees (root-is-min, O(log n) push/pop) and its own recognition signal ("repeatedly take the min/max while the set keeps changing"). It shares nothing mechanical with the stack/queue except being backed by a list.

## Scope rule

Each concept uses only its own file plus earlier concepts/modules:

- `01-stack-and-queue` uses lists (M1), dicts (M2), and BFS-with-`visited` (M3) — never the monotonic pattern or heaps.
- `02-monotonic-stack` uses the plain stack from `01` plus lists — never heaps.
- `03-heaps` uses lists, sorting, and tuple comparison (M1) — the heap is self-contained.

## Exercises

| Concept folder | .md | # exercises | Level range | Ceiling calibrated to (or why it stops below L5) |
|----------------|-----|-------------|-------------|--------------------------------------------------|
| `01-stack-and-queue` | ✓ | 7 | 1–5 | `assignment4/milkfactory.py` (Factory, Bronze) — its only on-topic reference problem is Bronze, so the L5 here is Bronze-scale, not Silver (see note) |
| `02-monotonic-stack` | ✓ | 6 | 1–5 | `class8/frisbee.py` (Frisbee, Silver) — two-pass next-greater distance sum |
| `03-heaps` | ✓ | 6 | 1–5 | `class8/convention.py` (Convention II, Silver) — min-heap priority-queue simulation with time-jump |

### Ramp & relevance notes (per the agent spec)

- **`01` tops out at Bronze, honestly.** The module ceiling is Silver, but that ceiling is set by the monotonic-stack and heap problems. The *only* stack/queue reference problem is `milkfactory.py` (Factory), which is Bronze. Rather than bolt on an off-topic Silver problem, `01`'s Level 5 (`hub_station`) is a faithful scaled version of Factory at Bronze. The Silver push happens where it belongs, in `02` and `03`.
- **`01` ramp:** stack basics (ex01) → single-type bracket counter (ex02) → multi-type bracket stack (ex03) → deque/queue via elimination circle (ex04) → RPN evaluation (ex05) → BFS reachability from one node (ex06, the bridge) → BFS-from-every-node Factory ceiling (ex07). ex06 is the deliberate bridge: it teaches the exact BFS-with-`visited` loop in isolation so ex07 only adds the "run it from each candidate" wrapper.
- **`02` bridge added (ex05):** the jump from span queries (ex04, L3) to the two-pass both-sides sum (ex06, L5/Frisbee) is a cliff. `ex05` (`sum_next_greater_distances`) is the intermediate step — it introduces "accumulate a distance into a running total on each pop" using a SINGLE pass, so ex06 only adds the second, mirrored pass.
- **`03` ramp:** k-smallest (ex01) → k-largest via negation (ex02) → k-th largest with a size-k heap (ex03) → merge-k-sorted with tie-break tuples (ex04) → combine-two-smallest simulation (ex05) → Convention II full simulation (ex06). ex05 introduces the "pop, process, push a derived item back" simulation loop that ex06's Silver ceiling depends on.
- **Reference problems not used as ceilings:** `class8/fencepaint.py` (also Silver monotonic stack) bundles prefix/suffix arrays with offline range queries — a second, heavier idea on top of the pure monotonic pattern — so `02`'s ceiling uses the cleaner `frisbee.py` shape instead; fencepaint is a natural follow-on once the two-pass sum is solid. `class8/interview.py` (Silver) layers backward group-merging on top of the heap simulation; `03`'s ceiling uses the cleaner `convention.py` simulation, which exercises the same heap-as-simulation core without the extra merge bookkeeping.
- **No forced Level 5, no padding:** every exercise reaches for its concept's core pattern; counts (7 / 6 / 6) follow the ramp, not a quota.

## Test harness

Every exercise ends with a `check(label, got, expected)` helper that prints `PASS`, or on failure prints **both** the returned value and the expected value (with `!r`). The unsolved stub returns `None`, so a fresh file prints one `FAIL` line per test until you implement the function. Run one with:

```bash
uv run python claude_tutor/module4/01-stack-and-queue/exercises/ex01.py
```

All expected values were computed with reference implementations before being written into the tests.
