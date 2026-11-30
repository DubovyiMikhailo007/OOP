class Countdown:
    """Numbers from n to zero that can be iterated many times."""

    def __init__(self, n: int):
        """Create a countdown."""
        if n < 0:
            raise ValueError("Number can't be negative.")

        self.n = n

    def __iter__(self):
        """Start a new iteration."""
        yield from range(self.n, -1, -1)
