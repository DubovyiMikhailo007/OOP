from project.task_7_7.log_level import LogLevel
from project.task_7_7.logger import Logger


class NullLogger(Logger):
    """Logger that does nothing."""

    def log(self, level: LogLevel, msg: str):
        pass
