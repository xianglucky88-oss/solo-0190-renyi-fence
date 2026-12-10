"""Rényi divergence for a Gaussian mechanism with known sensitivity."""
from .curve import Curve
from .orders import orders
from .scales import nonnegative, positive


def gaussian(grid, sensitivity, sigma):
    grid = orders(grid)
    ratio = nonnegative(sensitivity, 'sensitivity') / positive(sigma, 'sigma')
    rho = 0.5 * ratio * ratio
    return Curve(grid, tuple(a * rho for a in grid))
