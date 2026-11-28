from project.task_7_2.report import Report


class SalesReport(Report):
    """Report of sales with the total sum."""

    def __init__(self, sales: dict[str, float]):
        self.sales = dict(sales)

    def header(self) -> str:
        return "Sales report"

    def rows(self) -> list[str]:
        return [f"{name}: {amount}" for name, amount in self.sales.items()]

    def footer(self) -> str:
        return f"Total: {sum(self.sales.values())}"
