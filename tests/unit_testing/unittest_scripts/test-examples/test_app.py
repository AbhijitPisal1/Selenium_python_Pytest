import unittest
from unittest.mock import patch, MagicMock
from tests.unit_testing.pytest_scripts.apps.app import get_user_profile


class TestGetUserProfile(unittest.TestCase):

    @patch("app.requests.get")  # mock the requests.get call inside app.py
    def test_get_user_profile_success(self, mock_get):
        # Arrange
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "name": "Alice",
            "email": "alice@example.com",
            "status": "active"
        }
        mock_get.return_value = mock_response

        # Act
        result = get_user_profile(1)

        # Assert
        self.assertEqual(result["name"], "Alice")
        self.assertEqual(result["email"], "alice@example.com")
        self.assertTrue(result["active"])
        mock_get.assert_called_once_with("https://api.example.com/users/1")

    @patch("app.requests.get")
    def test_get_user_profile_failure(self, mock_get):
        # Arrange
        mock_response = MagicMock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response

        # Act & Assert
        with self.assertRaises(ConnectionError):
            get_user_profile(2)
        mock_get.assert_called_once_with("https://api.example.com/users/2")


if __name__ == "__main__":
    unittest.main()


"""
When using unittest.mock.patch
✅ What happens:
    patch() temporarily replaces a real function, method, or object in the module where it’s used during the test.
    The replacement is usually a MagicMock object (or something you provide).
    You can configure this mock’s return values, side effects, or assertions.

✅ Example in plain English:
    “Replace requests.get in app.py with a fake function (MagicMock) that pretends to return an API response — just for this test.”
"""