from project.task_7_4.vehicle import Vehicle


class Car(Vehicle):
    """Car with a maximum speed of 180 km/h."""

    @property
    def max_speed(self) -> float:
        return 180
