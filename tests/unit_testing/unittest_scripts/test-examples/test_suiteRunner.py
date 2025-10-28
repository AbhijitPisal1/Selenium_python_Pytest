"""
--------
This script demonstrates how to organize and run automated tests using Python's built-in 
unittest framework. The goal is to:

1. Load test cases from different modules or specific test classes.
2. Group them into a TestSuite to run together.
3. Execute all tests using a TestRunner and display detailed results.

This approach makes it easy to manage and execute large sets of tests efficiently, 
ensuring your code works as expected.
--------
"""

# 1. Import unittest and test modules
import unittest
import test_calculator
import test_mainCalculator_v1

# - 'unittest' is Python’s built-in testing framework.
# - Test modules contain classes derived from unittest.TestCase.

# 2. Create a TestLoader
# TestLoader finds and loads test cases from modules or classes.
loader = unittest.TestLoader()

# 3. Create a TestSuite
# TestSuite is a container to hold test cases and/or other test suites.
suite = unittest.TestSuite()

# 4. Add tests to the suite

# 4a. Load all test cases from a module
suite.addTests(loader.loadTestsFromModule(test_mainCalculator_v1))

# 4b. Load all test methods from a specific class
suite.addTests(loader.loadTestsFromTestCase(test_calculator.TestCalculator))

# 5. Create a TextTestRunner
# TextTestRunner runs the test suite and prints results to the console.
# 'verbosity=2' gives detailed output for each test (pass/fail/skip).
runner = unittest.TextTestRunner(verbosity=2)

# 6. Run the test suite
# Executes all tests in the suite and prints a summary of results.
test_results = runner.run(suite)

total_ran = test_results.testsRun
skipped_tests = test_results.skipped
total_skipped_num = len(test_results.skipped)
total_errors = len(test_results.errors)
total_failed = len(test_results.failures)

print(f"Total Ran {total_ran}")
print(f"Skipped tests {skipped_tests}")
print(f"Total Skipped {total_skipped_num}")
print(f"Total Errors {total_errors}")
print(f"Total Failed {total_failed}")