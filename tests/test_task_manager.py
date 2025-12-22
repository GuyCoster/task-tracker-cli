from unittest.mock import MagicMock

import pytest

from task_tracker_cli.storage import JsonStorage
from task_tracker_cli.task import (
    DescriptionEmptyOrWhitespaceError,
    DescriptionLenghtError,
)
from task_tracker_cli.task_manager import TaskManager

FAKE_DATA = [
    {
        "id": 1,
        "description": "Initial setup task",
        "status": "done",
        "created_at": "2025-12-06T19:30:31.905678Z",
        "updated_at": "2025-12-06T19:30:31.905678Z",
    },
    {
        "id": 2,
        "description": "Design user interface mockup",
        "status": "todo",
        "created_at": "2025-12-06T19:30:31.915678Z",
        "updated_at": "2025-12-06T19:30:31.915678Z",
    },
    {
        "id": 3,
        "description": "Implement authentication service",
        "status": "in-progress",
        "created_at": "2025-12-06T19:30:31.935678Z",
        "updated_at": "2025-12-06T19:30:31.935778Z",
    },
]


@pytest.fixture
def storage_mock() -> MagicMock:
    mock = MagicMock(spec=JsonStorage)
    mock.load_data.return_value = FAKE_DATA
    return mock


def test_task_manager_instance_creation(storage_mock):
    manager = TaskManager(storage=storage_mock)

    assert len(manager._tasks) == len(FAKE_DATA)


def test_add_task_adds_task_to_task_list_and_return_it(storage_mock):
    manager = TaskManager(storage=storage_mock)
    task_description = "Buy vitamines"
    next_id = manager._get_next_id

    task = manager.add_task(description=task_description)

    assert task.id == next_id
    assert task.description == task_description
    assert manager._tasks[-1] == task


@pytest.mark.parametrize("invalid_description", [" ", "", "   ", "\n", "\t"])
def test_add_task_raises_DescriptionEmptyOrWhitespaceError(
    storage_mock, invalid_description
):
    manager = TaskManager(storage=storage_mock)

    with pytest.raises(DescriptionEmptyOrWhitespaceError):
        manager.add_task(description=invalid_description)


def test_add_task_raises_DescriptionLengthError(storage_mock):
    manager = TaskManager(storage=storage_mock)

    with pytest.raises(DescriptionLenghtError):
        manager.add_task(description="a" * 51)
