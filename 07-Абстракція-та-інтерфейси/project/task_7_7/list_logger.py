from project.task_7_7.log_level import LogLevel
from project.task_7_7.logger import Logger


class ListLogger(Logger):
    """Logger that saves messages to a list."""

    def __init__(self):
        self.entries: list[tuple[LogLevel, str]] = []

    def log(self, level: LogLevel, msg: str):
        self.entries.append((level, msg))
