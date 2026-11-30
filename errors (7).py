class AppError(Exception):
    """Base error of the application."""


class ConfigError(AppError):
    """Configuration is incorrect."""

    def __init__(self, key: str, message: str):
        """Remember the key and the message."""
        super().__init__(f"{key}: {message}")
        self.key = key
        self.message = message
