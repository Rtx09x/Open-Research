#!/usr/bin/env python3
"""Certify finite phase feasibility using outward-rounded Arb arithmetic."""

import argparse
import json
from math import comb, prod
from pathlib import Path

from flint import arb, arb_mat, ctx


def raw_weights(t, g):
    m, n = 2*t+1, (2*t+1)*g
    first_half = []
    for i in range(t+1):
        w = g*i
        ladder = prod(range(n-w-g+1, n-w+1)) * prod(range(w+1, w+g+1))
        first_half.append(comb(m, i)*comb(m, i+1)*ladder)
    return first_half + first_half[-2::-1]


def polygon(weights, multiplicities):
    sides = [weight.sqrt()*size for weight, size in zip(weights, multiplicities)]
    total = sum(sides)
    margins = [total - 2*side for side in sides]
    return all(margin > 0 for margin in margins), min(float(margin.mid()) for margin in margins)


def kernel(weights, nodes, d, t):
    """Enclose the polynomial evaluation kernel without square-root weights."""
    xs = [arb(i-t)/t for i in nodes]
    samples = [[x**k for k in range(d+1)] for x in xs]
    V = arb_mat(samples)
    G = arb_mat([
        [sum(weight * row[a] * row[b] for weight, row in zip(weights, samples))
         for b in range(d+1)]
        for a in range(d+1)
    ])
    K = V * G.solve(V.transpose())
    return K


def diagonal_system(weights, nodes, K):
    """Solve (Q entrywise-squared) lambda = 1 on reflection-symmetric vectors."""
    count = len(nodes)
    representatives = range((count+1)//2)
    nvars = len(representatives)
    mirror = lambda j: count-1-j

    def coeff(i, j):
        if i == j:
            return (1-weights[i]*K[i, i])**2
        return weights[i]*weights[j]*K[i, j]**2

    matrix = []
    for i in representatives:
        row = []
        for j in representatives:
            value = coeff(i, j)
            if mirror(j) != j:
                value += coeff(i, mirror(j))
            row.append(value)
        matrix.append(row)
    solution = arb_mat(matrix).solve(arb_mat([[1] for _ in range(nvars)]))
    values = [solution[j, 0] for j in range(nvars)]
    return values


def certify_parity(t, d, parity, integer_weights):
    nodes = list(range(parity, 2*t+1, 2))
    norm = arb(integer_weights[t])
    weights = [arb(integer_weights[i])/norm for i in nodes]
    if d == 0:
        passed, margin = polygon(weights, [1]*len(nodes))
        if passed:
            return dict(method='ordinary polygon', margin=margin)
    elif d == 1:
        representatives = [(w, 1 if i == t else 2) for i, w in zip(nodes, weights) if i <= t]
        pair_weights, multiplicities = zip(*representatives)
        passed, margin = polygon(pair_weights, multiplicities)
        if passed:
            return dict(method='reflection polygon', margin=margin)

    K = kernel(weights, nodes, d, t)
    diagonal = [weights[i]*K[i, i] for i in range(len(nodes))]
    upper_leverage = max(float(value.upper()) for value in diagonal)
    if all(value < arb('0.5') for value in diagonal):
        return dict(method='strict coherence', max_leverage=upper_leverage)

    values = diagonal_system(weights, nodes, K)
    minimum = min(float(value.mid()) for value in values)
    if all(value > 0 for value in values):
        return dict(method='positive diagonal-system solution', min_lambda=minimum,
                    max_leverage=upper_leverage)
    return dict(method='inconclusive', min_lambda=minimum, max_leverage=upper_leverage,
                certified_negative=any(value < 0 for value in values))


def certify(t):
    d = t//18
    g = 2*t-d
    integer_weights = raw_weights(t, g)
    output = []
    for parity in (0, 1):
        for precision in (128, 256, 512):
            ctx.prec = precision
            try:
                result = certify_parity(t, d, parity, integer_weights)
            except ZeroDivisionError:
                result = dict(method='inconclusive', failed_solve=True)
            if result['method'] != 'inconclusive' or result.get('certified_negative', False):
                break
        result['precision'] = precision
        output.append(result)
    return dict(t=t, d=d, g=g, n=(2*t+1)*g, parities=output,
                passed=all(entry['method'] != 'inconclusive' for entry in output))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('first', nargs='?', type=int, default=10)
    parser.add_argument('last', nargs='?', type=int, default=150)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if not 1 <= args.first <= args.last:
        parser.error('require 1 <= first <= last')
    results = []
    for t in range(args.first, args.last+1):
        row = certify(t)
        results.append(row)
        if not row['passed']:
            print('inconclusive', json.dumps(row, sort_keys=True), flush=True)
    print('Certified t:', [row['t'] for row in results if row['passed']])
    print('Inconclusive t:', [row['t'] for row in results if not row['passed']])
    if args.output:
        args.output.write_text(json.dumps(results, indent=2)+'\n')


if __name__ == '__main__':
    main()
