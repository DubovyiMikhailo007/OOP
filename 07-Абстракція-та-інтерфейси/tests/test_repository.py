import pytest

from project.task_7_6.in_memory_repository import InMemoryRepository
from project.task_7_6.repository import Repository
from project.task_7_6.student import Student


def test_cannot_create_repository():
    with pytest.raises(TypeError):
        Repository()


def test_add_and_get():
    repository = InMemoryRepository()
    student = Student(1, "Ivan")

    repository.add(student)

    assert repository.get(1) == student
    assert repository.all() == [student]


def test_duplicate_id_fails():
    repository = InMemoryRepository()
    repository.add(Student(1, "Ivan"))

    with pytest.raises(ValueError):
        repository.add(Student(1, "Olena"))


def test_remove():
    repository = InMemoryRepository()
    repository.add(Student(1, "Ivan"))

    repository.remove(1)

    assert repository.all() == []
