from contextlib import contextmanager


@contextmanager
def opened(name: str, log: list[str]):
    """Open a resource and always close it."""
    log.append(f"open {name}")

    try:
        yield name
    finally:
        log.append(f"close {name}")
