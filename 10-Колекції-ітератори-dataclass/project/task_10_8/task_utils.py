from project.task_10_8.enums import Status
from project.task_10_8.task import Task


def by_status(tasks: list[Task], status: Status) -> list[Task]:
    """Return tasks with the status."""
    return [task for task in tasks if task.status == status]


def next_task(tasks: list[Task]) -> Task | None:
    """Return the unfinished task with the highest priority."""
    unfinished = (task for task in tasks if task.status != Status.DONE)

    return max(unfinished, key=lambda task: task.priority, default=None)
