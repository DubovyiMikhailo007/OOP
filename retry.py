from project.task_9_4.errors import RetryError


def retry(fn, attempts: int, exceptions: tuple):
    """Call fn until it succeeds or attempts are over."""
    if attempts < 1:
        raise ValueError("Attempts must be positive.")

    errors = []

    for _ in range(attempts):
        try:
            return fn()
        except exceptions as error:
            errors.append(error)

    raise RetryError(errors) from errors[-1]
