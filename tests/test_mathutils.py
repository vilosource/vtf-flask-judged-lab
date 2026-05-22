import pytest
import mathutils


def test_small_primes():
    assert mathutils.is_prime(2) is True
    assert mathutils.is_prime(3) is True
    assert mathutils.is_prime(5) is True


def test_composites():
    assert mathutils.is_prime(4) is False
    assert mathutils.is_prime(6) is False
    assert mathutils.is_prime(8) is False
    assert mathutils.is_prime(9) is False


def test_edge_cases():
    assert mathutils.is_prime(0) is False
    assert mathutils.is_prime(1) is False


def test_larger_primes():
    assert mathutils.is_prime(17) is True
    assert mathutils.is_prime(19) is True
    assert mathutils.is_prime(97) is True


def test_larger_composites():
    assert mathutils.is_prime(15) is False
    assert mathutils.is_prime(21) is False
    assert mathutils.is_prime(100) is False


def test_negative_raises():
    with pytest.raises(ValueError):
        mathutils.is_prime(-1)
    with pytest.raises(ValueError):
        mathutils.is_prime(-10)