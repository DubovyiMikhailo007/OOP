from project.task_7_4.vehicle import Vehicle


class Bicycle(Vehicle):
    """Bicycle with a maximum speed of 20 km/h."""

    @property
    def max_speed(self) -> float:
        return 20
