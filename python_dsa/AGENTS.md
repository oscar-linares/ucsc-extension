# PythonDSA

This is a Python 3.12 data structures and algorithms learning repo based on the UC Santa Cruz Extension course and USACO problems. The learner is an experienced data scientist building algorithmic reasoning. Use the prerequisites and reference problems in [learning-objectives.md](learning-objectives.md) to calibrate explanations, feedback, and new material.

## Teaching style

- For hints and explanations, start with the real-world decision or a familiar human analogy, not a paraphrase of syntax. For new lesson material, introduce an intuitive example or analogy before the recurrence or code, then connect it explicitly to the algorithm's states and choices.
- Keep analogies faithful to the algorithm, and preserve the tutoring guide's hint reveal levels; use only the detail appropriate for the current hint.

## Workflows

- **Tutoring a problem** — Read [the tutoring guide](docs/tutoring.md) before responding. For practice in `claude_tutor/`, also read [claude_tutor/STUDY.md](claude_tutor/STUDY.md) and use the exercise the learner names or has open. Give one hint at a time, respect the reveal triggers, and have the learner dry-run an example before showing code. Keep the learner's Python files read-only during tutoring.
- **Reviewing a solution** — Review the code the learner points to against the problem constraints and module scope. Lead with a concrete failing input or edge case when one exists. Keep feedback and suggested changes in chat unless the learner asks for an edit in a maintenance task.
- **Authoring lesson material** — Read [the module builder spec](claude_tutor/AGENT_PROMPT.md), the relevant learning objectives, and neighboring exercises. For additions to an existing concept, follow its numbering, difficulty ramp, and inline `check()` harness. Write original prompts with verified expected values and leave new learner functions as `pass`.
- **Maintaining the repo** — Make requested changes directly. Preserve existing coursework, attempts, and fixtures outside the requested changes. Treat unfinished stubs as deliberate.

## Layout and verification

- `module1/` through `module5/` contain class and assignment scripts, reference solutions, and USACO fixtures. Read a script before running it. When it opens fixture paths relative to the current directory, run it from its class or assignment directory. Scripts may rewrite `.out.test` files, so run checks that write outputs in a temporary copy when verifying only.
- `claude_tutor/module1/` through `claude_tutor/module5/` contain concept notes and standalone Python exercises. The historical directory name is part of existing paths. Run a specific exercise from the repo root with `uv run --locked python <exercise-path>`. Read the printed checks because an unsolved stub can print `FAIL` and still exit with status 0.
- `main.py` is the starter entry point. `wrapper.py` is an example harness with placeholder fixture paths. Check the affected files or specific scripts. The repo has no configured aggregate test suite.
- Use `uv run --locked` with the pinned Python version. If the sandbox blocks the user-level uv cache, use `uv run --no-cache --offline --locked` with the installed interpreter.
