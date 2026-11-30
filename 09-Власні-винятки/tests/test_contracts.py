import pytest

from project.task_9_7.contracts import ensures
from project.task_9_7.errors import ContractError
from project.task_9_7.isqrt import isqrt
from project.task_9_7.stack import Stack


@pytest.mark.parametrize("n, root", [(0, 0), (15, 3), (16, 4)])
def test_isqrt(n, root):
    assert isqrt(n) == root


def test_negative_number_breaks_contract():
    with pytest.raises(ContractError):
        isqrt(-1)


def test_pop_empty_stack_breaks_contract():
    with pytest.raises(ContractError):
        Stack().pop()


def test_ensures_checks_result():
    @ensures(lambda result: result > 0, "result must be positive")
    def zero():
        return 0

    with pytest.raises(ContractError):
        zero()
