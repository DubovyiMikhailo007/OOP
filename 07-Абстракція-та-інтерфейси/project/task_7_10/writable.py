from abc import ABC, abstractmethod


class Writable(ABC):
    """Something that can be written to."""

    @abstractmethod
    def write(self, text: str):
        pass
