from dataclasses import dataclass


@dataclass(order=True)
class Point:
    """Point that can be compared and sorted."""

    x: float
    y: float
