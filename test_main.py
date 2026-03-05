"""Tests for calculator."""
from main import add, subtract, multiply, divide

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 3) == 2

def test_multiply():
    assert multiply(4, 5) == 20
    assert multiply(-3, 3) == -9

def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5

def test_divide_by_zero():
    try:
        divide(1, 0)
        assert False, "Should have raised ZeroDivisionError"
    except ZeroDivisionError:
        pass
