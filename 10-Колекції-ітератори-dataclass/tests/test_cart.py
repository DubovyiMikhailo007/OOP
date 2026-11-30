from dataclasses import dataclass

import pytest

from project.task_10_3.cart import Cart


def test_total():
    cart = Cart()
    cart.add("pen", 20, 2)
    cart.add("bag", 500, 1)

    assert cart.total() == 540


def test_carts_do_not_share_items():
    first = Cart()
    first.add("pen", 20, 1)

    assert Cart().items == []


def test_list_default_is_forbidden():
    with pytest.raises(ValueError):
        @dataclass
        class WrongCart:
            items: list = []


def test_incorrect_quantity_fails():
    with pytest.raises(ValueError):
        Cart().add("pen", 20, 0)
