from .storage import JsonStorage
from .task import DescriptionError, Task


class TaskManager:
    def __init__(self, storage: JsonStorage) -> None:
        self._storage: JsonStorage = storage
        self._tasks: list[Task] = [
            Task.from_dict(task) for task in self._storage.load_data()
        ]

    @property
    def _get_next_id(self) -> int:
        return max([task.id for task in self._tasks]) + 1 if self._tasks else 1

    def add_task(self, description: str) -> Task:
        """Adds a new task.

        Raises:
            DescriptionError: If the description is invalid (e.g., empty, whitespace, or too long).
        """
        try:
            task = Task(id=self._get_next_id, description=description)
        except DescriptionError as e:
            raise

        self._tasks.append(task)
        return task

    def save_changes(self) -> None:
        tasks: list[dict] = [task.to_dict() for task in self._tasks]
        self._storage.save_data(tasks)

    def __enter__(self) -> self:
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.save_changes()
