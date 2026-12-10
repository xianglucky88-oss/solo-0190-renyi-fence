"""Calculate the stricter single-order population comparison."""
from .envelope import envelope
from .epsilon import bound
from .population import population


def common_order(state, delta):
    return bound(envelope(curve for _, curve in population(state)), delta)
