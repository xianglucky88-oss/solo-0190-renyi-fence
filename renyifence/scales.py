"""Validation for mechanism scales and budgets."""
from math import isfinite


def positive(value, name):
    value = float(value)
    if not isfinite(value) or value <= 0:
        raise ValueError(f'{name} must be positive and finite')
    return value


def nonnegative(value, name):
    value = float(value)
    if not isfinite(value) or value < 0:
        raise ValueError(f'{name} must be nonnegative and finite')
    return value
