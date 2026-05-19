# Imports
from enum import Enum
import typer
import json
from datetime import datetime, date
from typing import Annotated
from rich.panel import Panel
from rich.console import Console

# File path
FILE_PATH = "todolist.json"

# Typer
app = typer.Typer(no_args_is_help=True)

# Rich console
console = Console()


class TaskFilter(str, Enum):
    none = "none"
    overdue = "overdue"
    today = "today"
    upcoming = "upcoming"
    no_due_date = "no_due_date"


class TaskSort(str, Enum):
    none = "none"
    due_asc = "due_asc"
    due_desc = "due_desc"


# Load
def load_tasks():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("No task list file found. Creating new file.")
        return []
    except json.JSONDecodeError as e:
        print(f"Corrupted task list file — {e}")
        return []


# Save
def save_tasks(task_list):
    # Task ID is dynamic and gets set to index position on every save
    for task in task_list:
        task["id"] = task_list.index(task)
    with open(FILE_PATH, "w") as file:
        json.dump(task_list, file)


# Validate task ID
def validate_task_id(task_list, task_id):
    if task_id > len(task_list) - 1 or task_id < 0:
        print(f"\x1b[91mTask with ID {task_id} does not exist.\x1b[0m")
        return False
    else:
        return True


# Date functions
def get_today_date():
    return datetime.today().strftime("%Y-%m-%d")


def validate_due_date(date_str):
    if not date_str:
        return True, None
    try:
        parsed = datetime.strptime(date_str, "%Y-%m-%d").date()
        return True, parsed
    except ValueError:
        return False, None


def parse_due_date(date_str):
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return None


def is_overdue(due_date_str):
    if not due_date_str:
        return False
    parsed = parse_due_date(due_date_str)
    if parsed is None:
        return False
    return parsed < date.today()


def is_today(due_date_str):
    if not due_date_str:
        return False
    parsed = parse_due_date(due_date_str)
    if parsed is None:
        return False
    return parsed == date.today()


def is_upcoming(due_date_str):
    if not due_date_str:
        return False
    parsed = parse_due_date(due_date_str)
    if parsed is None:
        return False
    return parsed > date.today()


def days_until_due(due_date_str):
    if not due_date_str:
        return None
    parsed = parse_due_date(due_date_str)
    if parsed is None:
        return None
    return (parsed - date.today()).days


def format_due_date_indicator(due_date_str, completed):
    if not due_date_str or completed:
        return ""

    days = days_until_due(due_date_str)

    if days < 0:
        return "[bold red][OVERDUE][/]"
    elif days == 0:
        return "[bold yellow][TODAY][/]"
    elif days <= 3:
        return "[bold green][SOON][/]"
    else:
        return ""


# Filter functions
def filter_overdue(task_list):
    return [
        task
        for task in task_list
        if task.get("due_date")
        and is_overdue(task["due_date"])
        and not task["completed"]
    ]


def filter_today(task_list):
    return [
        task
        for task in task_list
        if task.get("due_date") and is_today(task["due_date"])
    ]


def filter_upcoming(task_list):
    return [
        task
        for task in task_list
        if task.get("due_date") and is_upcoming(task["due_date"])
    ]


def filter_no_due_date(task_list):
    return [task for task in task_list if not task.get("due_date")]


# Sort functions
def sort_by_due_date_asc(task_list):
    with_date = [t for t in task_list if t.get("due_date")]
    without_date = [t for t in task_list if not t.get("due_date")]
    with_date.sort(key=lambda t: t["due_date"])
    return with_date + without_date


def sort_by_due_date_desc(task_list):
    with_date = [t for t in task_list if t.get("due_date")]
    without_date = [t for t in task_list if not t.get("due_date")]
    with_date.sort(key=lambda t: t["due_date"], reverse=True)
    return with_date + without_date


# Add task
@app.command()
def add(
    title: Annotated[
        str,
        typer.Argument(help="Task title"),
    ],
    notes: Annotated[
        str,
        typer.Option(help="Task notes"),
    ] = "",
    due_date: Annotated[
        str,
        typer.Option(help="Due date in format YYYY-MM-DD"),
    ] = "",
):
    """
    Add task
    """
    task_list = load_tasks()
    today = get_today_date()
    title = title.strip()
    if title == "":
        print("\x1b[91mTitle can't be empty.\x1b[0m")
        return -1
    notes = notes.strip()

    # Due date input and validation
    due_date = due_date.strip()
    if due_date != "":
        is_valid, parsed = validate_due_date(due_date)
        if not is_valid:
            print("\x1b[91mInvalid date format. Use YYYY-MM-DD.\x1b[0m")
            return -1

    new_task = {
        "id": "",
        "title": title,
        "notes": notes,
        "completed": False,
        "created_at": today,
        "due_date": due_date if due_date else None,
    }
    task_list.append(new_task)
    save_tasks(task_list)
    print("\n\x1b[92mTask added.\x1b[0m")
    return


# List tasks
@app.command()
def list(
    filter: Annotated[
        TaskFilter,
        typer.Option(help="Filter tasks"),
    ] = TaskFilter.none,
    sort: Annotated[
        TaskSort,
        typer.Option(help="Sort tasks"),
    ] = TaskSort.none,
    search: Annotated[
        str,
        typer.Option(help="Filter list by search term"),
    ] = "",
    show_completed: Annotated[
        bool, typer.Option("--show-completed", help="Include completed tasks")
    ] = False,
):
    """
    List tasks
    """
    task_list = load_tasks()
    if not show_completed:
        task_list = [task for task in task_list if not task["completed"]]
    if task_list == []:
        print("No tasks yet.")

    if search:
        matches = []
        for task in task_list:
            if (
                search.lower() in task["title"].lower()
                or search.lower() in task["notes"].lower()
            ):
                matches.append(task)
        task_list = matches
        if not matches:
            print("No matching tasks found.")
            return

    match filter:
        case TaskFilter.none:
            filtered_list = task_list
        case TaskFilter.overdue:
            filtered_list = filter_overdue(task_list)
        case TaskFilter.today:
            filtered_list = filter_today(task_list)
        case TaskFilter.upcoming:
            filtered_list = filter_upcoming(task_list)
        case TaskFilter.no_due_date:
            filtered_list = filter_no_due_date(task_list)

    if not filtered_list:
        print("No tasks match the selected filter.")
        return

    match sort:
        case TaskSort.due_asc:
            display_list = sort_by_due_date_asc(filtered_list)
        case TaskSort.due_desc:
            display_list = sort_by_due_date_desc(filtered_list)
        case TaskSort.none:
            display_list = filtered_list
    for task in display_list:
        indicator = format_due_date_indicator(task.get("due_date"), task["completed"])
        due_date_display = task.get("due_date") or "No due date"

        if task["completed"]:
            completed_line = "[bold green]Completed: True[/]"
        else:
            completed_line = "[dim]Completed: False[/]"

        content = (
            f"ID: {task['id']}\t{indicator}\n"
            f"[bold]{task['title']}[/bold]\n"
            f"  {task['notes']}\n"
            f"{completed_line}\n"
            f"Due: {due_date_display}"
        )

        if "[OVERDUE]" in indicator:
            border_style = "bold red"
        elif "[TODAY]" in indicator:
            border_style = "bold yellow"
        elif "[SOON]" in indicator:
            border_style = "bold green"
        else:
            border_style = "dim" if task["completed"] else "default"

        panel = Panel(
            content,
            border_style=border_style,
            padding=(0, 1),
            expand=False,
        )
        console.print(panel)


# Edit tasks
@app.command()
def edit(
    task_id: Annotated[
        int,
        typer.Argument(help="ID of the task"),
    ],
    title: Annotated[
        str,
        typer.Option(help="Task title"),
    ] = "",
    notes: Annotated[
        str,
        typer.Option(help="Task notes"),
    ] = "",
    due_date: Annotated[
        str,
        typer.Option(help="Due date in format YYYY-MM-DD"),
    ] = "",
):
    """
    Edit task
    """
    # TODO: re-add the ability to clear notes and due date
    # have to find a way to get optional parameters without default value
    # or check if parameter is actually passed
    task_list = load_tasks()
    if len(task_list) == 0:
        print("No tasks yet.")
        return
    if validate_task_id(task_list, task_id):
        if title:
            if title.strip() == "":
                print("\x1b[91mTitle can't be empty. Title not changed.\x1b[0m")
            else:
                task_list[task_id]["title"] = title.strip()
        if notes:
            task_list[task_id]["notes"] = notes.strip()
        if due_date:
            new_due = due_date.strip()
            is_valid, parsed = validate_due_date(new_due)
            if is_valid:
                task_list[task_id]["due_date"] = new_due
            else:
                print("\x1b[91mInvalid date format. Due date not changed.\x1b[0m")
        if not title and not notes and not due_date:
            print("Nothing changed.")
            return
        save_tasks(task_list)
        print("\x1b[92mTask edited.\x1b[0m")


# Mark task done
@app.command()
def done(
    task_id: Annotated[
        int,
        typer.Argument(help="ID of the task"),
    ],
):
    """
    Mark task done
    """
    task_list = load_tasks()
    if len(task_list) == 0:
        print("No tasks yet.")
        return
    if validate_task_id(task_list, task_id):
        task_list[task_id]["completed"] = True
        save_tasks(task_list)
        print("\x1b[92mTask marked complete.\x1b[0m")


# Mark task undone
@app.command()
def undone(
    task_id: Annotated[
        int,
        typer.Argument(help="ID of the task"),
    ],
):
    """
    Mark task undone
    """
    task_list = load_tasks()
    if len(task_list) == 0:
        print("No tasks yet.")
        return
    if validate_task_id(task_list, task_id):
        task_list[task_id]["completed"] = False
        save_tasks(task_list)
        print("\x1b[92mTask marked not complete.\x1b[0m")


# Delete task
@app.command()
def delete(
    task_id: Annotated[
        int,
        typer.Argument(help="ID of the task"),
    ],
):
    """
    Delete task
    """
    task_list = load_tasks()
    if len(task_list) == 0:
        print("No tasks yet.")
        return
    if validate_task_id(task_list, task_id):
        if typer.confirm(
            f'Are you sure you want to delete the task "{task_list[task_id]["title"]}"?',
            abort=True,
        ):
            task_list.pop(task_id)
            save_tasks(task_list)
            print("\x1b[92mTask deleted.\x1b[0m")


if __name__ == "__main__":
    app()
