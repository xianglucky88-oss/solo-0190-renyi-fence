"""Compose privacy curves for mechanisms affecting the same participant."""
from .curve import Curve
from .match_grid import require_grid


def add(left, right):
    require_grid(left.grid, right)
    return Curve(left.grid, tuple(a + b for a, b in zip(left.costs, right.costs)))
