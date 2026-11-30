from bisect import bisect_left, insort


class SortedList:
    """List that is always sorted."""

    def __init__(self, items=()):
        """Create a list from any items."""
        self._items = sorted(items)

    def add(self, item):
        """Insert an item to its place."""
        insort(self._items, item)

    def remove(self, item):
        """Remove an item. Raise ValueError if there is none."""
        if item not in self:
            raise ValueError(f"{item} is not in the list.")

        del self._items[bisect_left(self._items, item)]

    def __contains__(self, item) -> bool:
        """Search the item with binary search."""
        index = bisect_left(self._items, item)

        return index < len(self._items) and self._items[index] == item

    def __len__(self) -> int:
        """Return number of items."""
        return len(self._items)

    def __getitem__(self, index):
        """Return an item or a slice."""
        return self._items[index]

    def __iter__(self):
        """Iterate in sorted order."""
        return iter(self._items)

    def __repr__(self) -> str:
        """Return representation of the list."""
        return f"SortedList({self._items})"
