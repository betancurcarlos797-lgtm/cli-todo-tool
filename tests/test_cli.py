"""Tests for storage round-tripping and the CLI end to end."""

from todo import storage
from todo.cli import main


def test_save_and_load_roundtrip(tmp_path):
    path = str(tmp_path / "todos.json")
    todos = [{"id": 1, "text": "x", "done": False}]
    storage.save(todos, path)
    assert storage.load(path) == todos


def test_load_missing_file_returns_empty(tmp_path):
    assert storage.load(str(tmp_path / "nope.json")) == []


def test_cli_add_list_delete(tmp_path, capsys):
    path = str(tmp_path / "todos.json")

    assert main(["--file", path, "add", "buy milk"]) == 0
    assert main(["--file", path, "add", "walk dog"]) == 0

    assert main(["--file", path, "list"]) == 0
    out = capsys.readouterr().out
    assert "1: buy milk" in out
    assert "2: walk dog" in out

    assert main(["--file", path, "delete", "1"]) == 0
    assert main(["--file", path, "list"]) == 0
    out = capsys.readouterr().out
    assert "buy milk" not in out
    assert "2: walk dog" in out


def test_cli_delete_missing_returns_error(tmp_path, capsys):
    path = str(tmp_path / "todos.json")
    assert main(["--file", path, "delete", "42"]) == 1
    assert "No todo with id 42" in capsys.readouterr().err
