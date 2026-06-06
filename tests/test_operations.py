"""Parameterized unit tests for the arithmetic operations."""

import pytest

from app.operations import (
    Operation,
    Addition,
    Subtraction,
    Multiplication,
    Division,
)


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-1, 1, 0),
        (0, 0, 0),
        (2.5, 0.5, 3.0),
    ],
)
def test_addition(a, b, expected):
    assert Addition().execute(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),
        (0, 5, -5),
        (-2, -2, 0),
    ],
)
def test_subtraction(a, b, expected):
    assert Subtraction().execute(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (3, 4, 12),
        (-2, 5, -10),
        (0, 100, 0),
    ],
)
def test_multiplication(a, b, expected):
    assert Multiplication().execute(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5),
        (9, 3, 3),
        (1, 4, 0.25),
    ],
)
def test_division(a, b, expected):
    assert Division().execute(a, b) == expected


def test_division_by_zero_raises():
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        Division().execute(1, 0)


def test_operation_cannot_be_instantiated():
    """The abstract base class must not be instantiable on its own (CLO6)."""
    with pytest.raises(TypeError):
        Operation()
