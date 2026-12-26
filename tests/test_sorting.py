import pytest

from algorithms.bubble import bubble
from algorithms.errors import SortTypeError
from algorithms.generators import generate_random
from algorithms.merge import merge_result


def test_sorting():
    for arr in [[], [5], [1, 2, 3], [3, 2, 1], [4, 4, 1], [-3, 0, -5]]:
        assert bubble(arr.copy()) == sorted(arr)
        assert merge_result(arr.copy()) == sorted(arr)


def test_random_lists():
    for seed in range(10):
        arr = generate_random(100, seed)
        assert bubble(arr.copy()) == sorted(arr)
        assert merge_result(arr.copy()) == sorted(arr)


def test_original_list():
    arr = [3, 1, 2]
    assert merge_result(arr) == [1, 2, 3]
    assert arr == [3, 1, 2]
    bubble(arr)
    assert arr == [1, 2, 3]


def test_wrong_type():
    for sort in [bubble, merge_result]:
        for arr in [5, "abc", ["a"], [1, "b"]]:
            with pytest.raises(SortTypeError):
                sort(arr)
