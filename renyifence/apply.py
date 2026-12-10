"""Apply a stage without mutating any existing snapshot."""
from .repeat import repeat
from .sequential import add
from .state import State
from .zero import zero


def apply(state, event):
    if any(old.key == event.key for old in state.events):
        raise ValueError(f'duplicate stage: {event.key}')
    shared = state.shared
    groups = dict(state.groups)
    cost = repeat(event.curve, event.times)
    if event.group is None:
        shared = add(shared, cost)
    else:
        groups[event.group] = add(groups.get(event.group, zero(shared.grid)), cost)
    return State(shared, tuple(sorted(groups.items())), state.events + (event,))
