"""
Note:
- Pytest philosophy encourages independent tests.
- By default, pytest does NOT provide test ordering or dependency features.
- We use plugins like pytest-order and pytest-dependency only when ordering or dependencies are really needed.

"""
import pytest

# ------------------------------
# 1️⃣ Basic independent tests
# ------------------------------

def test_simple_addition():
    result = 2 + 3
    assert result == 5

def test_simple_subtraction():
    result = 5 - 2
    assert result == 3

# ------------------------------
# 2️⃣ Controlling order with pytest-order plugin
# ------------------------------
# Install: pip install pytest-order

@pytest.mark.order(2)
def test_second_order():
    print("This runs second")

@pytest.mark.order(1)
def test_first_order():
    print("This runs first")

# ------------------------------
# 3️⃣ Mimicking dependencies with pytest-dependency
# ------------------------------
# Install: pip install pytest-dependency

@pytest.mark.dependency()
def test_add_book():
    print("Adding book")
    assert True

@pytest.mark.dependency(depends=["test_add_book"])
def test_delete_book():
    print("Deleting book")
    assert True

# ------------------------------
# 4️⃣ Using fixtures for shared setup (recommended)
# ------------------------------

@pytest.fixture
def sample_book():
    """
    Fixture to provide book data or setup.
    Acts as a dependency provider without relying on test execution order.
    """
    print("Setting up book data")
    return {"book_id": 101, "book_name": "Python Testing"}

def test_use_book(sample_book):
    print(f"Using book: {sample_book}")
    assert sample_book["book_id"] == 101

def test_delete_using_book(sample_book):
    print(f"Deleting book: {sample_book}")
    assert sample_book["book_name"] == "Python Testing"

# ------------------------------
# 5️⃣ Parametrized tests example
# ------------------------------

@pytest.mark.parametrize(
    "input_value, expected_result",
    [
        (2, 4),     # 2 squared = 4
        (3, 9),     # 3 squared = 9
        (5, 25),    # 5 squared = 25
        (0, 0),     # 0 squared = 0
    ]
)
def test_square(input_value, expected_result):
    """
    This test will run 4 times with different input values.
    Equivalent to data-driven testing in TestNG.
    """
    result1 = input_value ** 2
    assert result1 == expected_result
# ------------------------------
# 5️⃣ Notes:
# - pytest runs tests in file order by default in order they are written in test file.
# - For strict order: use pytest-order plugin.
# - For conditional execution/dependencies: use pytest-dependency plugin.
# - Fixtures are preferred for sharing setup between tests instead of using depends.
# - Parametrization is useful for running tests with multiple inputs.
# ------------------------------
