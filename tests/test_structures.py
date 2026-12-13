import pytest
from algo_package.structures import Stack, EmptyStructureError


def test_empty():
    s = Stack()
    assert len(s) == 0
    assert not s


def test_push_pop():
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    assert len(s) == 3
    assert s.pop() == 3
    assert s.pop() == 2
    assert s.pop() == 1
    assert len(s) == 0
    assert not s


def test_peek():
    s = Stack()
    s.push(10)
    s.push(20)
    assert s.peek() == 20
    assert len(s) == 2


def test_lifo():
    s = Stack()
    for x in [1, 2, 3]:
        s.push(x)
    result = []
    while s:
        result.append(s.pop())
    assert result == [3, 2, 1]


def test_pop_empty():
    s = Stack()
    with pytest.raises(EmptyStructureError):
        s.pop()


def test_peek_empty():
    s = Stack()
    with pytest.raises(EmptyStructureError):
        s.peek()