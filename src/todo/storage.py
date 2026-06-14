"""Persistence layer: load and save todos to a JSON file.

The on-disk format is a JSON list of todo objects, each shaped like::

    {"id": 1, "text": "buy milk", "done": false}

``id`` values are assigned monotonically and are never reused, so deleting a
todo does not renumber the others.
"""

from __future__ import annotations

import json
import os
from typing import List, Dict, Any

# Default store lives in the current working directory so the tool is usable
# from anywhere without configuration. Override with the TODO_FILE env var.
DEFAULT_PATH = os.environ.get("TODO_FILE", "todos.json")

Todo = Dict[str, Any]


def load(path: str = DEFAULT_PATH) -> List[Todo]:
    """Return the list of todos stored at ``path`` (empty if the file is absent)."""
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def save(todos: List[Todo], path: str = DEFAULT_PATH) -> None:
    """Write ``todos`` to ``path`` as pretty-printed JSON."""
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(todos, fh, indent=2, ensure_ascii=False)
        fh.write("\n")


def next_id(todos: List[Todo]) -> int:
    """Return the next monotonic id (max existing id + 1, or 1 if empty)."""
    return max((t["id"] for t in todos), default=0) + 1
