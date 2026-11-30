class UserDataError(Exception):
    """Base error of user data."""


class ValidationError(UserDataError):
    """A field of the user is incorrect."""

    def __init__(self, field: str, message: str):
        """Remember the field and the message."""
        super().__init__(f"{field}: {message}")
        self.field = field
        self.message = message
