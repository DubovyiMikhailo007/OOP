class Label:
    """Text label that can be drawn."""

    def __init__(self, text: str):
        self.text = text

    def draw(self) -> str:
        return f"Label: {self.text}"
