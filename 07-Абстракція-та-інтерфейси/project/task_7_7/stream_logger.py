from typing import TextIO

from project.task_7_7.log_level import LogLevel
from project.task_7_7.logger import Logger


class StreamLogger(Logger):
    """Logger that writes messages to a stream."""

    def __init__(self, stream: TextIO):
        self.stream = stream

    def log(self, level: LogLevel, msg: str):
        self.stream.write(f"[{level.value}] {msg}\n")
