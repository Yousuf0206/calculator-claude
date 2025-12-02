import re 
class CalculatorError(Exception):
    """Base exception for calculator errors."""
    pass

class InvalidExpressionError(CalculatorError):
    """Raised when the input expression is invalid."""
    pass

class DivisionByZeroError(CalculatorError):
    """Raised when a division by zero occurs."""
    pass

def _add(a: float, b: float) -> float:
    return a + b

def _subtract(a: float, b: float) -> float:
    return a - b

def _multiply(a: float, b: float) -> float:
    return a * b

def _divide(a: float, b: float) -> float:
    if b == 0:
        raise DivisionByZeroError("Division by zero")
    return a / b


class Calculator:
    def __init__(self):
        self._current_expression = ""

    def clear(self):
        self._current_expression = ""

    def evaluate(self, expression: str) -> float:
        """Evaluates a mathematical expression string."""
        self._current_expression = expression
        if not self._current_expression:
            raise InvalidExpressionError("Expression cannot be empty")

        tokens = self._tokenize(self._current_expression)
        rpn_tokens = self._shunting_yard(tokens)
        return self._evaluate_rpn(rpn_tokens)

    import re

    OPERATORS = {
        '+': {'precedence': 1, 'associativity': 'left', 'function': _add},
        '-': {'precedence': 1, 'associativity': 'left', 'function': _subtract},
        '*': {'precedence': 2, 'associativity': 'left', 'function': _multiply},
        '/': {'precedence': 2, 'associativity': 'left', 'function': _divide},
    }

    def _tokenize(self, expression: str) -> list[str]:
        tokens = re.findall(r'\d+\.?\d*|[-+*/()]', expression.replace(' ', ''))
        if not tokens:
            raise InvalidExpressionError("Empty or invalid expression after tokenization")
        return tokens

    def _shunting_yard(self, tokens: list[str]) -> list[str]:
        output_queue = []
        operator_stack = []

        for token in tokens:
            if re.match(r'\d+\.?\d*', token):
                output_queue.append(token)
            elif token in self.OPERATORS:
                while (operator_stack and operator_stack[-1] != '(' and
                       (self.OPERATORS[operator_stack[-1]]['precedence'] > self.OPERATORS[token]['precedence'] or
                        (self.OPERATORS[operator_stack[-1]]['precedence'] == self.OPERATORS[token]['precedence'] and
                         self.OPERATORS[token]['associativity'] == 'left'))):
                    output_queue.append(operator_stack.pop())
                operator_stack.append(token)
            elif token == '(':
                operator_stack.append(token)
            elif token == ')':
                while operator_stack and operator_stack[-1] != '(':
                    output_queue.append(operator_stack.pop())
                if not operator_stack:
                    raise InvalidExpressionError("Mismatched parentheses")
                operator_stack.pop() # Pop '('
            else:
                raise InvalidExpressionError(f"Unknown token: {token}")

        while operator_stack:
            if operator_stack[-1] == '(':
                raise InvalidExpressionError("Mismatched parentheses")
            output_queue.append(operator_stack.pop())

        return output_queue

    def _evaluate_rpn(self, rpn_tokens: list[str]) -> float:
        operand_stack = []

        for token in rpn_tokens:
            if re.match(r'\d+\.?\d*', token):
                operand_stack.append(float(token))
            elif token in self.OPERATORS:
                if len(operand_stack) < 2:
                    raise InvalidExpressionError("Invalid RPN expression: not enough operands")
                b = operand_stack.pop()
                a = operand_stack.pop()
                result = self.OPERATORS[token]['function'](a, b)
                operand_stack.append(result)
            else:
                raise InvalidExpressionError(f"Unknown token in RPN: {token}")

        if len(operand_stack) != 1:
            raise InvalidExpressionError("Invalid RPN expression: too many operands")

        # Truncate/round to 2 decimal places as per clarification
        return round(operand_stack[0], 2)

