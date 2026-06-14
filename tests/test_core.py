"""Tests for the pure core operations."""

import pytest

from todo import core


def test_add_assigns_incrementing_ids():
    todos = []
    todos, first = core.add(todos, "a")
    todos, second = core.add(todos, "b")
    assert first["id"] == 1
    assert second["id"] == 2
    assert [t["text"] for t in todos] == ["a", "b"]
    assert all(t["done"] is False for t in todos)


def test_add_strips_and_rejects_empty():
    todos, todo = core.add([], "  hello  ")
    assert todo["text"] == "hello"
    with pytest.raises(ValueError):
        core.add([], "   ")


def test_delete_removes_without_renumbering():
    todos = []
    todos, _ = core.add(todos, "a")
    todos, _ = core.add(todos, "b")
    todos = core.delete(todos, 1)
    assert [t["id"] for t in todos] == [2]


def test_delete_missing_raises():
    with pytest.raises(KeyError):
        core.delete([], 99)
