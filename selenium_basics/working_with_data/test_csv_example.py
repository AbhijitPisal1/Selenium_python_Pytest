import csv
import pytest

# --- Read CSV file ---
# Use DictReader → works when CSV has headers
# (first row = keys for each dict)
with open('../data/users.csv', newline='') as f:
    reader = csv.DictReader(f)
    user_credentials_list = [row for row in reader]
    print("\nLoaded CSV:", user_credentials_list)

"""
# If CSV has NO headers, use reader() → returns lists, not dicts
with open('../data/users_no_header.csv', newline='') as f:
    reader = csv.reader(f)
    data = [row for row in reader]
    print(data)
"""

# --- Parametrize test ---
@pytest.mark.regression
@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_csv_data(user_credentials):
    username = user_credentials['username']
    password = user_credentials['password']
    print(f"\nRunning test with -> username: {username}, password: {password}")
    assert username and password
