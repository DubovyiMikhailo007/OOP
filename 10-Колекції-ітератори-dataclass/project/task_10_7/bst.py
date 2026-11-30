from project.task_10_7.node import Node


class BST:
    """Binary search tree without duplicates."""

    def __init__(self):
        """Create an empty tree."""
        self._root: Node | None = None
        self._size = 0

    def insert(self, value: int):
        """Insert a value to the tree."""
        if self._root is None:
            self._root = Node(value)
            self._size = 1
        elif self._root.insert(value):
            self._size += 1

    def __contains__(self, value: int) -> bool:
        """Search the value in the tree."""
        node = self._root

        while node and node.value != value:
            node = node.left if value < node.value else node.right

        return node is not None

    def __len__(self) -> int:
        """Return number of values."""
        return self._size

    def __iter__(self):
        """Yield values in sorted order."""
        if self._root:
            yield from self._root

    def height(self) -> int:
        """Return number of levels."""
        return self._root.height() if self._root else 0

    def min(self) -> int:
        """Return the smallest value."""
        return self._find_edge("left")

    def max(self) -> int:
        """Return the biggest value."""
        return self._find_edge("right")

    def _find_edge(self, side: str) -> int:
        """Go to one side as far as possible."""
        if self._root is None:
            raise ValueError("Tree is empty.")

        node = self._root

        while getattr(node, side):
            node = getattr(node, side)

        return node.value
