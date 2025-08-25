# calculator_tool.py
# A complete calculator tool covering common operations.
# Safe division/modulus/floor-divide with zero checks.

class Calculator:
    def add(self, a, b):
        """Return the sum of a and b."""
        return a + b

    def subtract(self, a, b):
        """Return the difference a - b."""
        return a - b

    def multiply(self, a, b):
        """Return the product a * b."""
        return a * b

    def divide(self, a, b):
        """Return the division a / b (float)."""
        if b == 0:
            return "Error: Division by zero"
        return a / b

    def power(self, a, b):
        """Return a raised to the power b."""
        return a ** b

    def modulus(self, a, b):
        """Return the remainder a % b."""
        if b == 0:
            return "Error: Modulus by zero"
        return a % b

    def floor_divide(self, a, b):
        """Return floor division a // b."""
        if b == 0:
            return "Error: Division by zero"
        return a // b
