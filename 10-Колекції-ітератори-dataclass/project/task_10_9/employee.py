from dataclasses import dataclass


@dataclass
class Employee:
    """Employee of a department."""

    name: str
    dept: str
    salary: float
