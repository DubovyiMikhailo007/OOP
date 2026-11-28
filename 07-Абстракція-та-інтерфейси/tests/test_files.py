import pytest

from project.task_7_10.copy_file import copy
from project.task_7_10.memory_file import MemoryFile
from project.task_7_10.read_only_file import ReadOnlyFile
from project.task_7_10.readable import Readable


def test_cannot_create_readable():
    with pytest.raises(TypeError):
        Readable()


def test_copy():
    target = MemoryFile()

    copy(ReadOnlyFile("text"), target)

    assert target.read() == "text"


def test_copy_to_read_only_fails():
    with pytest.raises(TypeError):
        copy(MemoryFile("a"), ReadOnlyFile("b"))


def test_copy_from_not_readable_fails():
    with pytest.raises(TypeError):
        copy("text", MemoryFile())
