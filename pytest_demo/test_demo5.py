import pytest

@pytest.mark.usefixtures("dataLoad")
class TestExamples2:

    def test_editProfile(self, dataLoad):
        print(f"first name is : ", dataLoad[1])
        print(f"complete data : ", dataLoad)
    """
        The 'dataLoad' fixture is included as a parameter here because:
        - Using @pytest.mark.usefixtures("dataLoad") on the class only *activates* the fixture,
          but does NOT pass its returned value into the test methods automatically.
        - To access the fixture’s return value inside the test method, you must explicitly declare it
          as a method parameter.
    
    """

