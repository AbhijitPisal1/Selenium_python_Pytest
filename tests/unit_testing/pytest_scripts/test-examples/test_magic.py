from tests.unit_testing.pytest_scripts.apps import magic as m


def test_get_a_number():
    result = m.get_a_number()
    assert result == 25.00


def test_get_a_double():
    result = m.get_double(20)
    assert result == 40.00

def test_get_list():
    result = m.get_a_list('a', 'b', 'c', 'd')
    assert result == ['a', 'b', 'c', 'd']