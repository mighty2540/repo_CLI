# NexusPM — Project & Task Management CLI

NexusPM is a local command-line project manager built with Python, OOP, `argparse`, JSON persistence, Rich terminal tables, and pytest.

## Features

- Register users with unique email addresses.
- Create multiple projects for each user.
- Add tasks to projects, optionally assigning them to a registered user.
- Track task status (`pending`, `in-progress`, `completed`) and priority (`low`, `medium`, `high`, `urgent`).
- Update projects and tasks, delete tasks, and filter lists.
- Calculate project completion and display a workspace dashboard.
- Persist records in JSON files under `data/`.
- Validate input, handle missing/malformed JSON, and write files atomically.

## Requirements and setup

Python 3.10 or newer is recommended.

```bash
git clone <your-public-repository-url>
cd nexus-pm
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Commands

```bash
python main.py --help
python main.py add-user --name "Alex" --email "alex@example.com"
python main.py add-project --user "Alex" --title "CLI Tool" --description "A command-line app" --due-date 2027-01-30
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Alex" --priority high
python main.py list-users
python main.py list-projects
python main.py list-projects --user "Alex"
python main.py list-tasks
python main.py list-tasks --project "CLI Tool"
python main.py update-task --id <TASK_ID> --status in-progress
python main.py complete-task --id <TASK_ID>
python main.py update-project --id <PROJECT_ID> --title "Nexus CLI"
python main.py delete-task --id <TASK_ID>
python main.py dashboard
```

IDs are printed when records are created. Use those IDs for update and delete commands. Names and project titles are matched without regard to capitalization; if a name is ambiguous, the CLI asks you to make it unique.

## Run tests

```bash
pytest -v
```

## Design overview

- `models/`: `Person` base class, `User(Person)`, `Project`, and `Task`.
- `service.py`: coordinates relationships, validation, and persistence.
- `utils/storage.py`: JSON load/save helpers.
- `utils/validators.py`: reusable lookup and input checks.
- `utils/display.py`: Rich tables and dashboard.
- `main.py`: argparse CLI entry point.
- `tests/`: model, persistence, and CLI tests.

## Data and known limitations

The JSON files are local to this checkout and are intended for a single-user learning/demo environment. This version does not provide authentication, concurrent multi-process writes, user deletion, project deletion, or database-level transactions. Back up the `data/` directory before manually editing stored JSON. An assigned task must belong to a registered user, but assignment is not restricted to the project owner.

## Git workflow

The suggested staged commit plan is included in the assignment handoff. Make each commit after adding and testing the corresponding part; do not create one large final commit if you want the history to demonstrate incremental development.
