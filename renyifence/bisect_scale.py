"""Find an accepting upper bracket for a decreasing cost function."""
from math import isfinite


def search(check, lower, upper, steps):
    evaluations = 1
    first = check(lower)
    if first.accepted:
        return lower, None, first, evaluations
    last = check(upper)
    evaluations += 1
    if not last.accepted:
        return None
    for _ in range(steps):
        middle = lower + (upper-lower)/2
        if not isfinite(middle) or middle in (lower, upper):
            break
        decision = check(middle)
        evaluations += 1
        if decision.accepted:
            upper, last = middle, decision
        else:
            lower = middle
    return upper, lower, last, evaluations
