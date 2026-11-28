import pytest

from project.task_7_4.bicycle import Bicycle
from project.task_7_4.car import Car
from project.task_7_4.plane import Plane
from project.task_7_4.vehicle import Vehicle


def test_cannot_create_vehicle():
    with pytest.raises(TypeError):
        Vehicle()


@pytest.mark.parametrize("vehicle, hours", [
    (Car(), 5), (Bicycle(), 45), (Plane(), 1),
])
def test_travel_time(vehicle, hours):
    assert vehicle.travel_time(900) == hours


def test_negative_distance_fails():
    with pytest.raises(ValueError):
        Car().travel_time(-1)
