#!/usr/bin/env python3


import argparse
import json
from pathlib import Path


def replay(witness):
    n = witness['n']
    enc = witness['encoding']
    m = len(enc)
    assert len(set(enc)) == m and all(0 <= s < 2**n for s in enc)
    table = witness['table']
    category = witness['name'].split('_')[1]
    assert category in {'reset', 'reverse'}
    second = [0] * m if category == 'reset' else [(i - 1) % m for i in range(m)]
    assert table == [[(i + 1) % m, second[i]] for i in range(m)]
    params = witness['parameters']
    assert len(params) == n*n + 3 and all(type(x) is int for x in params)
    span, short, long = params[n*n:]
    margins = [span, short, long - short]
    rows = [params[i*n:(i+1)*n] for i in range(n)]

    def lower(i, state):
        other = [j for j in range(n) if j != i]
        return rows[i][0] + sum(c for c,j in zip(rows[i][1:], other) if state & (1 << j))

    def stability(state, drive):
        margins.extend(drive - lower(i, state) if state & (1 << i)
                       else lower(i, state) + span - drive for i in range(n))
        assert min(margins) > 0, (state, drive)

    def trace(start, height):
        state, drive = start, 0
        up, down = [], []
        up_levels, down_levels = [], []
        stability(state, drive)
        while True:
            thresholds = sorted((lower(i, state) + span, i) for i in range(n) if not state & (1 << i))
            if not thresholds or thresholds[0][0] > height:
                break
            level, bit = thresholds[0]
            margins.extend([level - drive, height - level])
            margins.extend(other - level for other,_ in thresholds[1:])
            state |= 1 << bit
            drive = level
            stability(state, drive)
            up.append(bit)
            up_levels.append(drive)
        peak, drive = state, height
        stability(state, drive)
        while True:
            thresholds = sorted(((lower(i, state), i) for i in range(n) if state & (1 << i)), reverse=True)
            if not thresholds or thresholds[0][0] < 0:
                break
            level, bit = thresholds[0]
            margins.extend([drive - level, level])
            margins.extend(level - other for other,_ in thresholds[1:])
            state ^= 1 << bit
            drive = level
            stability(state, drive)
            down.append(bit)
            down_levels.append(drive)
        stability(state, 0)
        return state, peak, up, down, up_levels, down_levels

    results = []
    for i, start in enumerate(enc):
        short_result = trace(start, short)
        long_result = trace(start, long)
        for j, result in enumerate((short_result, long_result)):
            assert result[0] == enc[table[i][j]], (i, j, result[0])
        prefix = len(short_result[2])
        assert short_result[2] == long_result[2][:prefix]
        assert short_result[4] == long_result[4][:prefix]
        assert long_result[4][prefix:] == [x for x in long_result[4] if x > short]
        for level in long_result[4][prefix:]:
            margins.append(level - short)
        actual = [[short_result[2], short_result[3]], [long_result[2][prefix:], long_result[3]]]
        assert actual == witness['paths'][i], (i, actual)
        results.append((short_result, long_result))
    minimum = min(margins)
    assert minimum > 0
    assert minimum == witness['minimum_integer_slack'], (minimum, witness['minimum_integer_slack'])
    budgets = [tuple(max(len(result[j][k]) for result in results) for k in (2,3)) for j in (0,1)]
    return budgets, minimum


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='*', type=Path)
    chosen = parser.parse_args().paths or sorted(Path(__file__).with_name('witnesses').glob('*.json'))
    assert chosen
    for path in chosen:
        witness = json.loads(path.read_text())
        budgets, margin = replay(witness)
        print(f"{witness['name']:20}  n={witness['n']}  short={budgets[0]}  long={budgets[1]}  minimum slack={margin}")
