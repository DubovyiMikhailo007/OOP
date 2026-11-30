from enum import Enum, IntEnum


class Status(Enum):
    """State of a task."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Importance of a task."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3
