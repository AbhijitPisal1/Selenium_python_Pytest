import pytest
from tests.unit_testing.pytest_scripts.apps.app import get_user_profile


# --- Helper mock class ---
class MockResponse:
    def __init__(self, json_data, status_code):
        self._json_data = json_data
        self.status_code = status_code

    def json(self):
        return self._json_data


def test_get_user_profile_success(monkeypatch):
    """Test successful API response"""

    def mock_get(url):
        assert url == "https://api.example.com/users/1"
        return MockResponse({
            "name": "Alice",
            "email": "alice@example.com",
            "status": "active"
        }, 200)

    # monkeypatch replaces requests.get
    monkeypatch.setattr("app.requests.get", mock_get)

    result = get_user_profile(1)

    assert result["name"] == "Alice"
    assert result["email"] == "alice@example.com"
    assert result["active"] is True


def test_get_user_profile_failure(monkeypatch):
    """Test API failure handling"""

    def mock_get(url):
        return MockResponse({}, 500)

    monkeypatch.setattr("app.requests.get", mock_get)

    with pytest.raises(ConnectionError):
        get_user_profile(99)


"""
Why use monkeypatch
    - Lightweight and simpler for replacing dependencies in functional code.
    - Automatically restores original state after each test.
    - Great for testing APIs, file I/O, time.sleep, database calls, etc.
    - Perfect for quick prototyping or when you don’t need full-blown mocks.
    
When using pytest + monkeypatch

✅ What happens:
    monkeypatch.setattr(target, new_value) directly replaces an attribute or function on an existing module/class/object.   
    You can replace it with:    
    - a custom mock function, or
    - a mock class/object you define yourself.
    Pytest automatically restores the original attribute after the test.

✅ Example in plain English:
    “Replace requests.get with my own small fake function that returns a custom MockResponse object.”
"""