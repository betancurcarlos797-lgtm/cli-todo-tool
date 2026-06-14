# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A simple command-line todo list tool. Todos are stored as a JSON array in
`todos.json` (in the current working directory by default).

## Environment notes (read first)

- The interpreter is `python3` (3.8). There is **no `python` on PATH**.
- The system Python has **no `pip`, `ensurepip`, or `pytest`**, and `python3 -m venv`
  cannot self-provision pip. To get a working test environment you must bootstrap
  pip from the network:

  ```bash
  python3 -m venv --without-pip .venv
  .venv/bin/python /tmp/get-pip.py        # curl https://bootstrap.pypa.io/pip/3.8/get-pip.py -o /tmp/get-pip.py
  .venv/bin/python -m pip install -e ".[dev]"
  ```

  `.venv/` is git-ignored. The package itself has **zero runtime dependencies**
  (stdlib only), so running the tool needs none of this — only the test suite does.

## Common commands

Run the tool without installing (stdlib only, no venv needed):

```bash
PYTHONPATH=src python3 -m todo.cli add "buy milk"
PYTHONPATH=src python3 -m todo.cli list
PYTHONPATH=src python3 -m todo.cli delete 1
```

After `pip install -e .` the `todo` console script is also available
(`todo add "..."`, `todo list`, `todo delete <id>`).

Run the tests (requires the venv from above):

```bash
.venv/bin/python -m pytest            # whole suite
.venv/bin/python -m pytest tests/test_core.py::test_delete_missing_raises   # single test
```

Point the tool at an alternate store with `--file <path>` or the `TODO_FILE`
environment variable — both tests and ad-hoc runs use this to avoid touching a
real `todos.json`.

## Architecture

Source lives under `src/todo/` (a `src/` layout — imports resolve via `PYTHONPATH=src`
or an editable install, never from the repo root). Three layers, deliberately kept
separate so the logic is testable without files or argv:

- `storage.py` — the only module that touches disk. Loads/saves the JSON array and
  computes `next_id`. IDs are **monotonic and never reused**: deleting a todo does not
  renumber the rest. `DEFAULT_PATH` honors the `TODO_FILE` env var.
- `core.py` — pure functions (`add`, `delete`) that take the todo list and return a new
  one. No I/O, no printing. This is where behavior is unit-tested (`tests/test_core.py`).
- `cli.py` — argparse wiring. Each subcommand handler loads via `storage`, transforms via
  `core`, saves via `storage`, and prints. `main(argv)` is parameterized so the CLI can be
  driven end-to-end in tests (`tests/test_cli.py`) by passing `--file <tmp>`.

The dependency direction is one-way: `cli → core → storage`. When adding a feature
(e.g. marking a todo done), put the list transformation in `core.py`, wire a subcommand
in `cli.py`, and add cases to both test files.
