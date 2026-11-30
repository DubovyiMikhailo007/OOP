from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    """Immutable amount of money."""

    amount: float
    currency: str = "UAH"

    def __post_init__(self):
        """Check the amount and the currency."""
        if self.amount < 0:
            raise ValueError("Amount can't be negative.")

        if not self.currency:
            raise ValueError("Currency can't be empty.")

    def add(self, other: "Money") -> "Money":
        """Return a new sum of money."""
        if self.currency != other.currency:
            raise ValueError("Currencies are different.")

        return Money(self.amount + other.amount, self.currency)
