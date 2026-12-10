"""Pointwise conservative bound over disjoint participant classes."""
from .curve import Curve
from .match_grid import require_grid


def envelope(curves):
    curves = tuple(curves)
    if not curves:
        raise ValueError('empty class collection')
    grid = curves[0].grid
    for curve in curves:
        require_grid(grid, curve)
    return Curve(grid, tuple(map(max, zip(*(curve.costs for curve in curves)))))
