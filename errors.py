class BankError(Exception):
    """Base error of the bank."""


class InsufficientFundsError(BankError):
    """There is not enough money on the account."""

    def __init__(self, balance: float, needed: float):
        """Remember the balance and the needed amount."""
        super().__init__(f"Not enough money: {balance} < {needed}.")
        self.balance = balance
        self.needed = needed


class AccountClosedError(BankError):
    """Operation on a closed account."""

    def __init__(self):
        """Create the error."""
        super().__init__("Account is closed.")


class IncorrectAmountError(BankError):
    """Amount is not positive."""

    def __init__(self, amount: float):
        """Remember the incorrect amount."""
        super().__init__(f"Amount must be positive, got {amount}.")
        self.amount = amount
