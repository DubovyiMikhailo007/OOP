from typing import Protocol, runtime_checkable


@runtime_checkable
class Drawable(Protocol):
    """Anything that has draw()."""

    def draw(self) -> str:
        ...
