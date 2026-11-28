from project.task_7_9.plugin import Plugin


class ExclaimPlugin(Plugin):
    """Adds an exclamation mark."""

    @property
    def name(self) -> str:
        return "exclaim"

    def run(self, data: str) -> str:
        return f"{data}!"
