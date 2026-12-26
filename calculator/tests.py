import unittest
from pkg.calculator import Calculator


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.evaluate = Calculator().evaluate

    def test_addition(self):
        self.assertEqual(self.evaluate("3 + 5"), 8)

    def test_subtraction(self):
        self.assertEqual(self.evaluate("10 - 4"), 6)

    def test_multiplication(self):
        self.assertEqual(self.evaluate("3 * 4"), 12)

    def test_division(self):
        self.assertEqual(self.evaluate("10 / 2"), 5)

    def test_nested_expression(self):
        self.assertEqual(self.evaluate("3 * 4 + 5"), 17)

    def test_complex_expression(self):
        self.assertEqual(self.evaluate("2 * 3 - 8 / 2 + 5"), 7)

    def test_empty_expression(self):
        self.assertIsNone(self.evaluate(""))

    def test_invalid_operator(self):
        self.assertRaises(ValueError, self.evaluate, "$ 3 5")

    def test_not_enough_operands(self):
        self.assertRaises(ValueError, self.evaluate, "+ 3")


if __name__ == "__main__":
    unittest.main()
