from dataclasses import dataclass, field


@dataclass
class Student:
    """Student with a group and grades."""

    name: str
    group: str = "КН-21"
    grades: list[int] = field(default_factory=list)
