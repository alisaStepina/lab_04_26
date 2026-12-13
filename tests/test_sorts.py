import pytest
from algo_package.sorts import insertion_sort, merge_sort


def test_empty():
    assert insertion_sort([]) == []


def test_one():
    assert insertion_sort([5]) == [5]


def test_basic():
    assert insertion_sort([4, 3, 1, 3, 6]) == [1, 3, 3, 4, 6]


def test_sorted():
    assert insertion_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_reversed():
    assert insertion_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_duplicates():
    assert insertion_sort([3, 3, 3, 1, 1]) == [1, 1, 3, 3, 3]


def test_negative():
    assert insertion_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]


def test_not_mutated():
    original = [3, 1, 2]
    insertion_sort(original)
    assert original == [3, 1, 2]


def test_type_error():
    with pytest.raises(TypeError):
        insertion_sort("not a list")
    with pytest.raises(TypeError):
        insertion_sort(42)
    with pytest.raises(TypeError):
        insertion_sort(None)

def test_key():
    assert insertion_sort(["bb", "a", "ccc", "dd"], key=len) == ["a", "bb", "dd", "ccc"]


def test_stability():
    data = [(1, "a"), (0, "b"), (1, "c"), (0, "d")]
    result = insertion_sort(data, key=lambda x: x[0])
    assert result == [(0, "b"), (0, "d"), (1, "a"), (1, "c")]


def test_key_not_mutated():
    original = ["bb", "a", "ccc"]
    insertion_sort(original, key=len)
    assert original == ["bb", "a", "ccc"]


def test_merge_empty():
    assert merge_sort([]) == []


def test_merge_one():
    assert merge_sort([5]) == [5]


def test_merge_basic():
    assert merge_sort([4, 3, 1, 3, 6]) == [1, 3, 3, 4, 6]


def test_merge_sorted():
    assert merge_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_merge_reversed():
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_merge_duplicates():
    assert merge_sort([3, 3, 3, 1, 1]) == [1, 1, 3, 3, 3]


def test_merge_negative():
    assert merge_sort([-3, 0, -1, 2]) == [-3, -1, 0, 2]


def test_merge_not_mutated():
    original = [3, 1, 2]
    merge_sort(original)
    assert original == [3, 1, 2]


def test_merge_type_error():
    with pytest.raises(TypeError):
        merge_sort("not a list")
    with pytest.raises(TypeError):
        merge_sort(42)


def test_merge_key():
    assert merge_sort(["bb", "a", "ccc", "dd"], key=len) == ["a", "bb", "dd", "ccc"]


def test_merge_stability():
    data = [(1, "a"), (0, "b"), (1, "c"), (0, "d")]
    result = merge_sort(data, key=lambda x: x[0])
    assert result == [(0, "b"), (0, "d"), (1, "a"), (1, "c")]