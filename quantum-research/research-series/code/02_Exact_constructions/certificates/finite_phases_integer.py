#!/usr/bin/env python3
"""Independent finite replay using integer square roots and exact FLINT matrices."""

import argparse
from collections import Counter
from functools import reduce
from math import comb, gcd, isqrt
from time import monotonic

from flint import fmpz_mat


SCALE = 10**24


def weights(t, g, parity):
    m = 2*t+1
    nodes = list(range(parity, m, 2))
    values = [
        comb(m, i) * comb(m, i+1) * comb(g*(m-i), g) * comb(g*(i+1), g)
        for i in nodes
    ]
    common = reduce(gcd, values)
    return nodes, [w//common for w in values]


def polygon_intervals(values, multiplicities):
    largest = max(values)
    lower = [isqrt(SCALE**2 * w//largest) for w in values]
    lo = [mult*k for mult, k in zip(multiplicities, lower)]
    hi = [mult*(k + (k*k*largest != SCALE**2*w))
          for mult, k, w in zip(multiplicities, lower, values)]
    low_total, high_total = sum(lo), sum(hi)
    possible = all(low_total-lower >= upper for lower, upper in zip(lo, hi))
    if possible:
        return 'closed', 0
    exclusion = max(lower-(high_total-upper) for lower, upper in zip(lo, hi))
    if exclusion > 0:
        return 'open', exclusion
    return 'undecided', 0


def certificate_by_phase_system(t, d, parity, nodes, values):
    if d == 0:
        answer, gap = polygon_intervals(values, [1]*len(values))
        if answer == 'closed':
            return 'ordinary polygon', 0
        if answer == 'open':
            return 'impossible ordinary polygon', gap
        raise AssertionError((t, parity, 'increase square-root precision'))

    if d == 1:
        representatives = [(w, 1 if i == t else 2) for i, w in zip(nodes, values) if i <= t]
        pair_weights, mult = zip(*representatives)
        if polygon_intervals(pair_weights, mult)[0] == 'closed':
            return 'reflection polygon', 0

    V = fmpz_mat([[(i-t)**k for k in range(d+1)] for i in nodes])
    W_times_V = fmpz_mat([
        [w*(i-t)**k for k in range(d+1)] for i, w in zip(nodes, values)
    ])
    G = V.transpose() * W_times_V
    adj, denom = G.inv().numer_denom()
    assert denom > 0
    kernel_rows = V * adj
    leverage_numerators = [
        w * sum(kernel_rows[l, k] * V[l, k] for k in range(d+1))
        for l, w in enumerate(values)
    ]
    if all(2*num < denom for num in leverage_numerators):
        return 'strict coherence', 0

    # Form the full system without the reflection reduction used by the Arb checker.
    K = kernel_rows * V.transpose()
    expanded = fmpz_mat([
        [(denom-leverage_numerators[i])**2 if i == j else values[i]*values[j]*K[i, j]**2
         for j in range(len(values))]
        for i in range(len(values))
    ])
    solution = expanded.solve(fmpz_mat([[denom**2] for _ in values]))
    assert all(solution[j, 0] > 0 for j in range(len(values))), (t, parity)
    assert expanded * solution == fmpz_mat([[denom**2] for _ in values])
    return 'positive diagonal-system solution', 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('first', nargs='?', type=int, default=1)
    parser.add_argument('last', nargs='?', type=int, default=202)
    args = parser.parse_args()
    if not 1 <= args.first <= args.last <= 202:
        parser.error('require 1 <= first <= last <= 202 for the expected finite claims')
    start = monotonic()
    all_methods = Counter()
    for t in range(args.first, args.last+1):
        d, g = t//18, 2*t-t//18
        result = [certificate_by_phase_system(t, d, e, *weights(t, g, e)) for e in (0, 1)]
        if t < 10:
            method, gap = result[t % 2]
            assert method == 'impossible ordinary polygon', (t, result)
            print(f't={t}: central parity excludes the grid, gap lower bound {gap}/{SCALE}', flush=True)
        else:
            assert all(method != 'impossible ordinary polygon' for method, _ in result), (t, result)
            all_methods.update(method for method, _ in result)
    first_good = max(10, args.first)
    if args.last >= first_good:
        print(f'Exact phase-existence certificates for every t={first_good} through {args.last}')
        for method, count in sorted(all_methods.items()):
            print(f'{method}: {count} parity certificates')
    print(f'PASS in {monotonic()-start:.3f} seconds')


if __name__ == '__main__':
    main()
