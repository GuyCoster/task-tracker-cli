import argparse

from task_tracker_cli.task import DescriptionError

from .storage import JsonStorage
from .task_manager import TaskManager


def parse_arguments():
    # parser
    parser = argparse.ArgumentParser(
        description="A command-line tool for tracking and managing tasks."
    )
    subparser = parser.add_subparsers(dest="command", help="Available commands")

    # add
    add_p = subparser.add_parser("add", help="Add a new task.")
    add_p.add_argument("description", help="The description of the task.")

    # update
    p_update = subparser.add_parser("update", help="Update an existing task.")
    p_update.add_argument("task_id", help="The ID of the task to update.")
    p_update.add_argument("description", help="The new description for the task.")

    # delete
    p_delete = subparser.add_parser("delete", help="Delete a task.")
    p_delete.add_argument("task_id", help="The ID of the task to delete.")

    # mark-in-progress
    p_mark_in_progress = subparser.add_parser(
        "mark-in-progress", help="Mark a task as in progress."
    )
    p_mark_in_progress.add_argument(
        "task_id", help="The ID of the task to mark as in progress."
    )

    # mark done
    p_mark_done = subparser.add_parser("mark-done", help="Mark a task as done.")
    p_mark_done.add_argument("task_id", help="The ID of the task to mark as done.")

    # list
    p_list = subparser.add_parser("list", help="List tasks.")
    p_list.add_argument(
        "status",
        nargs="?",
        choices=["todo", "done", "in-progress"],
        default=None,
        help="Optional status filter (todo, done, or in-progress).",
    )

    return parser.parse_args()


def main():
    args = parse_arguments()
    storage = JsonStorage("data/tasks.json")

    with TaskManager(storage) as manager:
        match args.command:
            case "add":
                try:
                    task = manager.add_task(description=args.description)
                    print(f"Task added successfully (ID: {task.id})")
                except DescriptionError as e:
                    print(e.message)

            case "update":
                print(args)
            case "delete":
                print(args)
            case "mark-in-progress":
                print(args)
            case "mark-done":
                print(args)
            case "list":
                print(args)


if __name__ == "__main__":
    main()
