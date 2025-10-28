class Calculator:
    """
    A simple Calculator class that performs basic arithmetic operations.

    Unlike the standalone function-based approach (e.g., calc_add(num1, num2)),
    this class stores numbers as instance variables (self.num1, self.num2),
    allowing methods to operate on the same data without passing arguments each time.
    """

    def __init__(self, num1, num2):
        """
        Initialize the Calculator object with two numbers.

        Parameters:
        - num1 (int or float): The first number.
        - num2 (int or float): The second number.
        """
        self.num1 = num1
        self.num2 = num2

    def cal_add(self):
        """Return the sum of the two stored numbers."""
        return self.num1 + self.num2

    def cal_diff(self):
        """Return the difference between the two stored numbers (num1 - num2)."""
        return self.num1 - self.num2

    def cal_prod(self):
        """Return the product of the two stored numbers."""
        return self.num1 * self.num2

