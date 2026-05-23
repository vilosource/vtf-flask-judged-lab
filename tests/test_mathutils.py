import pytest
import sys
sys.path.insert(0, '..')
import mathutils


def test_perfect_numbers():
    assert mathutils.is_perfect_number(6) is True
    assert mathutils.is_perfect_number(28) is True
    assert mathutils.is_perfect_number(496) is True
    assert mathutils.is_perfect_number(8128) is True


def test_non_perfect_numbers():
    assert mathutils.is_perfect_number(1) is False
    assert mathutils.is_perfect_number(4) is False
    assert mathutils.is_perfect_number(5) is False
    assert mathutils.is_perfect_number(7) is False
    assert mathutils.is_perfect_number(100) is False


def test_negative_input():
    with pytest.raises(ValueError):
        mathutils.is_perfect_number(-1)


def test_zero_input():
    with pytest.raises(ValueError):
        mathutils.is_perfect_number(0)