"""Unit tests for NexusPM domain models."""
import pytest
from models import User, Project, Task


def test_user_inherits_person_and_tracks_projects():
    user = User("Alex", "ALEX@example.com", "u1")
    user.add_project("p1")
    user.add_project("p1")
    assert user.email == "alex@example.com"
    assert user.project_ids == ["p1"]


def test_user_rejects_invalid_email():
    with pytest.raises(ValueError):
        User("Alex", "not-an-email", "u1")


def test_project_validates_date_and_calculates_progress():
    project = Project("CLI", "Build a CLI", "2027-01-30", "p1", "u1", ["t1", "t2"])
    tasks = {"t1": Task("One", "t1", "p1", status="completed"),
             "t2": Task("Two", "t2", "p1")}
    assert project.progress(tasks) == 50.0


def test_project_rejects_bad_date():
    with pytest.raises(ValueError):
        Project("CLI", "", "tomorrow", "p1", "u1")


def test_task_status_and_priority_are_controlled():
    task = Task("Build parser", "t1", "p1")
    task.status = "in-progress"
    task.priority = "urgent"
    assert task.status == "in-progress"
    assert task.priority == "urgent"
    with pytest.raises(ValueError):
        task.status = "stuck"
