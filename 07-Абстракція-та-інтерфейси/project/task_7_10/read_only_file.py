from project.task_7_10.readable import Readable


class ReadOnlyFile(Readable):
    """File that can only be read."""

    def __init__(self, text: str):
        self._text = text

    def read(self) -> str:
        return self._text
