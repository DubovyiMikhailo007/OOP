from project.task_9_7.contracts import requires


class Stack:
    """Stack with a contract on pop()."""

    def __init__(self):
        """Create an empty stack."""
        self._items = []

    def push(self, item):
        """Add an item."""
        self._items.append(item)

    def size(self) -> int:
        """Return number of items."""
        return len(self._items)

    @requires(lambda stack: stack.size() > 0, "stack is empty")
    def pop(self):
        """Remove and return the last item."""
        return self._items.pop()
