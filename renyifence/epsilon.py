"""Select the smallest RDP conversion bound on the supplied grid."""
from dataclasses import dataclass
from .delta import penalty


@dataclass(frozen=True)
class Bound:
    epsilon: float
    order: float | None


def bound(curve, delta):
    slack = penalty(delta)
    if not any(curve.costs):
        return Bound(0., None)
    value, order = min((cost + slack/(a-1), a) for a, cost in zip(curve.grid, curve.costs))
    return Bound(value, order)
