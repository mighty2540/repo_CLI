"""JSON persistence helpers for NexusPM."""
import json
import logging
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
FILES = {"users": DATA_DIR / "users.json", "projects": DATA_DIR / "projects.json",
         "tasks": DATA_DIR / "tasks.json"}


def load_data(collection: str) -> list:
    """Load one collection; initialize missing or damaged files safely."""
    if collection not in FILES:
        raise ValueError(f"Unknown data collection: {collection}")
    path = FILES[collection]
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        save_data(collection, [])
        return []
    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("The JSON root must be a list.")
        return data
    except (json.JSONDecodeError, OSError, ValueError) as error:
        logging.error("Could not read %s: %s", path.name, error)
        raise ValueError(f"{path.name} contains invalid data. Back it up and repair it.") from error


def save_data(collection: str, records: list) -> None:
    """Write a collection atomically to avoid partially-written JSON files."""
    if collection not in FILES:
        raise ValueError(f"Unknown data collection: {collection}")
    path = FILES[collection]
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    try:
        with temporary.open("w", encoding="utf-8") as file:
            json.dump(records, file, indent=4, ensure_ascii=False)
            file.write("\n")
        temporary.replace(path)
    except OSError as error:
        logging.exception("Could not save %s", path.name)
        raise ValueError(f"Unable to save {path.name}: {error}") from error
