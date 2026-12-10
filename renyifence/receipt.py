"""Decision and projected bound for a submitted batch."""
from dataclasses import dataclass
from .report import Report
from .state import State


@dataclass(frozen=True)
class Receipt:
    accepted: bool
    state: State
    projected: Report
    keys: tuple[str, ...]
