"""Immutable privacy costs on one order grid."""
from dataclasses import dataclass
from math import isnan
from .orders import orders


@dataclass(frozen=True)
class Curve:
    grid: tuple
    costs: tuple

    def __post_init__(self):
        grid = orders(self.grid)
        costs = tuple(float(e) for e in self.costs)
        if len(grid) != len(costs) or any(isnan(e) or e < 0 for e in costs):
            raise ValueError('expected one nonnegative cost per order')
        object.__setattr__(self, 'grid', grid)
        object.__setattr__(self, 'costs', costs)
