import unittest
from A5 import fahrenheit_to_celsius, fibonacci

class Test5(unittest.TestCase):

    def test_fahrenheit_to_celsius_normal(self):
        self.assertAlmostEqual(fahrenheit_to_celsius(32), 0.0)
        self.assertAlmostEqual(fahrenheit_to_celsius(212), 100.0)
        self.assertAlmostEqual(fahrenheit_to_celsius(-40), -40.0)

    def test_fahrenheit_to_celsius_exceptions(self):
        with self.assertRaises(TypeError):
            fahrenheit_to_celsius("32")
        with self.assertRaises(TypeError):
            fahrenheit_to_celsius(None)

    def test_fibonacci_base_cases(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)

    def test_fibonacci_correct_values(self):
        self.assertEqual(fibonacci(2), 1)
        self.assertEqual(fibonacci(5), 5)
        self.assertEqual(fibonacci(10), 55)

    def test_fibonacci_exceptions(self):
        with self.assertRaises(ValueError):
            fibonacci(-5)
            
        with self.assertRaises(TypeError):
            fibonacci(3.5)
        with self.assertRaises(TypeError):
            fibonacci("5")

if __name__ == '__main__':
    unittest.main()