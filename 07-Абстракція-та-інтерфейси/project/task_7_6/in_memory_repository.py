from project.task_7_6.repository import Repository
from project.task_7_6.student import Student


class InMemoryRepository(Repository):
    """Repository of students stored in memory."""

    def __init__(self):
        self._students: dict[int, Student] = {}

    def add(self, entity: Student):
        if entity.id in self._students:
            raise ValueError("Student with this id already exists.")

        self._students[entity.id] = entity

    def get(self, entity_id: int) -> Student:
        return self._students[entity_id]

    def all(self) -> list[Student]:
        return list(self._students.values())

    def remove(self, entity_id: int):
        del self._students[entity_id]
