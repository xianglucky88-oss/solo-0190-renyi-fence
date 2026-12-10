from dataclasses import dataclass

from .event import Event


@dataclass(frozen=True)
class Variant:
    """A release method and its integer utility on the same decision scale."""

    name: str
    utility: int
    event: Event

    def __post_init__(self):
        if not self.name or type(self.utility) is not int or self.utility < 0:
            raise ValueError('each variant needs a name and nonnegative integer utility')


@dataclass(frozen=True)
class Stage:
    """One mandatory or optional choice for an event key and participant class."""

    key: str
    variants: tuple[Variant, ...]
    mandatory: bool = False

    def __post_init__(self):
        variants = tuple(self.variants)
        if not variants or any(v.event.key != self.key for v in variants):
            raise ValueError('variants must use the stage key')
        if len({v.name for v in variants}) != len(variants):
            raise ValueError('duplicate variant name')
        if len({v.event.group for v in variants}) != 1:
            raise ValueError('variants must cover the same participant class')
        object.__setattr__(self, 'variants', variants)


def validate_stages(state, stages):
    from .match_grid import require_grid

    stages = tuple(stages)
    keys = {event.key for event in state.events}
    for stage in stages:
        if stage.key in keys:
            raise ValueError(f'duplicate stage: {stage.key}')
        keys.add(stage.key)
        for variant in stage.variants:
            require_grid(state.shared.grid, variant.event.curve)
    return stages
