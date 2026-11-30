import copy

from project.task_9_5.database import Database


class Transaction:
    """Rolls back changes if an error happens inside 'with'."""

    def __init__(self, db: Database):
        """Create a transaction for the database."""
        self.db = db
        self._snapshot = {}

    def __enter__(self) -> Database:
        """Save the current data."""
        self._snapshot = copy.deepcopy(self.db.data)

        return self.db

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        """Restore data on error. The error is not suppressed."""
        if exc_type is not None:
            self.db.data.clear()
            self.db.data.update(self._snapshot)

        return False
