from tests.unit_testing.pytest_scripts.apps.employee import Employee

def test_base_annual_salary():
     employee = Employee("Mark", "Watson")
     employee.base_annual_salary = 100000.00
     base_salary = employee.base_annual_salary
     assert base_salary == 100000.0


def test_base_annual_salary_less_than_45K():
    employee = Employee("Mark", "Watson")
    employee.base_annual_salary = 30000.00
    base_salary = employee.base_annual_salary
    assert base_salary == 0


def test_base_annual_salary_greater_than_120k():
    employee = Employee("Mark", "Watson")
    employee.base_annual_salary = 130000.00
    base_salary = employee.base_annual_salary
    assert base_salary == 0

def test_employee_name():
    emp = Employee("John", "Hammer")
    assert emp.first_name == "John"
    assert emp.last_name == "Hammer"