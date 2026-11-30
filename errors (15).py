class IntervalError(Exception):
    """Base error of intervals."""


class InvariantError(IntervalError):
    """Lower bound became greater than upper bound."""

    def __init__(self, lo: float, hi: float):
        """Remember the incorrect bounds."""
        super().__init__(f"Incorrect interval: {lo} > {hi}.")
        self.lo = lo
        self.hi = hi
