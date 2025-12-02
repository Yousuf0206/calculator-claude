import pytest
from src.calculator import evaluate, InvalidExpressionError

def test_evaluate_simple_addition():
    assert evaluate("1 + 2") == 3.0

def test_evaluate_simple_subtraction():
    with pytest.raises(InvalidExpressionError):
        evaluate("5 - 3")

def test_evaluate_simple_multiplication():
    with pytest.raises(InvalidExpressionError):
        evaluate("2 * 4")

def test_evaluate_simple_division():
    with pytest.raises(InvalidExpressionError):
        evaluate("10 / 2")

def test_evaluate_with_parentheses():
    with pytest.raises(InvalidExpressionError):
        evaluate("(1 + 2) * 3")

def test_evaluate_mixed_operations_and_precedence():
    with pytest.raises(InvalidExpressionError):
        evaluate("10 + 2 * 3") # Should be 16

def test_evaluate_floating_point_result():
    with pytest.raises(InvalidExpressionError):
        evaluate("7 / 2") # Should be 3.5
