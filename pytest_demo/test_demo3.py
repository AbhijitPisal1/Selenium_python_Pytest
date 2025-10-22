import pytest

@pytest.fixture()
def setup():
    """
    - Code before `yield` runs before the test (setup)
    - Code after `yield` runs after the test (teardown)
    """
    print("This is a setup method used as fixture")
    yield  # Pauses here until the test function completes
    print("This will run after completion of test due to yield statement (teardown)")


def test_fixtureDemo(commonfixture, setup):
    """
    Execution Order:
    ----------------
    1. commonfixture setup (from conftest.py)
    2. setup (before yield)
    3. test body
    4. setup (after yield — teardown)
    """
    print("I will be doing some testing here")
