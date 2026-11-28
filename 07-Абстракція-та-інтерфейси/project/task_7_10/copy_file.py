from project.task_7_10.readable import Readable
from project.task_7_10.writable import Writable


def copy(src: Readable, dst: Writable):
    if not isinstance(src, Readable):
        raise TypeError("Source must be Readable.")

    if not isinstance(dst, Writable):
        raise TypeError("Destination must be Writable.")

    dst.write(src.read())
