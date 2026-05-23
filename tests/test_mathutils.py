import pytest
import mathutils


def test_fib_at():
    assert mathutils.fib_at(0) == 0
    assert mathutils.fib_at(1) == 1
    assert mathutils.fib_at(2) == 1
    assert mathutils.fib_at(5) == 5
    assert mathutils.fib_at(10) == 55
    assert mathutils.fib_at(20) == 6765


def test_fib_at_negative():
    with pytest.raises(ValueError):
        mathutils.fib_at(-1)