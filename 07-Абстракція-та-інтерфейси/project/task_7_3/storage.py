from abc import ABC, abstractmethod


class Storage(ABC):
    """Interface of a key-value storage."""

    @abstractmethod
    def save(self, key: str, value):
        pass

    @abstractmethod
    def load(self, key: str):
        """Return a value. Raise KeyError if there is no key."""

    @abstractmethod
    def delete(self, key: str):
        pass

    @abstractmethod
    def keys(self) -> list[str]:
        pass
