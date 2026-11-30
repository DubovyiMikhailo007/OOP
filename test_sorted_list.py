import pytest

from project.task_10_6.sorted_list import SortedList


def test_stays_sorted():
    numbers = SortedList([3, 1])

    numbers.add(2)

    assert list(numbers) == [1, 2, 3]
    assert numbers[0] == 1


def test_contains():
    numbers = SortedList([1, 3])

    assert 3 in numbers
    assert 2 not in numbers
    assert 5 not in numbers


def test_remove():
    numbers = SortedList([1, 2, 2])

    numbers.remove(2)

    assert len(numbers) == 2
    assert repr(numbers) == "SortedList([1, 2])"


def test_remove_missing_item_fails():
    with pytest.raises(ValueError):
        SortedList().remove(1)
