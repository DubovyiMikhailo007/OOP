from abc import ABC, abstractmethod


class Plugin(ABC):
    """Abstract plugin that processes text."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Name of the plugin."""

    @abstractmethod
    def run(self, data: str) -> str:
        pass
