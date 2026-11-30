class AppError(Exception):
    """Base error of the application."""


class NotFoundError(AppError):
    """Repository has no such key."""

    def __init__(self, key: int):
        """Remember the key."""
        super().__init__(f"Key {key} not found.")
        self.key = key


class UserNotFoundError(AppError):
    """There is no such user."""

    def __init__(self, user_id: int):
        """Remember the user id."""
        super().__init__(f"User {user_id} not found.")
        self.user_id = user_id


class BatchError(AppError):
    """Some items were not processed."""

    def __init__(self, errors: list[Exception]):
        """Remember all errors."""
        super().__init__(f"Errors: {len(errors)}.")
        self.errors = errors
