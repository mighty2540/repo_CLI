from datetime import date


class Project:

    def __init__(self, title: str, description: str, due_date: str, project_id: str,
                 owner_id: str, task_ids=None):
        self.id = project_id
        self.owner_id = owner_id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.task_ids = list(task_ids or [])

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, value: str) -> None:
        self._description = str(value).strip()

    @property
    def due_date(self) -> str:
        return self._due_date

    @due_date.setter
    def due_date(self, value: str) -> None:
        try:
            date.fromisoformat(value)
        except (TypeError, ValueError):
            raise ValueError("Due date must use YYYY-MM-DD format.")
        self._due_date = value

    def add_task(self, task_id: str) -> None:
        if task_id not in self.task_ids:
            self.task_ids.append(task_id)

    def progress(self, tasks: dict) -> float:
        if not self.task_ids:
            return 0.0
        completed = sum(1 for task_id in self.task_ids
                        if task_id in tasks and tasks[task_id].status == "completed")
        return round(completed / len(self.task_ids) * 100, 1)

    def to_dict(self) -> dict:
        return {"id": self.id, "owner_id": self.owner_id, "title": self.title,
                "description": self.description, "due_date": self.due_date,
                "task_ids": self.task_ids}

    @classmethod
    def from_dict(cls, data: dict):
        return cls(data["title"], data.get("description", ""), data["due_date"],
                   data["id"], data["owner_id"], data.get("task_ids", []))

    def __str__(self) -> str:
        return f"{self.title} (due {self.due_date})"