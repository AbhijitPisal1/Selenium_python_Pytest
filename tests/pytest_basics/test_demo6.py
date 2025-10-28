import pytest


@pytest.fixture
def sample_data():
    print("\n Setup : Creating tests data")  # Runs before the test
    data = {"name":"Mark", "age":30}
    return data     # provides the data for test


def test_example(sample_data):
    assert sample_data["name"] == "Mark"
    assert sample_data["age"] == 30
    print("Test executed successfully")