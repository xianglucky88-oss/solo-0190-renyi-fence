"""Committed privacy accounting state."""
from dataclasses import dataclass
from .curve import Curve
from .event import Event


@dataclass(frozen=True)
class State:
    shared: Curve
    groups: tuple[tuple[str, Curve], ...] = ()
    events: tuple[Event, ...] = ()
