import pytest
from calculator import calculate

def test_addition():
    assert calculate(8, "+", 2) == 10

def test_subtraction():
    assert calculate(8, "-", 2) == 6

def test_multiplication():
    assert calculate(8, "*", 2) == 16

def test_division():
    assert calculate(8, "/", 2) == 4

def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate(8, "/", 0)

def test_unknown_operator():
    with pytest.raises(ValueError):
        calculate(8, "%", 2)
