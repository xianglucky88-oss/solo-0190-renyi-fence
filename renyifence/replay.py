"""Replay declared stages using the same immutable event transition."""
from .apply import apply
from .start import start


def append_all(state, events):
    for event in events:
        state = apply(state, event)
    return state


def replay(grid, events):
    return append_all(start(grid), events)
