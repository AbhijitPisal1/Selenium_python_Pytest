import json
import pytest

# --- Load JSON file ---
with open('../data/credentials.json') as f:
    test_data = json.load(f)  # Load entire JSON as dict
    print("\nLoaded JSON:", test_data)
    user_credentials_list = test_data['user_credentials']  # Extract list of dicts

# --- Parametrize the test ---
@pytest.mark.smoke
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_json_data(user_credentials):
    username = user_credentials['username']
    password = user_credentials['password']
    print(f"\nRunning test with -> username: {username}, password: {password}")
    assert username and password
