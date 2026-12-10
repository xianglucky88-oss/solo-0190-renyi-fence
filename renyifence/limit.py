"""The release limit shared by a batch of proposals."""
from dataclasses import dataclass
from .delta import penalty
from .scales import nonnegative


@dataclass(frozen=True)
class Limit:
    epsilon: float
    delta: float

    def __post_init__(self):
        nonnegative(self.epsilon, 'epsilon')
        penalty(self.delta)
