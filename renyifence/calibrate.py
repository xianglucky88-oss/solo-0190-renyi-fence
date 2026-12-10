"""Find a sufficient common Gaussian noise level for a repeated stage."""
from .bisect_scale import search
from .calibration import Calibration
from .event import Event
from .gaussian import gaussian
from .propose import propose
from .scales import positive
from .times import count


def calibrate(state, limit, key, sensitivity, times, lo, hi, group=None, steps=45):
    lo, hi = positive(lo, 'lower sigma'), positive(hi, 'upper sigma')
    if not lo < hi:
        raise ValueError('inverted sigma interval')

    def check(sigma):
        curve = gaussian(state.shared.grid, sensitivity, sigma)
        return propose(state, [Event(key, curve, group, times)], limit)

    answer = search(check, lo, hi, count(steps))
    if answer is None:
        return None
    sigma, below, receipt, evaluations = answer
    return Calibration(sigma, below, receipt.projected, evaluations)
