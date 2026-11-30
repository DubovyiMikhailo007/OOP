from project.task_9_10.errors import NotFoundError


class Repository:
    """Storage of items by id."""

    def __init__(self, items: dict[int, str]):
        """Create a repository."""
        self._items = dict(items)

    def get(self, item_id: int) -> str:
        """Return an item by id."""
        if item_id not in self._items:
            raise NotFoundError(item_id)

        return self._items[item_id]
