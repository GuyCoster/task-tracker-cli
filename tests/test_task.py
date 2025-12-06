from datetime import datetime

import pytest

from task_tracker_cli.task import (
    DescriptionEmptyOrWhitespaceError,
    DescriptionLenghtError,
    Status,
    Task,
)


@pytest.fixture
def valid_task_params() -> dict:
    return {
        "id": 1,
        "description": "Task description",
        "status": Status.default(),
        "created_at": datetime(2025, 1, 1, 10, 0, 0),
        "updated_at": datetime(2025, 1, 1, 10, 0, 0),
    }


@pytest.mark.parametrize("valid_status", Status.items())
def test_valid_task_creation(valid_task_params, valid_status):
    params = valid_task_params.copy()
    params["status"] = valid_status
    task = Task(**params)

    assert task.id == params["id"]
    assert task.description == params["description"]
    assert task.status == params["status"]
    assert task.created_at == params["created_at"]
    assert task.updated_at == params["updated_at"]


def test_default_values_valid_task_creation(valid_task_params):
    task_id = valid_task_params["id"]
    task_description = valid_task_params["description"]

    before = datetime.now()
    task = Task(task_id, task_description)
    after = datetime.now()

    assert task.id == task_id
    assert task.description == task_description
    assert task.status == Status.default()
    assert before <= task.created_at <= after
    assert before <= task.updated_at <= after


def test_invalid_id_raises_type_error():
    invalid_id = "1"
    with pytest.raises(TypeError) as exc_info:
        Task(id=invalid_id, description="Valid description")

    assert f"Invalid type for id: expected int, got {type(invalid_id).__name__}" in str(
        exc_info.value
    )


def test_invalid_description_raises_type_error():
    invalid_description = 11223
    with pytest.raises(TypeError) as exc_info:
        Task(id=1, description=invalid_description)

    assert (
        f"Invalid type for description: expected str, got {type(invalid_description).__name__}"
        in str(exc_info.value)
    )


@pytest.mark.parametrize("invalid_description", ["", "   ", "\n", "\t"])
def test_empty_description_raises_value_error(invalid_description):
    with pytest.raises(DescriptionEmptyOrWhitespaceError) as exc_info:
        Task(id=1, description=invalid_description)

    assert "Invalid description: cannot be empty or just whitespace." in str(
        exc_info.value
    )


def test_long_description_raises_value_error():
    invalid_description = "a" * 51
    with pytest.raises(DescriptionLenghtError) as exc_info:
        Task(id=1, description=invalid_description)

    assert "length cannot exceed 50 characters" in str(exc_info.value)
    assert f"[Got: {len(invalid_description)}]" in str(exc_info.value)


@pytest.mark.parametrize("invalid_status", ["not-complited", "panding", "complited"])
def test_invalid_status_raises_value_error(valid_task_params, invalid_status):
    params = valid_task_params.copy()
    params["status"] = invalid_status

    with pytest.raises(ValueError) as exc_info:
        Task(**params)

    assert "Invalid status" in str(exc_info.value)
    assert f"[Got: '{invalid_status}']" in str(exc_info.value)


def test_invalid_created_at_type_raises_type_error(valid_task_params):
    params = valid_task_params.copy()
    invalid_time = "2025-10-10 23:04:33"
    params["created_at"] = invalid_time

    with pytest.raises(TypeError) as exc_info:
        Task(**params)

    assert "Invalid type for created_at" in str(exc_info.value)
    assert f"got {type(invalid_time).__name__}" in str(exc_info.value)
