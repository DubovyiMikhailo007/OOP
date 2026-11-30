from collections.abc import MutableMapping


class Inventory(MutableMapping):
    """Mapping of a product code (sku) to its quantity."""

    def __init__(self, items: dict[str, int] | None = None):
        """Create an inventory."""
        self._items: dict[str, int] = {}
        self.update(items or {})

    def __getitem__(self, sku: str) -> int:
        """Return quantity of the product."""
        return self._items[sku]

    def __setitem__(self, sku: str, quantity: int):
        """Set a non-negative integer quantity."""
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a non-negative integer.")

        self._items[sku] = quantity

    def __delitem__(self, sku: str):
        """Remove the product."""
        del self._items[sku]

    def __iter__(self):
        """Iterate over product codes."""
        return iter(self._items)

    def __len__(self) -> int:
        """Return number of different products."""
        return len(self._items)

    def total(self) -> int:
        """Return quantity of all products."""
        return sum(self._items.values())
