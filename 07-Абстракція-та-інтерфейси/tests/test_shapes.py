import pytest

from project.task_7_1.circle import Circle
from project.task_7_1.rect import Rect
from project.task_7_1.shape import Shape


def test_cannot_create_shape():
    with pytest.raises(TypeError):
        Shape()


def test_rect():
    assert Rect(2, 3).area() == 6
    assert Rect(2, 3).perimeter() == 10


def test_describe():
    assert Circle(1).describe() == "Circle: area 3.14, perimeter 6.28"
