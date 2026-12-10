from .advanced_demo import (
    optimize_variants,
    reject_mandatory_release,
    cap_release_search,
    compare_replacements,
)
from .calibrate import calibrate as fit
from .common_order import common_order
from .consistency import consistent
from .contributions import contributions
from .curve import Curve
from .epsilon import bound
from .event import Event
from .gaussian import gaussian
from .limit import Limit
from .propose import propose
from .replay import replay
from .report import report
from .response import randomized_response
from .residual import headroom
from .repeat import repeat
from .start import start

GRID = (2, 4, 8, 16, 32)


def curve():
    assert gaussian(GRID, 2, 2).costs == (1., 2., 4., 8., 16.)
    assert repeat(gaussian(GRID, 2, 2), 0) == gaussian(GRID, 0, 1)
    try:
        replay(GRID, [Event('different', gaussian((3, 5), 2, 1))])
    except ValueError:
        return
    raise AssertionError('incompatible grids combined')


def ledger():
    cost = gaussian(GRID, 1, 3)
    state = replay(GRID, [Event('all', cost), Event('train', cost, 'train', 2), Event('holdout', cost, 'holdout')])
    result = report(state, 0.001)
    assert result.worst_group == 'train' and result.bound == bound(repeat(cost, 3), 0.001)


def budget():
    state = start(GRID)
    limit = Limit(2., 0.001)
    cost = gaussian(GRID, 1, 4)
    accepted = propose(state, [Event('a', cost)], limit)
    rejected = propose(accepted.state, [Event('b', cost), Event('c', cost, times=20)], limit)
    assert accepted.accepted and not rejected.accepted and rejected.state is accepted.state
    assert headroom(accepted.state, limit) > 0


def calibrate():
    state = start(GRID)
    limit = Limit(2., .001)
    result = fit(state, limit, 'train', 1, 5, .01, 100)
    assert result is not None and result.projected.bound.epsilon <= limit.epsilon
    below = gaussian(GRID, 1, result.rejected_below)
    assert not propose(state, [Event('train', below, times=5)], limit).accepted
    assert fit(state, limit, 'train', 1, 5, .01, .05) is None


def review():
    state = replay(GRID, [Event('fast', Curve(GRID, (.1, 4, 8, 16, 32)), 'fast'),
                          Event('steady', Curve(GRID, (1.,)*5), 'steady')])
    assert consistent(state) and report(state, .1).bound.epsilon < common_order(state, .1).epsilon
    assert contributions(state, .1)[0][0] == 'fast'


def privacy():
    assert bound(randomized_response(GRID, .5), .001).epsilon == 0
    assert 0 < randomized_response(GRID, .8).costs[0] < 1.4
    assert report(start(GRID), 1e-20).bound.epsilon == 0


WORKFLOWS = {
    'optimize_variants': optimize_variants,
    'reject_mandatory_release': reject_mandatory_release,
    'cap_release_search': cap_release_search,
    'compare_replacements': compare_replacements,

    'curve': curve,
    'ledger': ledger,
    'budget': budget,
    'calibrate': calibrate,
    'review': review,
    'privacy': privacy,
}


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('workflow', choices=tuple(WORKFLOWS) + ('all',))
    args = parser.parse_args()
    selected = WORKFLOWS if args.workflow == 'all' else (args.workflow,)
    for name in selected:
        WORKFLOWS[name]()
        print(f'OK {name}')


if __name__ == '__main__':
    main()
