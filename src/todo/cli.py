"""Command-line interface for the todo tool.

Usage::

    todo add "buy milk"
    todo list
    todo delete 1
"""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from . import core, storage
from .storage import Todo


def _format(todo: Todo) -> str:
    mark = "x" if todo.get("done") else " "
    return f"[{mark}] {todo['id']}: {todo['text']}"


def cmd_add(args: argparse.Namespace) -> int:
    todos = storage.load(args.file)
    todos, todo = core.add(todos, args.text)
    storage.save(todos, args.file)
    print(f"Added {_format(todo)}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    todos = storage.load(args.file)
    if not todos:
        print("No todos yet. Add one with: todo add \"...\"")
        return 0
    for todo in todos:
        print(_format(todo))
    return 0


def cmd_delete(args: argparse.Namespace) -> int:
    todos = storage.load(args.file)
    try:
        todos = core.delete(todos, args.id)
    except KeyError:
        print(f"No todo with id {args.id}", file=sys.stderr)
        return 1
    storage.save(todos, args.file)
    print(f"Deleted todo {args.id}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="A simple todo list.")
    parser.add_argument(
        "--file",
        default=storage.DEFAULT_PATH,
        help="path to the JSON store (default: %(default)s)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add a new todo")
    p_add.add_argument("text", help="the todo text")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="list all todos")
    p_list.set_defaults(func=cmd_list)

    p_delete = sub.add_parser("delete", help="delete a todo by id")
    p_delete.add_argument("id", type=int, help="the id of the todo to delete")
    p_delete.set_defaults(func=cmd_delete)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
