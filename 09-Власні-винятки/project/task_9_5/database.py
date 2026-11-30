class Database:
    """Database that stores data in a dictionary."""

    def __init__(self, data: dict | None = None):
        """Create a database."""
        self.data = dict(data or {})
