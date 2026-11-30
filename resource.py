class Resource:
    """Resource that writes its actions to a log."""

    def __init__(self, name: str, log: list[str]):
        """Create a resource."""
        self.name = name
        self.log = log

    def __enter__(self) -> "Resource":
        """Open the resource."""
        self.log.append(f"open {self.name}")

        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        """Close the resource."""
        self.log.append(f"close {self.name}")

        return False
