from abc import ABC, abstractmethod


class Readable(ABC):
    """Something that can be read."""

    @abstractmethod
    def read(self) -> str:
        pass
