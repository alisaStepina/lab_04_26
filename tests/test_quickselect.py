import pytest
from algo_package.sorts import quickselect


def test_min():
    assert quickselect([5, 2, 8, 1], 0) == 1


def test_max():
    assert quickselect([5, 2, 8, 1], 3) == 8


def test_median():
    assert quickselect([5, 2, 8, 1, 9], 2) == 5


def test_matches_sorted():
    arr = [7, 1, 9, 3, 5, 2, 8]
    s = sorted(arr)
    for k in range(len(arr)):
        assert quickselect(arr, k) == s[k]


def test_duplicates():
    assert quickselect([3, 3, 1, 3], 2) == 3


def test_negative():
    assert quickselect([-3, 0, -1, 2], 0) == -3


def test_key():
    assert quickselect(["bb", "a", "ccc", "dd"], 0, key=len) == "a"


def test_not_mutated():
    original = [3, 1, 2]
    quickselect(original, 1)
    assert original == [3, 1, 2]


def test_type_error():
    with pytest.raises(TypeError):
        quickselect("not a list", 0)
    with pytest.raises(TypeError):
        quickselect([1, 2], "0")


def test_value_error():
    with pytest.raises(ValueError):
        quickselect([], 0)
    with pytest.raises(ValueError):
        quickselect([1, 2], 5)
    with pytest.raises(ValueError):
        quickselect([1, 2], -1)