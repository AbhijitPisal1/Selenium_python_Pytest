# calculator.py

class CalculatorOperations:
    """
    A unified Calculator class for performing basic arithmetic operations.
    Supports addition, subtraction, multiplication, and division.
    """

    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def add(self):
        """Return the sum of the two numbers."""
        return self.num1 + self.num2

    def subtract(self):
        """Return the difference (num1 - num2)."""
        return self.num1 - self.num2

    def multiply(self):
        """Return the product of the two numbers."""
        return self.num1 * self.num2

    def divide(self):
        """Return the division result (num1 / num2). Raises ValueError if dividing by zero."""
        if self.num2 == 0:
            raise ValueError("Cannot divide by zero.")
        return self.num1 / self.num2

    def is_positive(self, n=None):
        """
        Return True if a number is positive.
        If no number is provided, check if self.num1 is positive.
        """
        if n is None:
            n = self.num1
        return n > 0


# Standalone utility function if needed
def addition(a, b):
    """Return the sum of two numbers."""
    return a + b

