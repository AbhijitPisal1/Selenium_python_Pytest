import pytest

from tests.unit_testing.pytest_scripts.apps.calculator import Calculator

def test_division_by_zero_v1():
    div = Calculator(100, 0)
    with pytest.raises(ZeroDivisionError):
        result = div.calc_division()

def test_division_by_zero_v2():
    div = Calculator(100, 0)
    with pytest.raises(ZeroDivisionError) as error_info:
        result = div.calc_division()
    print(error_info.value)
    assert "division by zero" in str(error_info.value)