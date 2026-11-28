from project.task_7_3.storage import Storage


class MemoryStorage(Storage):
    """Storage that keeps data in a dictionary."""

    def __init__(self):
        self._data = {}

    def save(self, key: str, value):
        self._data[key] = value

    def load(self, key: str):
        return self._data[key]

    def delete(self, key: str):
        del self._data[key]

    def keys(self) -> list[str]:
        return list(self._data)
