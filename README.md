# Module 2 — Hashing (dict & set)

UCSC course reference: `module2/` (Class 3, Class 4, Assignment 2).

## Concept breakdown

The module's single topic — **Hashing** — is split into two atomic concepts:

| Folder | Concept | Core skills |
|--------|---------|-------------|
| `01-dict-basics` | Dictionaries | creation/access/update, `.get()`, `.setdefault()`, iteration, `Counter`, `defaultdict`, tuple keys (coordinate hashing), frequency counting, accumulation, group-by, dict inversion |
| `02-set-operations` | Sets | `add`/`discard`, O(1) membership, seen-set pattern, `&` `\|` `-` `^`, multi-set intersection, pairwise intersection, `frozenset` |

### Why split here (and not further)

`dict` and `set` share the same hashing engine, but they were split because a student can fully understand one without the other and they answer different questions: a dict maps **key → value** ("what is associated with this?"), while a set tracks **membership** ("is this present?"). They also have distinct recognition signals — "count / group / total per key" vs. "distinct / shared / seen before." `02-set-operations` deliberately builds *on top of* `01-dict-basics` (sets are introduced as "a dict that keeps only the keys"), which is why dict comes first.

They were **not** split finer (e.g., a separate `Counter`/`defaultdict` concept) because those are just ergonomic shortcuts for the plain-dict patterns taught alongside them, not independently recognizable techniques.

## Scope rule

Every exercise uses only its own concept file plus Module 1 (complexity, lists/strings/tuples, sorting with `key=`, `bisect`). In particular, `01-dict-basics` exercises never use sets — coordinate "have I been here?" tracking is done with a dict, since sets come later in the module.

## Exercises

| Concept | # exercises | Level range | Ceiling calibrated to (UCSC reference) |
|---------|-------------|-------------|-----------------------------------------|
| `01-dict-basics` | 6 | 1–5 | `notlast` (build totals → invert → sort → second-smallest + tie) and `mowing` (tuple-keyed coordinate hashing) |
| `02-set-operations` | 6 | 1–5 | `guess` (largest set intersection over all pairs) |

### Ramp & relevance notes (per the agent spec)

- **Bridge added (`01/ex04` Group Anagrams):** smooths the Level 3 → 5 jump by introducing "build a *derived* canonical key" before the harder coordinate-hashing (`ex05`) and full invert-and-rank pipeline (`ex06`).
- **No forced Level 5:** both concepts have a genuine USACO-Bronze-scale, on-topic ceiling (`notlast`/`mowing`-style for dicts, `guess`-style for sets), so both reach Level 5 honestly — nothing was padded.
- **`cowroute`, `fairphoto`, `prob1`** from the reference set were intentionally **not** used as ceilings: they rely on prefix sums / modular arithmetic that belong to later modules, so calibrating to them would violate the scope rule.

## Test harness

Every exercise ends with a `check(label, got, expected)` helper. It prints `PASS` on success and, on failure, prints **both** the value your function returned and the expected value — so you get feedback whether you pass or fail. Run an exercise with:

```bash
uv run python claude_tutor/module2/01-dict-basics/exercises/ex01.py
```

The unsolved stub returns `None`, so a fresh file prints one `FAIL` line per test until you implement the function.
