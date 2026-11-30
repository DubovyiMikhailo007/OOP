from project.task_9_8.errors import InvariantError


class Interval:
    """Interval where lo <= hi is always true."""

    def __init__(self, lo: float, hi: float):
        """Create an interval."""
        self._set_bounds(lo, hi)

    @property
    def lo(self) -> float:
        """Lower bound."""
        return self._lo

    @property
    def hi(self) -> float:
        """Upper bound."""
        return self._hi

    def shift(self, d: float):
        """Move both bounds."""
        self._set_bounds(self.lo + d, self.hi + d)

    def widen(self, k: float):
        """Move bounds apart by k. Negative k narrows."""
        self._set_bounds(self.lo - k, self.hi + k)

    def set_lo(self, x: float):
        """Change the lower bound."""
        self._set_bounds(x, self.hi)

    def _set_bounds(self, lo: float, hi: float):
        """Change bounds only if the invariant holds."""
        if lo > hi:
            raise InvariantError(lo, hi)

        self._lo = lo
        self._hi = hi
