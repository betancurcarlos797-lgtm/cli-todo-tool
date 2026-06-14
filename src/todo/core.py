"""Core todo operations, decoupled from argument parsing and I/O.

Each function takes the current list of todos and returns the new list (plus
any value the caller needs), keeping the logic pure and easy to unit test.
"""

from __future__ import annotations

from typing import List, Tuple

from .storage import Todo, next_id


def add(todos: List[Todo], text: str) -> Tuple[List[Todo], Todo]:
    """Append a new, not-done todo. Returns the updated list and the new todo."""
    text = text.strip()
    if not text:
        raise ValueError("todo text must not be empty")
    todo: Todo = {"id": next_id(todos), "text": text, "done": False}
    return todos + [todo], todo


def delete(todos: List[Todo], todo_id: int) -> List[Todo]:
    """Remove the todo with ``todo_id``. Raises KeyError if it does not exist."""
    remaining = [t for t in todos if t["id"] != todo_id]
    if len(remaining) == len(todos):
        raise KeyError(todo_id)
    return remaining
