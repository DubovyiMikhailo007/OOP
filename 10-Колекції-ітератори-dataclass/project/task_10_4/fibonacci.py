class Fibonacci:
    """Iterator over the first n Fibonacci numbers."""

    def __init__(self, n: int):
        """Create an iterator."""
        if n < 0:
            raise ValueError("Number can't be negative.")

        self._left = n
        self._current = 0
        self._following = 1

    def __iter__(self) -> "Fibonacci":
        """Return itself, so it can be used only once."""
        return self

    def __next__(self) -> int:
        """Return the next number."""
        if self._left == 0:
            raise StopIteration

        self._left -= 1
        result = self._current
        self._current, self._following = (
            self._following, self._current + self._following)

        return result
