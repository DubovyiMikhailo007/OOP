from dataclasses import dataclass


@dataclass
class Node:
    """Node of a binary tree."""

    value: int
    left: "Node | None" = None
    right: "Node | None" = None

    def insert(self, value: int) -> bool:
        """Insert a value. Return False if it already exists."""
        if value == self.value:
            return False

        side = "left" if value < self.value else "right"
        child = getattr(self, side)

        if child is None:
            setattr(self, side, Node(value))
            return True

        return child.insert(value)

    def height(self) -> int:
        """Return number of levels starting from this node."""
        children = (self.left, self.right)

        return 1 + max(
            (child.height() for child in children if child), default=0)

    def __iter__(self):
        """Yield values from the smallest one."""
        if self.left:
            yield from self.left

        yield self.value

        if self.right:
            yield from self.right
