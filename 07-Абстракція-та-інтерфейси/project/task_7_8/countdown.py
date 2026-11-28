from collections.abc import Sequence


class Countdown(Sequence):
    """Numbers from n down to zero."""

    def __init__(self, n: int):
        if n < 0:
            raise ValueError("Number can't be negative.")

        self._numbers = range(n, -1, -1)

    def __len__(self) -> int:
        return len(self._numbers)

    def __getitem__(self, index):
        return self._numbers[index]
