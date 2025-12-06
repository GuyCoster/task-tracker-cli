import os

import pytest

from task_tracker_cli.storage import (
    JsonStorage,
    StorageError,
    StorageFileNotSuportedError,
    StorageLoadError,
    StorageSaveError,
)


@pytest.fixture
def valid_data() -> Dict:
    return {
        "id": 1,
        "description": "Test description",
        "status": "todo",
    }


def test_save_data_and_load_data(tmp_path, valid_data):
    storage_file = tmp_path / "test_task.json"
    storage = JsonStorage(storage_file)

    storage.save_data(valid_data)
    loaded_data = storage.load_data()

    assert loaded_data == valid_data


def test_init_method_creates_file_if_not_exists(tmp_path):
    is_empty = not any(tmp_path.iterdir())
    assert is_empty
    storage_file = tmp_path / "data.json"

    storage = JsonStorage(storage_file)

    assert any(tmp_path.iterdir())
    assert storage.filepath.exists()


def test_inti_method_raises_StoraFileNotSupportedError_when_invalid_file_format(
    tmp_path,
):
    invalid_file = tmp_path / "invalid.txt"

    with pytest.raises(StorageFileNotSuportedError):
        JsonStorage(invalid_file)


def test_init_method_raises_StorageEror_when_permission_denide(tmp_path):
    os.chmod(tmp_path, 0o444)
    storage_file = tmp_path / "protected_data.json"

    with pytest.raises(StorageError):
        JsonStorage(storage_file)


def test_init_method_raises_StorageError_when_parent_dir_do_not_exists():
    storage_file_without_a_parent = "unexisting/parented.json"

    with pytest.raises(StorageError):
        JsonStorage(storage_file_without_a_parent)


def test_save_data_raises_StorageSaveError_when_invalid_json_data(tmp_path):
    storage_file = tmp_path / "data.json"
    storage = JsonStorage(storage_file)

    with pytest.raises(StorageSaveError):
        storage.save_data(set([1, 2, 3]))


def test_load_data_raises_StorageLoadError_when_file_is_currupted(tmp_path):
    storage_file = tmp_path / "data.json"
    storage = JsonStorage(storage_file)
    corrupted_json = """
    {
        "name": "Alice",
        "age": 30,
        "items": ["a", "b", "c"
    """
    storage.filepath.write_text(corrupted_json)

    with pytest.raises(StorageLoadError):
        storage.load_data()
