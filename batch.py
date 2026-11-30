from project.task_9_10.errors import BatchError


def process_all(items: list, fn) -> list:
    """Process every item and report all errors at the end."""
    results = []
    errors = []

    for item in items:
        try:
            results.append(fn(item))
        except Exception as error:
            errors.append(error)

    if errors:
        raise BatchError(errors)

    return results
