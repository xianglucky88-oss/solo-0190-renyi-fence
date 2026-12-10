"""Runnable checks for the advanced algorithm workflows."""

from .event import Event
from .gaussian import gaussian
from .limit import Limit
from .release_choices import Stage, Variant
from .select_release import select_release
from .explain_release import replacement_impacts, replay_selection
from .start import start


def fixture():
    grid = (2, 4, 8, 16)
    state, limit = start(grid), Limit(3, .01)
    def stage(key, group, mandatory=False):
        return Stage(key, tuple(Variant(name, utility, Event(key, gaussian(grid, 1, sigma), group))
                                for name, utility, sigma in [('quiet', 3, 3), ('useful', 5, 2)]), mandatory)
    return state, (stage('shared', None, True), stage('a', 'a'), stage('b', 'b')), limit


def optimize_variants():
    state, stages, limit = fixture()
    result = select_release(state, stages, limit)
    assert result.status == 'optimal' and result.utility == 15
    receipt, score = replay_selection(state, stages, result.choices, limit)
    assert receipt.state == result.state and score == result.utility


def reject_mandatory_release():
    state, stages, _ = fixture()
    result = select_release(state, stages, Limit(.01, .01))
    assert result.status == 'infeasible' and result.state == state and result.choices == ()


def cap_release_search():
    state, stages, limit = fixture()
    result = select_release(state, stages, limit, evaluations=1)
    assert result.status == 'budget' and result.evaluated == 1
    assert replay_selection(state, stages, result.choices, limit)[0].accepted


def compare_replacements():
    state, stages, limit = fixture()
    result = select_release(state, stages, limit)
    impacts = replacement_impacts(state, stages, result.choices, limit)
    assert len(impacts) == 3 and all(impact.utility_change == -2 for impact in impacts)
    assert all(impact.accepted and len(impact.class_changes) == 3 for impact in impacts)
