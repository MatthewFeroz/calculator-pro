"""Arithmetic operations modeled with object-oriented programming.

Each operation is a class that inherits from the abstract base class
``Operation`` and implements ``execute``. This polymorphic design (CLO6)
lets the calculator treat every operation the same way and makes adding a
new operation as simple as writing one more subclass (DRY / open-closed).
"""

from abc import ABC, abstractmethod


class Operation(ABC):
    """Abstract base class that defines the interface for an operation."""

    #: Human-friendly name, overridden by each subclass.
    name = "operation"

    @abstractmethod
    def execute(self, a: float, b: float) -> float:
        """Perform the operation on operands ``a`` and ``b`` and return the result."""


class Addition(Operation):
    """Add two numbers."""

    name = "addition"

    def execute(self, a: float, b: float) -> float:
        return a + b


class Subtraction(Operation):
    """Subtract the second number from the first."""

    name = "subtraction"

    def execute(self, a: float, b: float) -> float:
        return a - b


class Multiplication(Operation):
    """Multiply two numbers."""

    name = "multiplication"

    def execute(self, a: float, b: float) -> float:
        return a * b


class Division(Operation):
    """Divide the first number by the second, guarding against zero."""

    name = "division"

    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
