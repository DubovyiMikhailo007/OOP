from dataclasses import dataclass

from project.task_10_8.enums import Priority, Status


@dataclass
class Task:
    """Task with a priority and a status."""

    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO

    def advance(self):
        """Move the task to the next status."""
        if self.status == Status.TODO:
            self.status = Status.DOING
        elif self.status == Status.DOING:
            self.status = Status.DONE
