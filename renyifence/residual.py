"""Compute available headroom in the published budget units."""
from .report import report


def headroom(state, limit):
    return limit.epsilon - report(state, limit.delta).bound.epsilon
