import pytest

from conftest import commonfixture


@pytest.mark.usefixtures("commonfixture")
class TestExample:
    """
        TestExample Class
        -----------------
        - All test methods in this class automatically use the `commonfixture`.
        - `@pytest.mark.usefixtures(...)` is used to apply fixtures at the class level.
        - This is cleaner than adding the fixture as a parameter to every method.
    """

    def test_Demo1(self):
        print("Running Demo1 method......")

    def test_Demo2(self):
        print("Running Demo2 method......")

    def test_Demo3(self):
        print("Running Demo3 method......")

    def test_Demo4(self):
        print("Running Demo4 method......")