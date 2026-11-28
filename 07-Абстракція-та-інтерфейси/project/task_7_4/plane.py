from project.task_7_4.vehicle import Vehicle


class Plane(Vehicle):
    """Plane with a maximum speed of 900 km/h."""

    @property
    def max_speed(self) -> float:
        return 900
