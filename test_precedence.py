"""Regression cases for the calculator's order of operations."""
import unittest
from calculator.pkg.calculator import Calculator


class OrderOfOperations(unittest.TestCase):
    def test_priority_and_left_associativity(self):
        calc = Calculator()
        for expression, expected in [
            ("3 + 7 * 2", 17),
            ("12 - 8 / 2", 8),
            ("20 / 5 * 2", 8),
            ("12 - 3 - 2", 7),
        ]:
            with self.subTest(expression=expression):
                self.assertEqual(calc.evaluate(expression), expected)


if __name__ == "__main__":
    unittest.main()
