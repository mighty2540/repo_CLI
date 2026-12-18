"""Rich-powered terminal presentation."""
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import BarColumn, Progress, TextColumn

console = Console()


def show_table(title: str, columns: list, rows: list) -> None:
    """Render rows in a consistently styled terminal table."""
    table = Table(title=title, header_style="bold cyan", border_style="blue")
    for column in columns:
        table.add_column(column)
    for row in rows:
        table.add_row(*[str(value) for value in row])
    console.print(table)


def show_dashboard(users: dict, projects: dict, tasks: dict) -> None:
    """Display high-level workspace statistics and completion progress."""
    completed = sum(task.status == "completed" for task in tasks.values())
    percent = round(completed / len(tasks) * 100, 1) if tasks else 0
    summary = (f"[bold]Users:[/bold] {len(users)}    "
               f"[bold]Projects:[/bold] {len(projects)}    "
               f"[bold]Tasks:[/bold] {len(tasks)}\n"
               f"[green]Completed:[/green] {completed}    "
               f"[yellow]Remaining:[/yellow] {len(tasks) - completed}    "
               f"[bold]Overall completion:[/bold] {percent}%")
    console.print(Panel(summary, title="NexusPM Workspace", border_style="cyan"))
    with Progress(TextColumn("Workspace progress"), BarColumn(), TextColumn("{task.percentage:>3.0f}%"),
                  console=console) as progress:
        progress.add_task("overall", total=100, completed=percent)
