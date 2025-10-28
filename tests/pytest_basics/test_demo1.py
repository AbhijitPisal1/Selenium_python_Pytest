# Any pytest file should start with `test_` or end with `_test.py`
import pytest

def test_firstProgram():
    """
    A test function must:
    ----------------------
    - Be defined using `def`
    - Have a name that starts with `test_` to be auto-discovered by pytest
    - Contain all test logic inside the function body

    Note:
    - If two functions have the same name, the first implementation will be overridden (last one takes effect).
    """
    print("Hello")

@pytest.mark.smoke
def test_secondProgram():
    print("Good Morning")

"""
Pytest Execution Guide
----------------------

How to Run Tests from the Command Line:
---------------------------------------

1. Run All Tests in Current Directory:
    > py.test
    or
    > pytest

2. Show Detailed Output and Print Logs:
    > py.test -v -s

    - `-v` : verbose mode, shows test names and statuses
    - `-s` : shows `print()` output in console/logs

3. Run Tests in a Specific File:
    > py.test test_sample.py -v -s

4. Run Specific Test Case by Name (Keyword Matching):
    > py.test -k "test_firstProgram" -v -s

    - `-k` : runs tests with names matching the keyword expression

5. Run Tests by Custom Marker (e.g., @pytest.mark.smoke):
    > py.test -m smoke -v -s

    - `-m` : filter tests by tag/marker
    - You must register custom markers in `pytest.ini`
    
Example pytest.ini:
-------------------
    [pytest]
    markers =
        smoke: smoke test cases
        regression: regression test cases

6. Run Tests and generate HTML report 
    - Install pytest-html package
    > py.test test_sample.py -v -s --html=report.html
    
7. Run Tests in parallel
    - Install pytest-xdist package
    > pytest -n 2   --> here two number of workers run parallel
    
Best Practices:
---------------
- Use descriptive test method names
- Organize related tests into files or classes
- Register all custom markers in `pytest.ini` to avoid warnings
- Use `conftest.py` for shared fixtures across files
"""
