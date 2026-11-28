import pytest

from project.task_7_3.backup import backup
from project.task_7_3.counting_storage import CountingStorage
from project.task_7_3.memory_storage import MemoryStorage
from project.task_7_3.storage import Storage


def test_cannot_create_storage():
    with pytest.raises(TypeError):
        Storage()


def test_load_missing_key_fails():
    with pytest.raises(KeyError):
        MemoryStorage().load("key")


def test_counting_storage():
    storage = CountingStorage(MemoryStorage())

    storage.save("a", 1)
    storage.load("a")
    storage.delete("a")

    assert storage.operations == 3


def test_backup():
    source = MemoryStorage()
    source.save("a", 1)
    target = MemoryStorage()

    backup(source, target)

    assert target.load("a") == 1
