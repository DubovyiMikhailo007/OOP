class AppError(Exception):
    """Base error of the application."""


class ContractError(AppError):
    """A condition of a function is broken."""

    def __init__(self, message: str):
        """Remember the message."""
        super().__init__(message)
        self.message = message
