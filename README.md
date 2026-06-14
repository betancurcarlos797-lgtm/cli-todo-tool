# todo

A simple command-line todo list tool. Todos are stored as JSON in `todos.json`
in the current working directory.

## Install

```bash
pip install -e ".[dev]"
```

## Usage

```bash
todo add "buy milk"     # add a todo
todo list               # show all todos
todo delete 1           # delete the todo with id 1
```

Use a different store with `--file` or the `TODO_FILE` environment variable:

```bash
todo --file /tmp/work.json add "ship release"
TODO_FILE=/tmp/work.json todo list
```

## Run without installing

```bash
python -m todo.cli list   # requires src/ on PYTHONPATH, see CLAUDE.md
```

## Test

```bash
pytest
```
