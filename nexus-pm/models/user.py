"""User model and user-to-project relationship."""
from .person import Person


class User(Person):
    """A NexusPM user who can own multiple projects."""

    def __init__(self, name: str, email: str, user_id: str, project_ids=None):
        super().__init__(name, email)
        self.id = user_id
        self.project_ids = list(project_ids or [])

    def add_project(self, project_id: str) -> None:
        """Attach a project to this user without duplicating the relationship."""
        if project_id not in self.project_ids:
            self.project_ids.append(project_id)

    def to_dict(self) -> dict:
        """Convert the user into JSON-serializable data."""
        return {"id": self.id, "name": self.name, "email": self.email,
                "project_ids": self.project_ids}

    @classmethod
    def from_dict(cls, data: dict):
        """Rebuild a user from stored data."""
        return cls(data["name"], data["email"], data["id"], data.get("project_ids", []))

    def __str__(self) -> str:
        """Return a concise user summary."""
        return f"{self.name} ({self.email}) — {len(self.project_ids)} project(s)"
