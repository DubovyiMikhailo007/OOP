from collections import deque
from itertools import islice
from math import isqrt


def chunks(seq, n: int):
    """Split items into parts of size n."""
    if n <= 0:
        raise ValueError("Size must be positive.")

    iterator = iter(seq)

    while chunk := list(islice(iterator, n)):
        yield chunk


def windows(seq, k: int):
    """Yield sliding windows of size k."""
    if k <= 0:
        raise ValueError("Size must be positive.")

    window = deque(maxlen=k)

    for item in seq:
        window.append(item)

        if len(window) == k:
            yield tuple(window)


def take(iterable, n: int):
    """Yield the first n items."""
    yield from islice(iterable, n)


def primes():
    """Yield prime numbers forever."""
    number = 2

    while True:
        divisors = range(2, isqrt(number) + 1)

        if all(number % divisor for divisor in divisors):
            yield number

        number += 1
