"""One immutable mechanism execution declaration."""
from dataclasses import dataclass
from .curve import Curve
from .times import count


@dataclass(frozen=True)
class Event:
    key: str
    curve: Curve
    group: str | None = None
    times: int = 1

    def __post_init__(self):
        if not isinstance(self.key, str) or not self.key.strip():
            raise ValueError('missing stage key')
        if self.group is not None and (not isinstance(self.group, str) or not self.group.strip()):
            raise ValueError('invalid participant class')
        count(self.times)
