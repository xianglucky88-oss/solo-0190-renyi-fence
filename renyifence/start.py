"""Create an empty accountant."""
from .state import State
from .zero import zero


def start(grid):
    return State(zero(grid))
