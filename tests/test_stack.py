import pytest

from algorithms.errors import EmptyStackError
from algorithms.stack import Stack


def test_stack():
    s = Stack()
    assert len(s) == 0
    assert not s
    s.push(5)
    s.push(0)
    assert s
    assert len(s) == 2
    assert s.pop() == 0
    assert s.pop() == 5
    assert not s


def test_peek_does_not_remove():
    s = Stack()
    s.push(10)
    s.push(20)
    assert s.peek() == 20
    assert len(s) == 2
    assert s.pop() == 20
    assert s.peek() == 10


def test_empty_stack():
    s = Stack()
    with pytest.raises(EmptyStackError, match="Невозможно удалить элемент из пустого стека"):
        s.pop()
    with pytest.raises(EmptyStackError, match="Невозможно посмотреть последний элемент из пустого стека"):
        s.peek()
