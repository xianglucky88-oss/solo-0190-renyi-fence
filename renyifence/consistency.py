"""Rebuild and compare a snapshot against its event record."""
from .replay import replay


def consistent(state):
    return state == replay(state.shared.grid, state.events)
