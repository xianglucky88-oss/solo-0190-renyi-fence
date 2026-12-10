"""Check a batch atomically against the release budget."""
from .receipt import Receipt
from .replay import append_all
from .report import report


def propose(state, events, limit):
    events = tuple(events)
    candidate = append_all(state, events)
    projected = report(candidate, limit.delta)
    accepted = projected.bound.epsilon <= limit.epsilon
    return Receipt(accepted, candidate if accepted else state, projected, tuple(e.key for e in events))
