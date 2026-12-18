"""NexusPM command-line entry point."""
import argparse
import logging
from rich.console import Console
from service import ProjectService
from utils.display import show_dashboard, show_table

console = Console()


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI parser and all supported subcommands."""
    parser = argparse.ArgumentParser(
        prog="nexus", description="NexusPM — a local project and task management CLI"
    )
    commands = parser.add_subparsers(dest="command", required=True)

    user = commands.add_parser("add-user", help="Register a workspace user")
    user.add_argument("--name", required=True)
    user.add_argument("--email", required=True)

    project = commands.add_parser("add-project", help="Create a project for a user")
    project.add_argument("--user", required=True, help="Owner's exact name")
    project.add_argument("--title", required=True)
    project.add_argument("--description", default="No description provided")
    project.add_argument("--due-date", required=True, help="YYYY-MM-DD")

    task = commands.add_parser("add-task", help="Add a task to a project")
    task.add_argument("--project", required=True, help="Exact project title")
    task.add_argument("--title", required=True)
    task.add_argument("--assigned-to", default="")
    task.add_argument("--priority", choices=["low", "medium", "high", "urgent"], default="medium")

    commands.add_parser("list-users", help="Display registered users")

    projects = commands.add_parser("list-projects", help="Display projects")
    projects.add_argument("--user", help="Filter by owner name")

    tasks = commands.add_parser("list-tasks", help="Display tasks")
    tasks.add_argument("--project", help="Filter by project title")

    update_task = commands.add_parser("update-task", help="Change task details")
    update_task.add_argument("--id", required=True)
    update_task.add_argument("--status", choices=["pending", "in-progress", "completed"])
    update_task.add_argument("--priority", choices=["low", "medium", "high", "urgent"])
    update_task.add_argument("--title")

    complete = commands.add_parser("complete-task", help="Mark a task as completed")
    complete.add_argument("--id", required=True)

    update_project = commands.add_parser("update-project", help="Edit a project")
    update_project.add_argument("--id", required=True)
    update_project.add_argument("--title")
    update_project.add_argument("--description")
    update_project.add_argument("--due-date")

    delete = commands.add_parser("delete-task", help="Delete a task")
    delete.add_argument("--id", required=True)

    commands.add_parser("dashboard", help="Show workspace statistics")
    return parser


def run(args=None) -> int:
    """Parse and execute a command; return a process exit code."""
    parser = build_parser()
    options = parser.parse_args(args)
    service = ProjectService()
    try:
        if options.command == "add-user":
            item = service.add_user(options.name, options.email)
            console.print(f"[green]User created:[/green] {item} [dim](ID: {item.id})[/dim]")
        elif options.command == "add-project":
            item = service.add_project(options.user, options.title, options.description, options.due_date)
            console.print(f"[green]Project created:[/green] {item} [dim](ID: {item.id})[/dim]")
        elif options.command == "add-task":
            item = service.add_task(options.project, options.title, options.assigned_to, options.priority)
            console.print(f"[green]Task created:[/green] {item} [dim](ID: {item.id})[/dim]")
        elif options.command == "list-users":
            show_table("Workspace users", ["ID", "Name", "Email", "Projects"],
                       [(u.id, u.name, u.email, len(u.project_ids)) for u in service.users.values()])
        elif options.command == "list-projects":
            items = service.list_projects(options.user)
            show_table("Projects", ["ID", "Title", "Owner", "Due", "Tasks", "Progress"],
                       [(p.id, p.title, service.users[p.owner_id].name, p.due_date,
                         len(p.task_ids), f"{p.progress(service.tasks)}%") for p in items])
        elif options.command == "list-tasks":
            items = service.list_tasks(options.project)
            show_table("Tasks", ["ID", "Project", "Title", "Status", "Priority", "Assignee"],
                       [(t.id, service.projects[t.project_id].title, t.title, t.status,
                         t.priority, service.users[t.assigned_to].name if t.assigned_to in service.users else "Unassigned")
                        for t in items])
        elif options.command in ("update-task", "complete-task"):
            status = "completed" if options.command == "complete-task" else options.status
            item = service.update_task(options.id, status=status,
                                       priority=getattr(options, "priority", None),
                                       title=getattr(options, "title", None))
            console.print(f"[green]Task updated:[/green] {item} [dim](ID: {item.id})[/dim]")
        elif options.command == "update-project":
            item = service.update_project(options.id, options.title, options.description, options.due_date)
            console.print(f"[green]Project updated:[/green] {item}")
        elif options.command == "delete-task":
            service.delete_task(options.id)
            console.print("[green]Task deleted successfully.[/green]")
        elif options.command == "dashboard":
            show_dashboard(service.users, service.projects, service.tasks)
        return 0
    except (ValueError, KeyError) as error:
        console.print(f"[red]Error:[/red] {error}")
        return 1


if __name__ == "__main__":
    logging.basicConfig(filename="nexuspm.log", level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s")
    raise SystemExit(run())
