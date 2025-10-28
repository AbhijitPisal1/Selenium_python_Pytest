# Skipping Tests

import sys
import pytest
from tests.unit_testing.pytest_scripts.apps.employee import Employee
# skip, xfail, xpass, skipif

test_boolean_1_run = "don't run"


@pytest.mark.skipif(sys.version_info < (3, 6), reason="Python 3.10 not found")
def test_boolean_1():
    status = 100
    assert status == 100


def test_boolean_2():
    status = 100
    assert status == 100

@pytest.mark.xfail
def test_boolean_3():
    status = 100
    assert status == 20

@pytest.mark.skip
def test_boolean_4():
    status = 100
    assert status == 10

@pytest.mark.skipif(test_boolean_1_run == "don't run", reason="Test not required")
def test_boolean_5():
    status = 100
    assert status == 10