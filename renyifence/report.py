"""Report a uniform epsilon via class-specific order minimization."""
from dataclasses import dataclass
from .epsilon import Bound, bound
from .population import population


@dataclass(frozen=True)
class Report:
    delta: float
    worst_group: str | None
    bound: Bound
    classes: tuple


def report(state, delta):
    classes = tuple((key, bound(curve, delta)) for key, curve in population(state))
    group, worst = max(classes, key=lambda pair: pair[1].epsilon)
    return Report(delta, group, worst, classes)
