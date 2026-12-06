# Studying `claude_tutor`

Use this when the learner wants to study, practice, continue, or take the next exercise in `claude_tutor/`.

## Session

1. Use the exercise the learner names, or the exercise file they have open. If they ask for the next one, take the following file in the order below.
2. Follow [the tutoring guide](../docs/tutoring.md). One hint at a time. Dry-run before any solution code.
3. Read that exercise and the concept note beside it. Stay inside the objectives for that module in [learning-objectives.md](../learning-objectives.md).
4. Leave exercise files unchanged. The learner edits the function. Re-run the file from the repo root when they want a check:

```sh
uv run --locked python claude_tutor/<module>/<concept>/exercises/<exercise>.py
```

A solve means every check passes for a reason. In modules 2–5, a `pass` stub still prints `PASS` when the expected value is `None`. Those lines do not count.

## How to read a run

Module 1 prints `success` or `failure` and does not show the returned value. Some solutions also `print` inside the function. Those lines are debug output. The verdict is the `success` / `failure` line.

Modules 2–5 print `PASS`, or `FAIL` with both `got` and `expected`. An unsolved stub can exit 0. Read the lines.

## Hint targets

On `hint hint hint`, name the pattern and point here:

| Concept | Section |
| --- | --- |
| Complexity | `01-complexity-analysis/complexity-analysis.md` sections 2, 4, and 5 |
| Lists and strings | `02-lists-and-strings/lists-and-strings.md` — Quick Reference Card |
| Sorting | `03-sorting/sorting.md` sections 3 through 7 |
| Binary search | `04-binary-search/binary-search.md` sections 8 and 9 |
| Modules 2–5 | the concept note's `Quick Reference` |

## Order

Work a module's concept folders in numeric order, and the exercises inside each folder in numeric order.

| Module | Concepts |
| --- | --- |
| 1 | complexity, lists and strings, sorting, binary search. [Module note](module1/README.md) |
| 2 | dicts, then sets. [Module note](module2/README.md) |
| 3 | recursion, backtracking, flood fill. [Module note](module3/README.md) |
| 4 | stacks and queues, monotonic stacks, heaps. [Module note](module4/README.md) |
| 5 | advanced binary search, dynamic programming, weighted graphs. [Module note](module5/README.md) |
