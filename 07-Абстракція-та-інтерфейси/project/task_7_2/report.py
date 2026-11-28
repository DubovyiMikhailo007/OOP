from abc import ABC, abstractmethod


class Report(ABC):
    """Report built from a header, rows and a footer."""

    def build(self) -> str:
        return "\n".join([self.header(), *self.rows(), self.footer()])

    @abstractmethod
    def header(self) -> str:
        pass

    @abstractmethod
    def rows(self) -> list[str]:
        pass

    def footer(self) -> str:
        return "End of report"
