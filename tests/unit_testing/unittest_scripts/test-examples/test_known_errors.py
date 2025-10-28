import unittest
from tests.unit_testing.unittest_scripts.apps.Calculator import CalculatorOperations

# --- Addition Tests ---
class TestAddition(unittest.TestCase):

    def test_add_two_positive_numbers(self):
        cal = CalculatorOperations(10, 5)
        result = cal.add()
        self.assertEqual(result, 15)

    def test_add_one_number_and_one_string(self):
        cal = CalculatorOperations(10, "python")
        result = cal.add()
        self.assertEqual(result, 15)

    def test_add_one_number_and_one_string_handled(self):
        cal = CalculatorOperations(10, "python")
        with self.assertRaises(TypeError):
            result = cal.add()
            self.assertEqual(result, 15)
