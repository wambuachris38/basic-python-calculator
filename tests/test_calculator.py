import unittest
from calculator import add, subtract, multiply, divide, modulus, power, calculate


class TestCalculator(unittest.TestCase):
    def test_add(self): self.assertEqual(add(4, 3), 7)
    def test_subtract(self): self.assertEqual(subtract(4, 3), 1)
    def test_multiply(self): self.assertEqual(multiply(4, 3), 12)
    def test_divide(self): self.assertEqual(divide(12, 3), 4)
    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError): divide(5, 0)
    def test_modulus(self): self.assertEqual(modulus(10, 3), 1)
    def test_modulus_by_zero(self):
        with self.assertRaises(ZeroDivisionError): modulus(5, 0)
    def test_power(self): self.assertEqual(power(2, 3), 8)
    def test_calculate(self): self.assertEqual(calculate(8, "+", 2), 10)
    def test_invalid_operator(self):
        with self.assertRaises(ValueError): calculate(8, "?", 2)


if __name__ == "__main__":
    unittest.main()
