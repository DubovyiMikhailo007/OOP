from abc import ABC, abstractmethod

from project.task_7_7.log_level import LogLevel


class Logger(ABC):
    """Interface of a logger."""

    @abstractmethod
    def log(self, level: LogLevel, msg: str):
        pass
