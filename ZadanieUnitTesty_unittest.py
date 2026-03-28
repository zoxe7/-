import unittest
from calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):

    # add
    def test_add_positive_integers(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(10, 5), 15)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)
        self.assertEqual(add(-5, 7), 2)
        self.assertEqual(add(0, -5), -5)

    def test_add_floats(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)
        self.assertEqual(add(1.5, 2.5), 4.0)

    # subtract
    def test_subtract_positive_numbers(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(10, 4), 6)

    def test_subtract_result_negative(self):
        self.assertEqual(subtract(0, 5), -5)
        self.assertEqual(subtract(-3, 2), -5)

    # multiply
    def test_multiply_positive_numbers(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(2.5, 2), 5.0)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 0), 0)
        self.assertEqual(multiply(-3, 0), 0)

    # divide
    def test_divide_normal(self):
        self.assertEqual(divide(10, 2), 5.0)
        self.assertAlmostEqual(divide(7, 3), 2.3333333333333335)

    def test_divide_negative_numbers(self):
        self.assertEqual(divide(-10, 2), -5.0)
        self.assertEqual(divide(10, -2), -5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)
        with self.assertRaises(ValueError):
            divide(-5, 0)


if __name__ == '__main__':
    unittest.main()
