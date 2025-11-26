# Task Tracker CLI

Task Tracker is a project that provides a simple command-line interface (CLI) for tracking and managing tasks. It allows users to monitor what needs to be done, what has been completed, and what is currently in progress. This project serves as a practical application for honing programming skills, particularly in areas such as filesystem interaction, user input handling, and CLI application development.

## Features

- Add, update, and delete tasks.
- Change a task's status (e.g., mark as "in-progress", mark as "done").
- View tasks, with filters for status (done, not done, in progress).

## Requirements

To install and run this project, you will need to have the following installed on your system:

-   **Python 3.10 or newer**
-   **Git**

## File Structure

```
.
├── src/
│   └── task_tracker_cli/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── storage.py
│       ├── task.py
│       └── task_manager.py
├── tests/
│   ├── test_storage.py
│   ├── test_task.py
│   └── test_task_manager.py
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock
```

## Installation

To get started with the Task Tracker CLI, follow these steps:

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/YOUR_USERNAME/task-tracker-cli.git
    ```
    *(Remember to replace `YOUR_USERNAME` with your actual GitHub username or the organization's name.)*

2.  **Navigate to the project directory:**
    ```sh
    cd task-tracker-cli
    ```

3.  **Install `uv` (if you haven't already):**
    ```sh
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
    *(`uv` is a fast Python package installer and resolver.)*

4.  **Install the Task Tracker CLI:**
    ```sh
    uv tool install -e .
    ```
    *(This command installs the project in editable mode, making the `task-cli` command available in your shell.)*

## Usage

```sh
# Adding a new task
task-cli add "Buy groceries"
# Output: Task added successfully (ID: 1)

# Updating and deleting tasks
task-cli update 1 "Buy groceries and cook dinner"
task-cli delete 1

# Marking a task as in progress or done
task-cli mark-in-progress 1
task-cli mark-done 1

# Listing all tasks
task-cli list

# Listing tasks by status
task-cli list done
task-cli list todo
task-cli list in-progress
```

