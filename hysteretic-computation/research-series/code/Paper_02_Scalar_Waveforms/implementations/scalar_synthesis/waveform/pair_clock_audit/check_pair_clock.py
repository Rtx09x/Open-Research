

from fractions import Fraction as F
from itertools import product
from math import lcm
from random import Random
import json


def bits(indices):
    return sum(1 << index for index in indices)


def compile_graph(levels, sizes, upward, downward):
    levels = list(map(F, levels))
    assert len(levels) == len(sizes) and all(size > 0 for size in sizes)
    assert all(first < second for first, second in zip(levels, levels[1:]))
    assert len(upward) == len(downward) == len(levels)-1
    starts = [sum(sizes[:i]) for i in range(len(sizes))]
    groups = [list(range(start, start+size)) for start, size in zip(starts, sizes)]
    count = sum(sizes)
    n = count+10*(len(levels)-1)
    span = 8*(levels[-1]-levels[0]+1)
    widths = [second-first for first, second in zip(levels, levels[1:])]
    eps = min(widths, default=F(1))/(1000*(count+2))
    constants = [F(0)]*n
    rows = [{} for _ in range(n)]

    def add(row, col, coefficient):
        assert row != col
        rows[row][col] = rows[row].get(col, F(0))+coefficient

    for group in groups:
        for j, bit in enumerate(group):
            constants[bit] = levels[0]+span/2+eps*F(j+1, 4*(len(group)+1))

    incoming_below = [0]*count
    for i, targets in enumerate(upward):
        assert len(targets) == sizes[i]
        for j, target in enumerate(targets):
            assert 0 <= target < sizes[i+1]
            row, col = groups[i+1][target], groups[i][j]
            add(row, col, -eps)
            incoming_below[row] += 1
    for i, targets in enumerate(downward):
        assert len(targets) == sizes[i+1]
        for j, target in enumerate(targets):
            assert 0 <= target < sizes[i]
            add(groups[i][target], groups[i+1][j], -eps)

    for i, width in enumerate(widths):
        base = levels[i]
        mid = base+width/2

        def at(percent):
            return base+F(percent, 100)*width

        def clock(slot, rise, fall):
            r = count+10*i+2*slot
            s = r+1
            u1, u2 = map(at, rise)
            d1, d2 = map(at, fall)
            assert d2 < d1 < u1 < u2
            constants[r] = u1
            add(r, s, d1+span-u1)
            constants[s] = d2+span
            add(s, r, u2-d2-span)
            return r, s

        r, s = clock(0, (50, 96), (49, 4))
        for row in range(count):
            add(row, r, width/2)
            add(row, s, width/2)

        r, s = clock(1, (74, 78), (46, 45))
        for row in groups[i+1]:
            coefficient = at(78)-mid-span/2
            add(row, r, coefficient)
            add(row, s, -coefficient)

        r, s = clock(2, (86, 90), (42, 41))
        for row in groups[i]:
            coefficient = at(88)-mid-span/2
            add(row, r, coefficient)
            add(row, s, -coefficient)

        r, s = clock(3, (53, 54), (35, 32))
        for row in groups[i]:
            coefficient = mid-span/2-at(32)-eps*incoming_below[row]
            add(row, r, coefficient)
            add(row, s, -coefficient)

        r, s = clock(4, (56, 57), (20, 16))
        for row in groups[i+1]:
            coefficient = mid-span/2-at(18)
            add(row, r, coefficient)
            add(row, s, -coefficient)

    masks = []
    for i, group in enumerate(groups):
        prefix = bits(range(starts[i])) | bits(range(count, count+10*i))
        masks.append([prefix | 1 << bit for bit in group])

    denominators = [value.denominator for value in [span, *levels, *constants]]
    denominators.extend(value.denominator for row in rows for value in row.values())
    scale = lcm(*denominators)
    return {
        'span': int(span*scale),
        'levels': [int(value*scale) for value in levels],
        'rows': [(int(bias*scale), {1 << col: int(value*scale) for col, value in row.items()})
                 for bias, row in zip(constants, rows)],
        'canonical': masks,
    }


def replay_graph(levels, sizes, upward, downward):
    system = compile_graph(levels, sizes, upward, downward)
    span, levels, rows = system['span'], system['levels'], system['rows']
    canonical = system['canonical']
    margin = None
    cache = {}

    def excess(amount):
        nonlocal margin
        assert amount > 0
        margin = amount if margin is None else min(margin, amount)

    def stable(state, field):
        if state not in cache:
            above, below = [], []
            for i, (base, couplings) in enumerate(rows):
                bit = 1 << i
                upper = base+sum(value for col, value in couplings.items() if state & col)
                if state & bit:
                    below.append((upper-span, bit))
                else:
                    above.append((upper, bit))
            cache[state] = sorted(above), sorted(below, reverse=True)
        above, below = cache[state]
        if above:
            excess(above[0][0]-field)
        if below:
            excess(field-below[0][0])
        return above, below

    for level, masks in zip(levels, canonical):
        for state in masks:
            stable(state, level)

    transitions = events = 0
    for i, (ups, downs) in enumerate(zip(upward, downward)):
        configurations = ((i, i+1, ups, True), (i+1, i, downs, False))
        for source_level, target_level, targets, ascending in configurations:
            sign = 1 if ascending else -1
            end = levels[target_level]
            for j, target in enumerate(targets):
                state = canonical[source_level][j]
                field = levels[source_level]
                steps = 0
                while True:
                    above, below = stable(state, field)
                    candidates = above if ascending else below
                    if not candidates or sign*(candidates[0][0]-end) >= 0:
                        break
                    level, bit = candidates[0]
                    excess(sign*(level-field))
                    if len(candidates) > 1:
                        excess(sign*(candidates[1][0]-level))
                    assert bool(state & bit) != ascending
                    state ^= bit
                    field = level
                    steps += 1
                    assert steps <= len(rows)
                stable(state, end)
                assert state == canonical[target_level][target]
                transitions += 1
                events += steps
    return transitions, events, margin


def run():
    reports = []

    def accumulate(tables, label):
        count = transitions = events = 0
        margin = None
        for levels, sizes, upward, downward in tables:
            rows, flips, slack = replay_graph(levels, sizes, upward, downward)
            count += 1
            transitions += rows
            events += flips
            margin = slack if margin is None else min(margin, slack)
        reports.append(dict(case=label, tables=count, transitions=transitions,
                            events=events, minimum_integer_margin=margin))

    def exhaustive():
        for low, high in product(range(1, 4), repeat=2):
            for u in product(range(high), repeat=low):
                for d in product(range(low), repeat=high):
                    yield [-9, -8], [low, high], [u], [d]

    def random_tables():
        rng = Random(271828)
        for trial in range(40):
            sizes = [rng.randrange(1, 6) for _ in range(rng.randrange(3, 7))]
            levels = [F(-200)]
            for _ in range(len(sizes)-1):
                levels.append(levels[-1]+F(rng.randrange(1, 300), rng.randrange(1, 5000)))
            u = [[rng.randrange(b) for _ in range(a)] for a, b in zip(sizes, sizes[1:])]
            d = [[rng.randrange(a) for _ in range(b)] for a, b in zip(sizes, sizes[1:])]
            yield levels, sizes, u, d

    accumulate(exhaustive(), 'all adjacent map pairs with 1–3 states per level')
    accumulate(random_tables(), 'deterministic random nonuniform multilevel cases')
    accumulate([
        ([F(-10**12), -1, F(-10**7+1, 10**7), F(1, 10**9), 10**12],
         [2, 1, 4, 3, 1], [[0, 0], [3], [1, 1, 1, 1], [0, 0, 0]],
         [[1], [0]*4, [3, 0, 3], [0]]),
        ([-4], [1], [], []),
        ([-8, -5, -3, -1], [1, 1, 1, 1], [[0]]*3, [[0]]*3),
        ([-1, 1, 2], [8, 7, 6], [[0]*8, [0]*7], [[0]*7, [0]*6]),
    ], 'wide/narrow, singleton, merging, bidirectional, and full indegree controls')
    print(json.dumps(reports, indent=2))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    run()
