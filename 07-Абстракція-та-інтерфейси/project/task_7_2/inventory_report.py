from project.task_7_2.report import Report


class InventoryReport(Report):
    """Report of products in a warehouse."""

    def __init__(self, items: dict[str, int]):
        self.items = dict(items)

    def header(self) -> str:
        return "Inventory report"

    def rows(self) -> list[str]:
        return [f"{name}: {count} pcs" for name, count in self.items.items()]
