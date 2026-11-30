from project.task_9_9.errors import UnwrapError


class Result:
    """Either a value or an error."""

    def __init__(self, value, error, is_success: bool):
        """Use ok() or err() instead of the constructor."""
        self._value = value
        self._error = error
        self._is_success = is_success

    @classmethod
    def ok(cls, value) -> "Result":
        """Create a successful result."""
        return cls(value, None, True)

    @classmethod
    def err(cls, error) -> "Result":
        """Create a failed result."""
        return cls(None, error, False)

    def is_ok(self) -> bool:
        """Check whether the result is successful."""
        return self._is_success

    def map(self, fn) -> "Result":
        """Apply fn to the value. Errors stay as they are."""
        if not self.is_ok():
            return self

        return Result.ok(fn(self._value))

    def unwrap(self):
        """Return the value or raise UnwrapError."""
        if not self.is_ok():
            raise UnwrapError(self._error)

        return self._value

    def unwrap_or(self, default):
        """Return the value or the default."""
        return self._value if self.is_ok() else default
