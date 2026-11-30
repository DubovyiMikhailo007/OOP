import pytest

from project.task_9_6.opened import opened
from project.task_9_6.resource import Resource


def test_nested_resources_close_in_reverse_order():
    log = []

    with Resource("a", log):
        with opened("b", log):
            pass

    assert log == ["open a", "open b", "close b", "close a"]


def test_resource_is_closed_on_error():
    log = []

    with pytest.raises(RuntimeError):
        with Resource("a", log):
            raise RuntimeError

    assert log == ["open a", "close a"]


def test_opened_is_closed_on_error():
    log = []

    with pytest.raises(RuntimeError):
        with opened("b", log):
            raise RuntimeError

    assert log == ["open b", "close b"]
