import operator


class Calculator:
    def __init__(self):
        self.operators = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}
        self.precedence = {"+": 1, "-": 1, "*": 2, "/": 2}

    def evaluate(self, expression: str) -> float | None:
        if not expression or not expression.strip():
            return None
        return self._evaluate_infix(expression.split())

    def _evaluate_infix(self, tokens: list[str]) -> float:
        values, operators = [], []
        for i, token in enumerate(tokens):
            if i % 2 == 0:
                values.append(float(token))
            elif token in self.operators:
                while operators and self.precedence[operators[-1]] >= self.precedence[token]:
                    self._apply_operator(operators, values)
                operators.append(token)
            else:
                raise ValueError(f"invalid operator: {token}")
        while operators:
            self._apply_operator(operators, values)
        return values[0]

    def _apply_operator(self, operators: list[str], values: list[float]) -> None:
        if len(values) < 2:
            raise ValueError("not enough operands")
        right, left = values.pop(), values.pop()
        values.append(self.operators[operators.pop()](left, right))
