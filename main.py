import argparse
from rich import print
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data
from utils.helpers import find_user, find_project, find_task


def add_user(args):
    users = load_data()
    if find_user(users, args.name):
        print("[red]User already exists[/red]")
        return

    user = User(args.name, args.email)
    users.append(user)
    save_data(users)
    print("[green]User added successfully[/green]")


def list_users(args):
    users = load_data()
    table = Table(title="Users")
    table.add_column("Name")
    table.add_column("Email")

    for user in users:
        table.add_row(user.name, user.email)

    print(table)


def add_project(args):
    users = load_data()
    user = find_user(users, args.user)

    if not user:
        print("[red]User not found[/red]")
        return

    project = Project(args.title, args.description, args.due)
    user.add_project(project)
    save_data(users)
    print("[green]Project added[/green]")


def add_task(args):
    users = load_data()
    user = find_user(users, args.user)

    if not user:
        print("[red]User not found[/red]")
        return

    project = find_project(user, args.project)

    if not project:
        print("[red]Project not found[/red]")
        return

    task = Task(args.title, args.assigned)
    project.add_task(task)
    save_data(users)
    print("[green]Task added[/green]")


def complete_task(args):
    users = load_data()
    user = find_user(users, args.user)
    project = find_project(user, args.project)
    task = find_task(project, args.title)

    if task:
        task.complete()
        save_data(users)
        print("[green]Task marked as completed[/green]")
    else:
        print("[red]Task not found[/red]")


def main():
    parser = argparse.ArgumentParser(description="Project Tracker CLI")
    subparsers = parser.add_subparsers()

  
    parser_add_user = subparsers.add_parser("add-user")
    parser_add_user.add_argument("--name", required=True)
    parser_add_user.add_argument("--email", required=True)
    parser_add_user.set_defaults(func=add_user)

    
    parser_list_users = subparsers.add_parser("list-users")
    parser_list_users.set_defaults(func=list_users)

    parser_add_project = subparsers.add_parser("add-project")
    parser_add_project.add_argument("--user", required=True)
    parser_add_project.add_argument("--title", required=True)
    parser_add_project.add_argument("--description", default="")
    parser_add_project.add_argument("--due", default="")
    parser_add_project.set_defaults(func=add_project)

    # Add Task
    parser_add_task = subparsers.add_parser("add-task")
    parser_add_task.add_argument("--user", required=True)
    parser_add_task.add_argument("--project", required=True)
    parser_add_task.add_argument("--title", required=True)
    parser_add_task.add_argument("--assigned", default=None)
    parser_add_task.set_defaults(func=add_task)

  
    parser_complete_task = subparsers.add_parser("complete-task")
    parser_complete_task.add_argument("--user", required=True)
    parser_complete_task.add_argument("--project", required=True)
    parser_complete_task.add_argument("--title", required=True)
    parser_complete_task.set_defaults(func=complete_task)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()