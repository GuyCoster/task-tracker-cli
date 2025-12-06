import json
from json.decoder import JSONDecodeError
from pathlib import Path
from typing import Dict, List, TypeAlias, Union

JsonData: TypeAlias = Union[
    Dict[str, "JsonData"], List["JsonData"], str, int, float, bool, None
]


# --- Custom Exceptions for JsonStorage ---
class StorageError(Exception):
    """Base exception for storage-related errors."""

    pass


class StorageFileNotSuportedError(StorageError):
    """Raised when invalid file format is given to constructor."""

    pass


class StorageLoadError(StorageError):
    """Raised for errors during the task loading process."""

    pass


class StorageSaveError(StorageError):
    """Raised for errors during the task saving process."""

    pass


class JsonStorage:
    def __init__(self, filename: str | Path) -> None:
        self.filepath: Path = Path(filename)

        if self.filepath.suffix != ".json":
            raise StorageFileNotSuportedError(
                f"Provided file format '{self.filepath.suffix} is not supported. Needs to be '.json'.'"
            )

        # Ensure directory exists and is accessible
        try:
            self.filepath.parent.stat()

        except Exception as e:
            raise StorageError(
                f"Cannot access directory '{self.filepath.parent}'. Original error: {e}"
            ) from e

        # Ensure file is created if do not exists and is accessible
        try:
            self.filepath.stat()

        except FileNotFoundError:
            try:
                self.filepath.write_text("[]", encoding="utf-8")
            except Exception as e:
                raise StorageLoadError(
                    f"Failed to create storage file '{self.filepath}'. Original error: {e}"
                ) from e

        except PermissionError as e:
            raise StorageLoadError(
                f"Permission denied to access '{self.filepath}'. Original error: {e}"
            ) from e

        except OSError as e:
            raise StorageLoadError(
                f"Unexpected error when accessing '{self.filepath}'. Original error: {e}"
            ) from e

    def load_data(self) -> JsonData:
        try:
            data = self.filepath.read_text(encoding="utf-8")
            return json.loads(data)

        except JSONDecodeError as e:
            raise StorageLoadError(
                f"JSON in '{self.filepath}' is corrupted. Original error: {e}"
            ) from e

        except Exception as e:
            raise StorageError(
                f"Failed to read '{self.filepath}'. Original error: {e}"
            ) from e

    def save_data(self, data: JsonData) -> None:
        try:
            new = Path(self.filepath.parent / "tmp.json")

            json_text = json.dumps(data, indent=4)
            new.write_text(json_text, encoding="utf-8")

            new.rename(self.filepath)
        except TypeError as e:
            raise StorageSaveError(
                f"Data is not JSON serializable. Original error: {e}"
            ) from e

        except Exception as e:
            raise StorageSaveError(
                f"Failed to write to '{self.filepath}'. Original error: {e}"
            ) from e


# ---- What I learned working on this class ----
#
# 1. It is not safe to create directories
#   - What if class user add nested directory layer by mistake?
#   - What if typo is in filepath?
#
# 2. Not to write data to original file
#   - What if proces is stoped before it end's
