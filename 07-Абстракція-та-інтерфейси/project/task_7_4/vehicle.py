from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract vehicle."""

    @property
    @abstractmethod
    def max_speed(self) -> float:
        """Maximum speed in km/h."""

    def travel_time(self, km: float) -> float:
        if km < 0:
            raise ValueError("Distance can't be negative.")

        return km / self.max_speed
