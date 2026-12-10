from dataclasses import dataclass

from .apply import apply
from .pareto import Candidate, insert, profile
from .release_choices import validate_stages
from .report import report


@dataclass(frozen=True)
class Selection:
    status: str
    utility: int | None
    choices: tuple
    state: object
    evaluated: int
    peak_frontier: int


def _result(candidate, base, status, evaluated, peak):
    if candidate is None:
        return Selection(status, None, (), base, evaluated, peak)
    return Selection(status, candidate.utility, candidate.choices, candidate.state, evaluated, peak)


def select_release(state, stages, limit, *, evaluations=100_000, frontier_limit=2_000):
    """Maximize release utility under class-specific Rényi conversion.

    An exhausted search keeps only a complete, affordable incumbent, if one was
    found. Discarding a physically dominated prefix is safe at every future stage.
    """
    stages = validate_stages(state, stages)
    if any(type(cap) is not int or cap < 1 for cap in (evaluations, frontier_limit)):
        raise ValueError('search caps must be positive integers')
    if report(state, limit.delta).bound.epsilon > limit.epsilon:
        return _result(None, state, 'infeasible', 0, 0)
    groups = tuple(sorted({v.event.group for s in stages for v in s.variants if v.event.group is not None}))
    initial = Candidate(state, 0, (), profile(state, groups))
    frontier = [initial]
    incumbent = initial if not any(stage.mandatory for stage in stages) else None
    last_required = max((i for i, stage in enumerate(stages) if stage.mandatory), default=-1)
    evaluated, peak = 0, 1
    for index, stage in enumerate(stages):
        future = []
        for parent in sorted(frontier, key=lambda row: -row.utility):
            if not stage.mandatory:
                insert(future, parent)
                peak = max(peak, len(future))
                if len(future) > frontier_limit:
                    return _result(incumbent, state, 'budget', evaluated, peak)
            for variant in stage.variants:
                if evaluated == evaluations:
                    return _result(incumbent, state, 'budget', evaluated, peak)
                evaluated += 1
                candidate = apply(parent.state, variant.event)
                if report(candidate, limit.delta).bound.epsilon > limit.epsilon:
                    continue
                row = Candidate(candidate, parent.utility + variant.utility,
                                parent.choices + ((stage.key, variant.name),), profile(candidate, groups))
                if index >= last_required and (incumbent is None or row.utility > incumbent.utility):
                    incumbent = row
                insert(future, row)
                peak = max(peak, len(future))
                if len(future) > frontier_limit:
                    return _result(incumbent, state, 'budget', evaluated, peak)
        if not future:
            return _result(None, state, 'infeasible', evaluated, peak)
        frontier = future
    return _result(max(frontier, key=lambda row: row.utility), state, 'optimal', evaluated, peak)
