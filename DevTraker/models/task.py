

class Task:

    STATUSES = ("pending", "in-progress", "completed")
    PRIORITIES = ("low", "medium", "high", "urgent")

    def __init__(self, title: str, task_id: str, project_id: str,
                 status="pending", assigned_to="", priority="medium"):
        self.id = task_id
        self.project_id = project_id
        self.title = title
        self.status = status
        self.assigned_to = assigned_to
        self.priority = priority

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Task title cannot be empty.")
        self._title = value.strip()

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str) -> None:
        value = str(value).lower().strip()
        if value not in self.STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(self.STATUSES)}")
        self._status = value

    @property
    def priority(self) -> str:
        return self._priority

    @priority.setter
    def priority(self, value: str) -> None:
        value = str(value).lower().strip()
        if value not in self.PRIORITIES:
            raise ValueError(f"Priority must be one of: {', '.join(self.PRIORITIES)}")
        self._priority = value

    def complete(self) -> None:
        self.status = "completed"

    def to_dict(self) -> dict:
        return {"id": self.id, "project_id": self.project_id, "title": self.title,
                "status": self.status, "assigned_to": self.assigned_to,
                "priority": self.priority}

    @classmethod
    def from_dict(cls, data: dict):
        return cls(data["title"], data["id"], data["project_id"],
                   data.get("status", "pending"), data.get("assigned_to", ""),
                   data.get("priority", "medium"))

    def __str__(self) -> str:
        return f"{self.title} [{self.status} | {self.priority}]"