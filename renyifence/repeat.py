"""Compose repeated uses of the same mechanism."""
from .curve import Curve
from .times import count
from .zero import zero


def repeat(curve, times):
    times = count(times)
    return Curve(curve.grid, tuple(e * times for e in curve.costs)) if times else zero(curve.grid)
