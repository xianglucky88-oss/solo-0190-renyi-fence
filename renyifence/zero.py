"""Construct the identity for sequential composition."""
from .curve import Curve


def zero(grid):
    grid = tuple(grid)
    return Curve(grid, (0.0,) * len(grid))
