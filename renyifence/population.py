"""Resolve the total curve experienced by each participant class."""
from .sequential import add


def population(state):
    return ((None, state.shared),) + tuple((key, add(state.shared, curve)) for key, curve in state.groups)
