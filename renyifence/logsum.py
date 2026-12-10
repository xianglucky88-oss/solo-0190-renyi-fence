"""Stable aggregation of a pair of log likelihood terms."""
from math import exp, inf, log1p


def log_add(a, b):
    high, low = max(a, b), min(a, b)
    return high if high in (inf, -inf) else high + log1p(exp(low - high))
