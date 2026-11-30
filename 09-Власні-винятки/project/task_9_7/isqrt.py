import math

from project.task_9_7.contracts import ensures, requires


@requires(lambda n: n >= 0, "n can't be negative")
@ensures(lambda r, n: r ** 2 <= n < (r + 1) ** 2, "incorrect square root")
def isqrt(n: int) -> int:
    """Return the integer square root."""
    return math.isqrt(n)
