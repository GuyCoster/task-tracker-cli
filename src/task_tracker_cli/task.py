from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum


class DescriptionError(Exception):
    pass


class DescriptionEmptyOrWhitespaceError(DescriptionError):
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class DescriptionLenghtError(DescriptionError):
    def __init__(self, message):
        self.message = message
        super().__init__(message)


class Status(Enum):
    TODO = "todo"
    IN_PROGRESS = "in-progress"
    DONE = "done"

    @classmethod
    def default(cls) -> Status:
        return cls.TODO

    @classmethod
    def items(cls) -> list[Status]:
        return list(cls)

    @classmethod
    def items_str(cls) -> str:
        return ", ".join([item.value for item in cls])


@dataclass
class Task:
    id: int
    description: str
    status: Status = field(default_factory=Status.default)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        if not isinstance(self.id, int):
            raise TypeError(
                f"Invalid type for id: expected int, got {type(self.id).__name__}."
            )

        if not isinstance(self.description, str):
            raise TypeError(
                f"Invalid type for description: expected str, got {type(self.description).__name__}."
            )

        if not self.description.strip():
            raise DescriptionEmptyOrWhitespaceError(
                "Invalid description: cannot be empty or just whitespace."
            )

        if len(self.description) > 50:
            raise DescriptionLenghtError(
                f"Invalid description: length cannot exceed 50 characters. [Got: {len(self.description)}]"
            )

        try:
            self.status = Status(self.status)
        except ValueError:
            raise ValueError(
                f"Invalid status: must be one of {Status.items_str()}. [Got: '{self.status}']"
            )

        if not isinstance(self.created_at, datetime):
            raise TypeError(
                f"Invalid type for created_at: expected datetime, got {type(self.created_at).__name__}."
            )

        if not isinstance(self.updated_at, datetime):
            raise TypeError(
                f"Invalid type for updated_at: expected datetime, got {type(self.updated_at).__name__}."
            )

    @classmethod
    def from_dict(cls, task: dict):
        return cls(
            id=task["id"],
            description=task["description"],
            status=task["status"],
            created_at=datetime.fromisoformat(task["created_at"]),
            updated_at=datetime.fromisoformat(task["updated_at"]),
        )

    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }
