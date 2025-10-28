import unittest
from tests.unit_testing.unittest_scripts.apps.main_calculator import Calculator

class TestsCalculatorBase(unittest.TestCase):

    def setUp(self):
        print("Setup Invoked")

    def tearDown(self):
        print("teardown invoked")

    def test_add_with_two_positives(self):
        calc = Calculator(10, 20)
        result = calc.cal_add()
        self.assertEqual(result, 30)

    def test_add_with_one_positive_and_one_negative(self):
        calc = Calculator(10, -20)
        result = calc.cal_add()
        self.assertEqual(result, -10)

    def test_add_with_two_negatives(self):
        calc = Calculator(-10, -30)
        result = calc.cal_add()
        self.assertEqual(result, -40)

    def test_add_with_two_floats(self):
        calc = Calculator(10.42, 20.87)
        result = calc.cal_add()
        self.assertEqual(result, 31.29)

    @unittest.skip("This will be skipped")
    def test_add_with_two_floats_upto_4_decimals(self):
        calc = Calculator(10.4283, 20.8765)
        result = calc.cal_add()
        self.assertEqual(result, 31.3048)
        
class TestsCalculatorBaseFunctionality(unittest.TestCase):
    def test_add(self):
        calc = Calculator(10, 20)
        result = calc.cal_add()
        self.assertEqual(result, 30)

    def test_diff(self):
        calc = Calculator(100, 20)
        result = calc.cal_diff()
        self.assertEqual(result, 80)

    def test_prod(self):
        calc = Calculator(5, 6)
        result = calc.cal_prod()
        self.assertEqual(result, 30)


class TestsCalculatordiffFunctionality(unittest.TestCase):
    def test_diff_with_two_positives(self):
        calc = Calculator(70, 20)
        result = calc.cal_diff()
        self.assertEqual(result, 50)

    def test_diff_with_first_num_positive_and_second_num_negative(self):
        calc = Calculator(40, -20)
        result = calc.cal_diff()
        self.assertEqual(result, 60)

    def test_diff_with_first_num_negative_and_second_num_positive(self):
        calc = Calculator(-30, 60)
        result = calc.cal_diff()
        self.assertEqual(result, -90)
