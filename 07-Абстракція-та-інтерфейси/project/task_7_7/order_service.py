from project.task_7_7.log_level import LogLevel
from project.task_7_7.logger import Logger


class OrderService:
    """Places orders and logs the results."""

    def __init__(self, logger: Logger):
        self.logger = logger

    def place_order(self, item: str, quantity: int) -> bool:
        if not item or quantity <= 0:
            self.logger.log(LogLevel.ERROR, "Incorrect order.")
            return False

        self.logger.log(LogLevel.INFO, f"Order: {quantity} x {item}")

        return True
