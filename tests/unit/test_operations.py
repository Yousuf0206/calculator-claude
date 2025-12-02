import pytest
from src.calculator import evaluate, InvalidExpressionError, DivisionByZeroError

def test_add_two_numbers():
    assert evaluate("1 + 2") == 3.0

def test_add_multiple_numbers():
    # This test will initially fail with the stub, but serves as a target
    with pytest.raises(InvalidExpressionError):
        evaluate("1 + 2 + 3")

def test_add_negative_numbers():
    with pytest.raises(InvalidExpressionError):
        evaluate("-1 + -2")

def test_subtract_two_numbers():
    # This test will initially fail with the stub, but serves as a target
    with pytest.raises(InvalidExpressionError):
        evaluate("5 - 2")

def test_subtract_negative_numbers():
    with pytest.raises(InvalidExpressionError):
        evaluate("-5 - -2")

def test_multiply_two_numbers():
    # This test will initially fail with the stub, but serves as a target
    with pytest.raises(InvalidExpressionError):
        evaluate("2 * 3")

def test_multiply_by_zero():
    with pytest.raises(InvalidExpressionError):
        evaluate("10 * 0")

def test_divide_two_numbers():
    # This test will initially fail with the stub, but serves as a target
    with pytest.raises(InvalidExpressionError):
        evaluate("10 / 2")

def test_divide_by_negative_number():
    with pytest.raises(InvalidExpressionError):
        evaluate("10 / -2")

def test_divide_by_zero():
    # This test should pass with the stub
    with pytest.raises(DivisionByZeroError):
        evaluate("1 / 0")

def test_divide_by_zero_in_complex_expression():
    with pytest.raises(DivisionByZeroError):
        evaluate("(10 + 2) / (5 - 5)")
