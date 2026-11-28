from project.task_7_10.readable import Readable
from project.task_7_10.writable import Writable


class MemoryFile(Readable, Writable):
    """File in memory that can be read and written."""

    def __init__(self, text: str = ""):
        self._text = text

    def read(self) -> str:
        return self._text

    def write(self, text: str):
        self._text = text
