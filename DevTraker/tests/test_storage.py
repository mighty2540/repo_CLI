"""Tests for JSON persistence."""
import json
import pytest
from utils import storage


def test_save_and_load_data(tmp_path, monkeypatch):
    monkeypatch.setitem(storage.FILES, "users", tmp_path / "users.json")
    storage.save_data("users", [{"name": "Alex"}])
    assert storage.load_data("users") == [{"name": "Alex"}]


def test_missing_file_starts_as_empty_list(tmp_path, monkeypatch):
    monkeypatch.setitem(storage.FILES, "tasks", tmp_path / "tasks.json")
    assert storage.load_data("tasks") == []


def test_malformed_json_raises_clear_error(tmp_path, monkeypatch):
    path = tmp_path / "projects.json"
    path.write_text("{broken", encoding="utf-8")
    monkeypatch.setitem(storage.FILES, "projects", path)
    with pytest.raises(ValueError, match="invalid data"):
        storage.load_data("projects")
