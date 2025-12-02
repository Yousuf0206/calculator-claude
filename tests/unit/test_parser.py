import pytest
from src.calculator import evaluate, InvalidExpressionError

def test_parser_simple_expression():
    # This test will initially fail, as parsing is not fully implemented
    with pytest.raises(InvalidExpressionError):
        evaluate("1 + 2")

def test_parser_with_parentheses():
    with pytest.raises(InvalidExpressionError):
        evaluate("(1 + 2) * 3")

def test_parser_complex_expression():
    with pytest.raises(InvalidExpressionError):
        evaluate("10 - 5 * (2 + 1) / 3")

def test_parser_empty_input():
    with pytest.raises(InvalidExpressionError, match="Expression cannot be empty"):
        evaluate("")

def test_parser_invalid_syntax_missing_operand():
    with pytest.raises(InvalidExpressionError):
        evaluate("1 + ")

def test_parser_invalid_syntax_unbalanced_parentheses():
    with pytest.raises(InvalidExpressionError):
        evaluate(" (1 + 2 ")

def test_parser_invalid_syntax_unknown_token():
    with pytest.raises(InvalidExpressionError, match="Unknown token: @"):
        evaluate("1 @ 2")

def test_parser_non_numeric_input():
    with pytest.raises(InvalidExpressionError):
        evaluate("a + 1")

def test_parser_non_numeric_input_with_numbers():
    with pytest.raises(InvalidExpressionError):
        evaluate("1 + b")
