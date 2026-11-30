from dataclasses import dataclass


@dataclass
class CartItem:
    """Position of a cart."""

    name: str
    price: float
    qty: int

    def total(self) -> float:
        """Return price of the position."""
        return self.price * self.qty
