"""CLI integration tests using isolated temporary JSON files."""
from utils import storage
from main import run


def test_cli_add_user_and_project(tmp_path, monkeypatch, capsys):
    for key in storage.FILES:
        monkeypatch.setitem(storage.FILES, key, tmp_path / f"{key}.json")
    assert run(["add-user", "--name", "Alex", "--email", "alex@example.com"]) == 0
    output = capsys.readouterr().out
    assert "User created" in output
    assert run(["add-project", "--user", "Alex", "--title", "CLI Tool",
                "--due-date", "2027-01-30"]) == 0
    assert "Project created" in capsys.readouterr().out


def test_cli_reports_duplicate_email(tmp_path, monkeypatch, capsys):
    for key in storage.FILES:
        monkeypatch.setitem(storage.FILES, key, tmp_path / f"{key}.json")
    run(["add-user", "--name", "Alex", "--email", "alex@example.com"])
    capsys.readouterr()
    result = run(["add-user", "--name", "A. Example", "--email", "alex@example.com"])
    assert result == 1
    assert "already exists" in capsys.readouterr().out
