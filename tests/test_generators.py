import pytest

from algorithms.errors import NegativeSizeError, SizeTypeError
from algorithms.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reversed,
    generate_sorted,
)

generators = [generate_random, generate_sorted, generate_reversed,
              generate_nearly_sorted, generate_duplicates]


def test_size():
    for generate in generators:
        assert generate(0, 5) == []
        assert len(generate(1, 5)) == 1
        assert len(generate(100, 5)) == 100


def test_seed():
    for generate in generators:
        assert generate(100, 5) == generate(100, 5)
        assert generate(100, 5) != generate(100, 6)


def test_order():
    arr = generate_random(100, 5)
    assert generate_sorted(100, 5) == sorted(arr)
    assert generate_reversed(100, 5) == sorted(arr, reverse=True)
    duplicates = generate_duplicates(100, 5)
    assert len(set(duplicates)) <= 5


def test_nearly_sorted():
    arr = generate_sorted(10000, 5)
    result = generate_nearly_sorted(10000, 5)
    assert arr != result
    assert sorted(result) == arr
    assert sum(a != b for a, b in zip(arr, result)) == 2


def test_wrong_size():
    for generate in generators:
        with pytest.raises(NegativeSizeError, match="Размер списка не может быть отрицательным"):
            generate(-1)
        with pytest.raises(SizeTypeError, match="Размер списка должен быть целым числом"):
            generate(1.5)
