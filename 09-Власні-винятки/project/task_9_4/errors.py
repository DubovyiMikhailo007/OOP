class AppError(Exception):
    """Base error of the application."""


class RetryError(AppError):
    """All attempts failed."""

    def __init__(self, errors: list[Exception]):
        """Remember errors of all attempts."""
        super().__init__(f"Failed after {len(errors)} attempts.")
        self.errors = errors
