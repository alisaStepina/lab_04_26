import pytest
from algo_package.recurrences import gcd_iterative, gcd_recursive, LIMIT


def test_basic_iter():
    assert gcd_iterative(0, 0) == 0
    assert gcd_iterative(0, 5) == 5
    assert gcd_iterative(5, 0) == 5
    assert gcd_iterative(48, 18) == 6
    assert gcd_iterative(17, 13) == 1


def test_basic_rec():
    assert gcd_recursive(0, 0) == 0
    assert gcd_recursive(0, 5) == 5
    assert gcd_recursive(5, 0) == 5
    assert gcd_recursive(48, 18) == 6
    assert gcd_recursive(17, 13) == 1


def test_match():
    for a in range(20):
        for b in range(20):
            assert gcd_iterative(a, b) == gcd_recursive(a, b)


def test_type_error_iter():
    with pytest.raises(TypeError):
        gcd_iterative("5", 5)
    with pytest.raises(TypeError):
        gcd_iterative(3.14, 5)
    with pytest.raises(TypeError):
        gcd_iterative(None, 5)


def test_type_error_rec():
    with pytest.raises(TypeError):
        gcd_recursive("5", 5)
    with pytest.raises(TypeError):
        gcd_recursive(3.14, 5)
    with pytest.raises(TypeError):
        gcd_recursive(None, 5)


def test_value_error_iter():
    with pytest.raises(ValueError):
        gcd_iterative(-1, 5)
    with pytest.raises(ValueError):
        gcd_iterative(5, -1)


def test_value_error_rec():
    with pytest.raises(ValueError):
        gcd_recursive(-1, 5)
    with pytest.raises(ValueError):
        gcd_recursive(5, -1)


def test_recursion_error():
    with pytest.raises(RecursionError):
        gcd_recursive(LIMIT + 1, 1)