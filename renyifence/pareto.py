from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    state: object
    utility: int
    choices: tuple
    profile: tuple


def profile(state, groups):
    """Flatten separate shared and class-specific costs in composition order."""
    classes = dict(state.groups)
    zero = (0.0,) * len(state.shared.grid)
    return state.shared.costs + tuple(
        value for group in groups
        for value in (classes[group].costs if group in classes else zero)
    )


def dominates(left, right):
    return left.utility >= right.utility and all(
        a <= b for a, b in zip(left.profile, right.profile, strict=True)
    )


def insert(frontier, candidate):
    """Retain one representative per nondominated utility/cost state."""
    if any(dominates(row, candidate) for row in frontier):
        return
    frontier[:] = [row for row in frontier if not dominates(candidate, row)]
    frontier.append(candidate)
