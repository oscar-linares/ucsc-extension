# PythonDSA

Python practice for a UC Santa Cruz Extension data structures and algorithms course, with USACO reference problems and standalone exercises.

## Find material

| Module | Topics | Practice |
| --- | --- | --- |
| 1 | Complexity, lists and strings, sorting, binary search | [Concept folders](claude_tutor/module1/) |
| 2 | Dictionaries and sets | [Module guide](claude_tutor/module2/README.md) |
| 3 | Recursion, backtracking, flood fill | [Module guide](claude_tutor/module3/README.md) |
| 4 | Stacks, queues, monotonic stacks, heaps | [Module guide](claude_tutor/module4/README.md) |
| 5 | Advanced binary search, dynamic programming, weighted graphs | [Module guide](claude_tutor/module5/README.md) |

[Learning objectives](learning-objectives.md) maps these topics to class and assignment scripts in `module1/` through `module5/`.

## Run an exercise

Install `uv` and use Python 3.12. From the repository root, run an individual exercise with its inline checks.

```sh
uv run --locked python claude_tutor/module3/01-recursion-basics/exercises/ex01.py
```

An unfinished function can print `FAIL` and exit successfully. Read the actual and expected values in the output. For a class or assignment script that uses relative fixture paths, run it from the directory containing the script and its fixtures.

## Work with Codex

Open this repository as the project workspace. [AGENTS.md](AGENTS.md) gives the project conventions. Ask to study a `claude_tutor` exercise to start a session. The session rules are in [claude_tutor/STUDY.md](claude_tutor/STUDY.md) and the [tutoring guide](docs/tutoring.md). The tutoring flow uses `hint`, `hint hint`, and `hint hint hint` for progressively more concrete help. `stuck` prompts a pattern-recognition clue. After the dry run, use `code` or `give me the solution` to see the implementation.

For new lessons and scaffolded exercises, point Codex to the module and concept. The [module builder spec](claude_tutor/AGENT_PROMPT.md) describes the curriculum, exercise format, and difficulty progression.
