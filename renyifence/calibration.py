"""Result of a monotone budget search."""
from dataclasses import dataclass
from .report import Report


@dataclass(frozen=True)
class Calibration:
    sigma: float
    rejected_below: float | None
    projected: Report
    evaluations: int
