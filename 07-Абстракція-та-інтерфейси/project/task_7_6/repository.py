from abc import ABC, abstractmethod


class Repository(ABC):
    """Interface of an entity storage."""

    @abstractmethod
    def add(self, entity):
        pass

    @abstractmethod
    def get(self, entity_id: int):
        pass

    @abstractmethod
    def all(self) -> list:
        pass

    @abstractmethod
    def remove(self, entity_id: int):
        pass
