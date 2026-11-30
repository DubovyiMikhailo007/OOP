class ResultError(Exception):
    """Base error of results."""


class UnwrapError(ResultError):
    """unwrap() was called on an error result."""

    def __init__(self, error):
        """Remember the error of the result."""
        super().__init__(f"Result has an error: {error}")
        self.error = error
