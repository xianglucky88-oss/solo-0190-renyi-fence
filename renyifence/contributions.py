"""Explain one published order using additive stage contributions."""
from .repeat import repeat
from .report import report


def contributions(state, delta):
    result = report(state, delta)
    if result.bound.order is None:
        return ()
    index = state.shared.grid.index(result.bound.order)
    return tuple((event.key, repeat(event.curve, event.times).costs[index])
                 for event in state.events if event.group is None or event.group == result.worst_group)
