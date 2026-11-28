from dataclasses import dataclass


@dataclass(frozen=True)
class Student:
    """Student entity."""

    id: int
    name: str
