"""Application services: coordinate models, relationships and JSON storage."""
from uuid import uuid4
from models import User, Project, Task
from utils.storage import load_data, save_data
from utils.validators import find_by_name


class ProjectService:
    """Provide validated operations for the complete NexusPM workspace."""

    def __init__(self):
        """Load all collections into ID-keyed model dictionaries."""
        self.users = {item["id"]: User.from_dict(item) for item in load_data("users")}
        self.projects = {item["id"]: Project.from_dict(item) for item in load_data("projects")}
        self.tasks = {item["id"]: Task.from_dict(item) for item in load_data("tasks")}

    @staticmethod
    def _id() -> str:
        """Generate a short, collision-resistant record identifier."""
        return uuid4().hex[:8]

    def _save(self) -> None:
        """Persist all three collections after a successful operation."""
        save_data("users", [item.to_dict() for item in self.users.values()])
        save_data("projects", [item.to_dict() for item in self.projects.values()])
        save_data("tasks", [item.to_dict() for item in self.tasks.values()])

    def add_user(self, name: str, email: str) -> User:
        """Create a user after checking that the email is unique."""
        if any(user.email == email.strip().lower() for user in self.users.values()):
            raise ValueError("A user with that email already exists.")
        user = User(name, email, self._id())
        self.users[user.id] = user
        self._save()
        return user

    def add_project(self, user_name: str, title: str, description: str, due_date: str) -> Project:
        """Create a project and attach it to its owner."""
        owner = find_by_name(self.users, user_name, "name")
        if any(project.owner_id == owner.id and project.title.casefold() == title.strip().casefold()
               for project in self.projects.values()):
            raise ValueError("That user already owns a project with this title.")
        project = Project(title, description, due_date, self._id(), owner.id)
        self.projects[project.id] = project
        owner.add_project(project.id)
        self._save()
        return project

    def add_task(self, project_title: str, title: str, assigned_to: str, priority: str) -> Task:
        """Create a task and attach it to a project, validating its assignee."""
        project = find_by_name(self.projects, project_title, "title")
        assignee = ""
        if assigned_to:
            user = find_by_name(self.users, assigned_to, "name")
            assignee = user.id
        task = Task(title, self._id(), project.id, assigned_to=assignee, priority=priority)
        self.tasks[task.id] = task
        project.add_task(task.id)
        self._save()
        return task

    def update_task(self, task_id: str, status=None, priority=None, title=None) -> Task:
        """Update selected task fields without changing unspecified fields."""
        task = self.tasks.get(task_id)
        if task is None:
            raise ValueError(f"Task ID '{task_id}' was not found.")
        if title is not None:
            task.title = title
        if status is not None:
            task.status = status
        if priority is not None:
            task.priority = priority
        self._save()
        return task

    def update_project(self, project_id: str, title=None, description=None, due_date=None) -> Project:
        """Update selected project fields."""
        project = self.projects.get(project_id)
        if project is None:
            raise ValueError(f"Project ID '{project_id}' was not found.")
        if title is not None:
            project.title = title
        if description is not None:
            project.description = description
        if due_date is not None:
            project.due_date = due_date
        self._save()
        return project

    def list_projects(self, user_name=None) -> list:
        """Return all projects, optionally filtered by owner name."""
        if user_name:
            owner = find_by_name(self.users, user_name, "name")
            return [p for p in self.projects.values() if p.owner_id == owner.id]
        return list(self.projects.values())

    def list_tasks(self, project_title=None) -> list:
        """Return all tasks, optionally filtered by project title."""
        if project_title:
            project = find_by_name(self.projects, project_title, "title")
            return [t for t in self.tasks.values() if t.project_id == project.id]
        return list(self.tasks.values())

    def delete_task(self, task_id: str) -> None:
        """Delete a task and remove its ID from its parent project."""
        task = self.tasks.pop(task_id, None)
        if task is None:
            raise ValueError(f"Task ID '{task_id}' was not found.")
        project = self.projects.get(task.project_id)
        if project and task_id in project.task_ids:
            project.task_ids.remove(task_id)
        self._save()
