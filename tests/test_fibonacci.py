import pytest

from algorithms.errors import FibonacciError
from algorithms.fibonacci import iterative_fibonacci, recursive_fibonacci


def test_fibonacci():
    for fib in [iterative_fibonacci, recursive_fibonacci]:
        assert fib(0) == 0
        assert fib(1) == 1
        assert fib(10) == 55


def test_wrong_index():
    for fib in [iterative_fibonacci, recursive_fibonacci]:
        for n in [-1, 1.5, "abc"]:
            with pytest.raises(FibonacciError, match="Невозможно вывести число с отрицательным индексом"):
                fib(n)
