from abc import ABC, abstractmethod


class Shape(ABC):
    """Abstract shape."""

    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def perimeter(self) -> float:
        pass

    def describe(self) -> str:
        return (f"{type(self).__name__}: area {self.area():.2f}, "
                f"perimeter {self.perimeter():.2f}")
