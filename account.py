from project.task_9_1.errors import (
    AccountClosedError,
    IncorrectAmountError,
    InsufficientFundsError,
)


class Account:
    """Bank account that can be closed."""

    def __init__(self):
        """Create an empty open account."""
        self.balance = 0.0
        self.is_closed = False

    def deposit(self, amount: float):
        """Put money to the account."""
        self._check_operation(amount)
        self.balance += amount

    def withdraw(self, amount: float):
        """Take money from the account."""
        self._check_operation(amount)

        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)

        self.balance -= amount

    def close(self):
        """Close the account."""
        self.is_closed = True

    def _check_operation(self, amount: float):
        """Check that the account is open and amount is positive."""
        if self.is_closed:
            raise AccountClosedError()

        if amount <= 0:
            raise IncorrectAmountError(amount)
