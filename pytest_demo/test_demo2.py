import pytest

@pytest.mark.smoke
def test_thirdProgram():
    """
    Expected to fail (on purpose) to demonstrate assertion failure with message.
    """
    msg = 'Hello'
    assert msg == "Hi", "Test failed because strings do not match"


def test_additionProgram():
    a = 2
    b = 4
    assert a + 2 == b, "Addition does not match"


@pytest.mark.skip
def test_skippingProgram():
    """
    - This test is marked with @pytest.mark.skip.
    - It will not be executed when running the test suite.
    - Use this marker to temporarily disable tests without deleting them.
    """
    print("This is marked for skipping")


@pytest.mark.xfail
def test_goodMorningProgram():
    """
    Test: Expected Failure (xfail)
    ------------------------------
    - This test is marked with @pytest.mark.xfail.
    - It will run but pytest will not treat it as a failure if it fails.
    - Useful for:
        - Tests that are known to fail (e.g., unimplemented features)
        - Cases where a failing test is required to proceed but should not block builds
    """
    print("Hello Everyone, Good Morning")



def test_crossBroswer(crossBrowser):
    print(crossBrowser)
    """
    datadriven and parametrization can be done with return statement in tuple format
    """
