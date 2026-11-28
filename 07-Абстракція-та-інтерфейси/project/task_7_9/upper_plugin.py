from project.task_7_9.plugin import Plugin


class UpperPlugin(Plugin):
    """Makes all letters big."""

    @property
    def name(self) -> str:
        return "upper"

    def run(self, data: str) -> str:
        return data.upper()
