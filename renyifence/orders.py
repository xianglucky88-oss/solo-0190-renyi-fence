"""Finite Rényi order grids used for discrete minimization."""
from math import isfinite


def orders(values):
    grid = tuple(float(value) for value in values)
    if not grid or any(not isfinite(a) or a <= 1 for a in grid):
        raise ValueError('orders must be finite and above one')
    if any(a >= b for a, b in zip(grid, grid[1:])):
        raise ValueError('orders must be strictly increasing')
    return grid
