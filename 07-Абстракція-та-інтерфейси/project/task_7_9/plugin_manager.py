from project.task_7_9.plugin import Plugin


class PluginManager:
    """Registers plugins and runs them."""

    def __init__(self):
        self._plugins: list[Plugin] = []

    def register(self, cls: type):
        if not (isinstance(cls, type) and issubclass(cls, Plugin)):
            raise TypeError("Expected a subclass of Plugin.")

        self._plugins.append(cls())

    def run_all(self, data: str) -> str:
        for plugin in self._plugins:
            data = plugin.run(data)

        return data
