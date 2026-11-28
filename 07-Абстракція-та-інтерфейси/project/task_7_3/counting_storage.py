from project.task_7_3.storage import Storage


class CountingStorage(Storage):
    """Wrapper that counts operations of another storage."""

    def __init__(self, storage: Storage):
        self._storage = storage
        self.operations = 0

    def save(self, key: str, value):
        self.operations += 1
        self._storage.save(key, value)

    def load(self, key: str):
        self.operations += 1
        return self._storage.load(key)

    def delete(self, key: str):
        self.operations += 1
        self._storage.delete(key)

    def keys(self) -> list[str]:
        self.operations += 1
        return self._storage.keys()
