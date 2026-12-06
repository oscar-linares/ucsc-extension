# Module 1 — Complexity, Lists and Strings, Sorting, Binary Search

UCSC course reference: `module1/` (Class 1, Class 2, Assignment 1).

Difficulty ceiling: **Bronze**.

## Concept breakdown

`learning-objectives.md` groups this module into three topics. The notes split sorting and binary search because each has its own recognition signal: "order the data, then scan neighbors" versus "the array is sorted, so halve the range."

| Folder | Concept | Core skills |
| --- | --- | --- |
| `01-complexity-analysis` | Complexity | Big-O from code shape, the n-constraint table, brute force by nested enumeration, flat arrays when the domain is a small constant |
| `02-lists-and-strings` | Lists, strings, tuples | indexing and slicing, comprehensions, string build/split/join, tuples as records |
| `03-sorting` | Sorting | `sorted` and `list.sort`, `key=`, lambdas, multi-key order, sort-then-scan |
| `04-binary-search` | Binary search | `lo` / `hi` / `mid`, `bisect_left` and `bisect_right`, range counts, boundary search |

## Exercises

| Concept | Exercises | Levels |
| --- | --- | --- |
| `01-complexity-analysis` | 5 | 1–5, ceiling Fence Painting |
| `02-lists-and-strings` | 6 | 1–5, ceiling Censor and Consistent Rankings |
| `03-sorting` | 6 | 1–5, ceiling Consistent Pairs and Minimum Rotation Cost |
| `04-binary-search` | 7 | 1–5, ceiling Haybale Queries and Photo Reconstruction |

## Test harness

Module 1 still prints `success` or `failure`. It does not print the returned value next to the expected value. Read the numbered line. A `print` inside the function is the learner's debug output.

```sh
uv run --locked python claude_tutor/module1/02-lists-and-strings/exercises/ex01.py
```
