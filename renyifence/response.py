"""Rényi divergence for symmetric binary randomized response."""
from math import log, log1p
from .curve import Curve
from .logsum import log_add
from .orders import orders
from .zero import zero


def randomized_response(grid, keep):
    grid = orders(grid)
    if not 0.5 <= keep < 1:
        raise ValueError('retention probability must be in [0.5, 1)')
    if keep == 0.5:
        return zero(grid)
    p, q = log(keep), log1p(-keep)
    costs = tuple(min(p-q, max(0., log_add(p+(a-1)*(p-q), q-(a-1)*(p-q))/(a-1))) for a in grid)
    return Curve(grid, costs)
