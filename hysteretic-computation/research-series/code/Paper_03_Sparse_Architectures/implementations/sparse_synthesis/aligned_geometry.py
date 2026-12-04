#!/usr/bin/env python3


from functools import lru_cache
from itertools import permutations
import json
from pathlib import Path


def geometry(n, m, mode):
    short = [(i+1) % m for i in range(m)]
    long = [0]*m if mode == 'reset' else [(i-1) % m for i in range(m)]
    states = tuple(range(1 << n))
    ranks = [bin(s).count('1') for s in states]
    transforms = [[sum(1 << pi[j] for j in range(n) if s & (1 << j)) for s in states]
                  for pi in permutations(range(n))]

    def canonical(codes):
        for transform in transforms:
            image = tuple(transform[s] for s in codes)
            if mode == 'reset':
                if image < codes:
                    return False
            elif any(image[i:] + image[:i] < codes for i in range(m)):
                return False
        return True

    @lru_cache(None)
    def upward_paths(s, t):
        if s & t != s:
            return ()
        changes = [1 << j for j in range(n) if (s ^ t) & (1 << j)]
        paths = []
        for ordered in permutations(changes):
            vertices = [s]
            for bit in ordered:
                vertices.append(vertices[-1] | bit)
            paths.append(tuple(vertices))
        return tuple(paths)

    def next_vertex(vertices):
        return dict(zip(vertices, vertices[1:] + (-1,)))

    def agrees(first, second):
        return all(s not in first or first[s] == t for s,t in second.items())

    allowed = [s for s in states if ranks[s] <= n-1-(mode == 'reverse')]
    for codes in permutations(allowed, m):
        if not canonical(codes):
            continue
        baseline = set(codes)
        options = []
        for i, start in enumerate(codes):
            f, g = codes[short[i]], codes[long[i]]
            union = start | f | g
            row = []
            for high_peak in states:
                if high_peak & union != union or high_peak in baseline:
                    continue
                for up in upward_paths(start, high_peak):
                    if baseline.intersection(up[1:]):
                        continue
                    for split, low_peak in enumerate(up[1:], 1):
                        if low_peak & f != f or (low_peak == high_peak and f != g):
                            continue
                        for down1_up in upward_paths(f, low_peak):
                            if baseline.intersection(down1_up[1:]):
                                continue
                            down1 = down1_up[::-1]
                            arrows1 = next_vertex(down1)
                            for down2_up in upward_paths(g, high_peak):
                                if baseline.intersection(down2_up[1:]):
                                    continue
                                down2 = down2_up[::-1]
                                arrows2 = next_vertex(down2)
                                if agrees(arrows1, arrows2):
                                    row.append((set(up[:split]), next_vertex(up[split:]),
                                                arrows1 | arrows2, (up, split, down1, down2)))
            if not row:
                break
            options.append(row)
        else:
            order = sorted(range(m), key=lambda i: len(options[i]))
            chosen = [None]*m

            def combine(depth, low, high, down, low_peaks):
                if depth == m:
                    yield codes, tuple(chosen)
                    return
                i = order[depth]
                for low_i, high_i, down_i, detail in options[i]:
                    up, split, _, _ = detail
                    low_peak = up[split]
                    if low_i & low or low_i & high.keys() or low & high_i.keys():
                        continue
                    if low_peak in low_peaks or (mode == 'reverse' and high.keys() & high_i.keys()):
                        continue
                    if not agrees(high, high_i) or not agrees(down, down_i):
                        continue
                    chosen[i] = detail
                    yield from combine(depth+1, low | low_i, high | high_i, down | down_i,
                                       low_peaks | {low_peak})

            yield from combine(0, set(), {}, {}, set())


def inequalities(n, codes, traces):
    d = n*n+3
    zero = (0,)*d

    def unit(i):
        return tuple(int(i == j) for j in range(d))

    span, low, high = (unit(i) for i in range(n*n, d))

    def minus(a, b):
        return tuple(x-y for x,y in zip(a,b))

    @lru_cache(None)
    def threshold(bit, vertex, rising):
        row = list(span if rising else zero)
        row[n*bit] = 1
        others = [j for j in range(n) if j != bit]
        for i,j in enumerate(others, 1):
            row[n*bit+i] = int(bool(vertex & (1 << j)))
        return tuple(row)

    rows = [span, low, minus(high, low)]

    def stable(vertex, drive):
        for i in range(n):
            if vertex & (1 << i):
                rows.append(minus(drive, threshold(i, vertex, False)))
            else:
                rows.append(minus(threshold(i, vertex, True), drive))

    for code, (up, split, down1, down2) in zip(codes, traces):
        stable(code, zero)
        for first, last, peak, descending in ((0, split, low, down1), (split, len(up)-1, high, down2)):
            previous = zero if not first else low
            for a,b in zip(up[first:last], up[first+1:last+1]):
                bit = (a^b).bit_length()-1
                field = threshold(bit, a, True)
                rows.extend((minus(field, previous), minus(peak, field)))
                rows.extend(minus(threshold(j, a, True), field) for j in range(n)
                            if j != bit and not a & (1 << j))
                stable(b, field)
                previous = field
            stable(up[last], peak)
            previous = peak
            for a,b in zip(descending, descending[1:]):
                bit = (a^b).bit_length()-1
                field = threshold(bit, a, False)
                rows.extend((minus(previous, field), field))
                rows.extend(minus(field, threshold(j, a, False)) for j in range(n)
                            if j != bit and a & (1 << j))
                stable(b, field)
                previous = field
            stable(descending[-1], zero)
    return rows


def verify():
    for m in (4, 5):
        count = sum(1 for _ in geometry(4, m, 'reverse'))
        assert count == 0
        print(f'four-switch reverse on {m} codes: {count} compatible strict traces')
    certificates = json.loads(Path(__file__).with_name('reset6_n4_certificates.json').read_text())
    traces = iter(geometry(4, 6, 'reset'))
    for certificate in certificates:
        codes, paths = next(traces)
        assert [list(codes), json.loads(json.dumps(paths))] == certificate['trace']
        rows = inequalities(4, codes, paths)
        terms = certificate['terms']
        assert terms and all(type(i) is int and type(w) is int and 0 <= i < len(rows) and w > 0
                             for i,w in terms)
        assert all(sum(rows[i][j]*w for i,w in terms) == 0 for j in range(19))
    assert next(traces, None) is None
    assert len(certificates) == 120
    print(f'four-switch reset on six codes: all {len(certificates)} compatible strict traces have integer contradictions')


if __name__ == '__main__':
    verify()
