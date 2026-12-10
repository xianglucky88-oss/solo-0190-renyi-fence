from dataclasses import dataclass

from .propose import propose
from .release_choices import validate_stages
from .report import report


@dataclass(frozen=True)
class ReplacementImpact:
    key: str
    alternative: str
    accepted: bool
    utility_change: int
    epsilon: float
    class_changes: tuple


def _resolve(stages, decisions):
    decisions = tuple(decisions)
    choices = dict(decisions)
    if len(choices) != len(decisions) or not choices.keys() <= {s.key for s in stages}:
        raise ValueError('unknown or repeated release choice')
    selected = {}
    for stage in stages:
        if stage.key in choices:
            selected[stage.key] = next((v for v in stage.variants if v.name == choices[stage.key]), None)
            if selected[stage.key] is None:
                raise ValueError(f'unknown release variant for {stage.key}')
        elif stage.mandatory:
            raise ValueError(f'mandatory choice missing for {stage.key}')
    return selected


def replay_selection(state, stages, decisions, limit):
    selected = _resolve(validate_stages(state, stages), decisions)
    return propose(state, (v.event for v in selected.values()), limit), sum(v.utility for v in selected.values())


def replacement_impacts(state, stages, decisions, limit):
    """Re-evaluate alternatives atomically, allowing the critical class and order to change."""
    stages = validate_stages(state, stages)
    selected = _resolve(stages, decisions)
    base = report(state, limit.delta)
    original = propose(state, (v.event for v in selected.values()), limit).projected
    output = []
    for stage in stages:
        old = selected.get(stage.key)
        others = tuple(v.event for key, v in selected.items() if key != stage.key)
        for variant in stage.variants:
            if variant == old:
                continue
            receipt = propose(state, (*others, variant.event), limit)
            previous = dict(original.classes)
            updated = dict(receipt.projected.classes)
            shared = dict(base.classes)[None]
            changes = tuple((key, previous.get(key, previous[None]).epsilon - shared.epsilon,
                             updated.get(key, updated[None]).epsilon - shared.epsilon,
                             updated.get(key, updated[None]).order) for key in dict.fromkeys((*previous, *updated)))
            output.append(ReplacementImpact(stage.key, variant.name, receipt.accepted,
                                            variant.utility - (old.utility if old else 0),
                                            receipt.projected.bound.epsilon, changes))
    return tuple(output)
