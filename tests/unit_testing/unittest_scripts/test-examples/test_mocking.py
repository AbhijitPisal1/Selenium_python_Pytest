"""
What is unittest.mock?

unittest.mock is a submodule of unittest used to replace parts of your system under test with mock objects.

It allows you to:

Isolate code for unit testing.

Simulate external dependencies (like APIs, databases, or file systems).

Control return values, track calls, and verify interactions.

2️⃣ Why use it?

In automation and testing, sometimes you don’t want to:

Call a real API.

Send real emails.

Access a real database.

Instead, you mock those parts, so you can test your logic independently.

Term	Description
Mock	General-purpose mock object. You can set return values, track calls, and assert calls.
patch	A decorator or context manager to temporarily replace an object in a module with a mock.
MagicMock	Like Mock, but supports magic methods (e.g., __getitem__, __iter__).

"""


# car.py
import unittest
from unittest.mock import patch
from tests.unit_testing.unittest_scripts.apps.sample_Car import Car

class TestCar(unittest.TestCase):

    @patch("sample_Car.requests.get")  # mock the requests.get method in car module
    def test_accelerate_with_clear_traffic(self, mock_get):
        # Set up mock return value
        mock_get.return_value.json.return_value = {"status": "clear"}

        car = Car("VW")
        speed = car.accelerate()

        # Assert the speed increased
        self.assertEqual(speed, 10)
        # Assert requests.get was called once
        mock_get.assert_called_once_with("https://trafficapi.com/check")

if __name__ == "__main__":
    unittest.main()
