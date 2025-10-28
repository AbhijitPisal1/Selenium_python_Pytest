# tests/test_calculator.py

import unittest
from tests.unit_testing.unittest_scripts.apps.Calculator import CalculatorOperations

# --- Addition Tests ---
class TestAddition(unittest.TestCase):

    def test_add_two_positives(self):
        cal = CalculatorOperations(10, 5)
        result = cal.add()
        self.assertEqual(result, 15)

    def test_add_two_positives_not_zero(self):
        cal = CalculatorOperations(10, 5)
        result = cal.add()
        self.assertNotEqual(result, 0)

    def test_add_result_positive(self):
        cal = CalculatorOperations(10, 5)
        result = cal.add()
        self.assertTrue(result > 0)

    def test_add_result_is_integer(self):
        cal = CalculatorOperations(10, 5)
        result = cal.add()
        self.assertIsInstance(result, int)

# --- Subtraction Tests ---
class TestSubtraction(unittest.TestCase):

    def test_subtract_two_positives(self):
        cal = CalculatorOperations(10, 5)
        result = cal.subtract()
        self.assertEqual(result, 5)

    def test_subtract_result_greater_than_zero(self):
        cal = CalculatorOperations(10, 5)
        result = cal.subtract()
        self.assertGreater(result, 0)

    def test_subtract_result_less_or_equal_expected(self):
        cal = CalculatorOperations(10, 5)
        result = cal.subtract()
        self.assertLessEqual(result, 5)


# --- Multiplication Tests ---
class TestMultiplication(unittest.TestCase):

    def test_multiply_two_positives(self):
        cal = CalculatorOperations(10, 5)
        result = cal.multiply()
        self.assertEqual(result, 50)

    def test_multiply_not_almost_equal(self):
        cal = CalculatorOperations(10, 5)
        result = cal.multiply()
        self.assertNotAlmostEqual(result, 49.999)


# --- Division Tests ---
class TestDivision(unittest.TestCase):

    def test_divide_two_positives(self):
        cal = CalculatorOperations(10, 5)
        result = cal.divide()
        self.assertEqual(result, 2)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            cal = CalculatorOperations(10, 0)
            result = cal.divide()


# --- Positive Number Check Tests ---
class TestIsPositive(unittest.TestCase):

    def test_positive_number(self):
        self.assertTrue(CalculatorOperations.is_positive(5))

    def test_negative_number(self):
        self.assertFalse(CalculatorOperations.is_positive(-5))

    def test_zero_is_not_positive(self):
        self.assertFalse(CalculatorOperations.is_positive(0))


# --- Skipping Tests ---
class TestSkippedTests(unittest.TestCase):

    @unittest.skip("Skipping this test temporarily")
    def test_skipped_example(self):
        self.assertEqual(1, 2)

    @unittest.skipIf(True, "Condition is True, skip")
    def test_skip_if_example(self):
        self.assertEqual(1, 1)


# --- Run tests ---
if __name__ == "__main__":
    unittest.main()
