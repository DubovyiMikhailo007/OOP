from dataclasses import dataclass, field

from project.task_10_3.cart_item import CartItem


@dataclass
class Cart:
    """Cart with its own list of positions."""

    items: list[CartItem] = field(default_factory=list)

    def add(self, name: str, price: float, qty: int):
        """Add a position to the cart."""
        if price < 0 or qty <= 0:
            raise ValueError("Incorrect price or quantity.")

        self.items.append(CartItem(name, price, qty))

    def total(self) -> float:
        """Return price of all positions."""
        return sum(item.total() for item in self.items)
