import sys

from project.task_7_1.circle import Circle
from project.task_7_1.rect import Rect
from project.task_7_2.inventory_report import InventoryReport
from project.task_7_2.sales_report import SalesReport
from project.task_7_3.backup import backup
from project.task_7_3.counting_storage import CountingStorage
from project.task_7_3.memory_storage import MemoryStorage
from project.task_7_4.bicycle import Bicycle
from project.task_7_4.car import Car
from project.task_7_4.plane import Plane
from project.task_7_5.circle import Circle as DrawableCircle
from project.task_7_5.label import Label
from project.task_7_5.render import render_all
from project.task_7_6.in_memory_repository import InMemoryRepository
from project.task_7_6.student import Student
from project.task_7_7.list_logger import ListLogger
from project.task_7_7.null_logger import NullLogger
from project.task_7_7.order_service import OrderService
from project.task_7_7.stream_logger import StreamLogger
from project.task_7_8.countdown import Countdown
from project.task_7_9.exclaim_plugin import ExclaimPlugin
from project.task_7_9.plugin_manager import PluginManager
from project.task_7_9.upper_plugin import UpperPlugin
from project.task_7_10.copy_file import copy
from project.task_7_10.memory_file import MemoryFile
from project.task_7_10.read_only_file import ReadOnlyFile


def show_first_half():
    for shape in [Rect(2, 3), Circle(1)]:
        print(shape.describe())

    print(SalesReport({"pen": 20, "bag": 500}).build())
    print(InventoryReport({"pen": 5}).build())

    source = MemoryStorage()
    source.save("name", "Ivan")
    target = CountingStorage(MemoryStorage())
    backup(source, target)
    print(target.load("name"), target.operations)

    for vehicle in [Car(), Bicycle(), Plane()]:
        print(vehicle.travel_time(900))

    print(render_all([DrawableCircle(2), Label("Hello"), 42]))


def show_second_half():
    repository = InMemoryRepository()
    repository.add(Student(1, "Ivan"))
    print(repository.all())

    service = OrderService(StreamLogger(sys.stdout))
    service.place_order("pen", 2)
    service.place_order("pen", 0)

    logger = ListLogger()
    OrderService(logger).place_order("bag", 1)
    OrderService(NullLogger()).place_order("bag", 1)
    print(logger.entries)


def show_last_tasks():
    print(list(Countdown(3)), 2 in Countdown(3))

    manager = PluginManager()
    manager.register(UpperPlugin)
    manager.register(ExclaimPlugin)
    print(manager.run_all("hello"))

    target = MemoryFile()
    copy(ReadOnlyFile("text"), target)
    print(target.read())


if __name__ == "__main__":
    show_first_half()
    show_second_half()
    show_last_tasks()
