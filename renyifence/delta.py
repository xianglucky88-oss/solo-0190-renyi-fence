"""Normalize the additive privacy slack."""
from math import log


def penalty(delta):
    if not 0 < delta < 1:
        raise ValueError('delta must be in (0, 1)')
    return -log(delta)
