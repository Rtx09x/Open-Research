


import argparse
import itertools
import json
import math
from fractions import Fraction
from functools import reduce
from pathlib import Path

from order_search import ZERO, bits, components, find, simulate, validate_table


def primitive(row):
    divisor = reduce(math.gcd, row, 0)
    return tuple(x // divisor for x in row) if divisor else tuple(row)


def homogeneous_witness(rows, dimension):
    current = {primitive(row) for row in rows}
    remaining = list(range(dimension))
    history = []
    while current:
        zero = (0,) * len(remaining)
        if zero in current or any(tuple(-x for x in row) in current for row in current):
            return None

        def elimination_cost(j):
            positive = sum(row[j] > 0 for row in current)
            negative = sum(row[j] < 0 for row in current)
            return positive * negative + len(current) - positive - negative

        j = min(range(len(remaining)), key=elimination_cost)
        rising = [row for row in current if row[j] > 0]
        falling = [row for row in current if row[j] < 0]
        next_rows = {row[:j] + row[j+1:] for row in current if row[j] == 0}
        for low in rising:
            for high in falling:
                combined = tuple(low[j] * b - high[j] * a for a, b in zip(low, high))
                next_rows.add(primitive(combined[:j] + combined[j+1:]))
        history.append((remaining.copy(), j, rising, falling))
        remaining.pop(j)
        current = next_rows

    values = [Fraction(0)] * dimension
    for coordinates, j, rising, falling in reversed(history):
        def crossing(row):
            other = sum(a * values[k] for a, k in zip(row, coordinates))
            return -other / row[j]

        lower = max(map(crossing, rising), default=None)
        upper = min(map(crossing, falling), default=None)
        if lower is None and upper is None:
            value = Fraction(0)
        elif lower is not None and upper is not None:
            assert lower < upper
            value = (lower + upper) / 2
        elif lower is not None:
            value = lower + 1
        else:
            value = upper - 1
        values[coordinates[j]] = value
    denominator = math.lcm(*(v.denominator for v in values)) if values else 1
    integer = [int(v * denominator) for v in values]
    assert all(sum(a*b for a, b in zip(row, integer)) > 0 for row in rows)
    return integer


def monomials(n, degree):
    for j in range(n):
        others = [k for k in range(n) if k != j]
        for size in range(1, min(degree, n-1) + 1):
            for subset in itertools.combinations(others, size):
                yield j, sum(1 << k for k in subset)


def realize_support(n, table, encoding, paths, comparisons, support, strict, flips):
    q = len(table[0])
    size = n + len(support) + q
    symbols = {}
    def vector(symbol):
        if symbol in symbols:
            return symbols[symbol]
        row = [0] * size
        if symbol >= 0:
            state, bit = divmod(symbol, n)
            row[bit] = 1
            for i, (target, mask) in enumerate(support):
                if target == bit and state & mask == mask:
                    row[n+i] = 1
        elif symbol != ZERO:
            row[n + len(support) + (-2-symbol)] = 1
        symbols[symbol] = row
        return row
    rows = [tuple(b-a for a, b in zip(vector(low), vector(high)))
            for low, high in comparisons]
    solution = homogeneous_witness(rows, size)
    if solution is None:
        return None
    terms = [(j, mask, value) for (j, mask), value in zip(support, solution[n:])
             if value]
    peaks = solution[n+len(support):]
    lows = []
    for state in range(1 << n):
        for j in bits(((1 << n)-1) ^ state):
            level = solution[j] + sum(a for target, mask, a in terms
                                      if target == j and state & mask == mask)
            lows.append((state, j, level))
    span = 3 * max([abs(p) for p in peaks] + [abs(v) for _, _, v in lows]) + 2
    activity = max(max(len(up), len(down)) for row in paths for up, down in row)
    result = dict(n=n, rises=flips, falls=flips, strict=strict, common_span=True,
                  table=table, encoding=list(encoding), traces=paths,
                  biases=solution[:n], interactions=terms, span=span,
                  heights=[span+p for p in peaks],
                  thresholds=[[state, j, v, v+span] for state, j, v in lows],
                  resources=[n, activity, max((s.bit_count() for _, s, _ in terms),
                                               default=0), len(terms)])
    assert simulate(result)
    return result


def find_with_budgets(n, table, flips, degree, term_cap, strict=True, parents=None):
    if min(n, flips, degree) < 0 or term_cap is not None and term_cap < 0:
        raise ValueError("resource caps must be nonnegative")
    allowed = tuple(monomials(n, degree))
    def supports():
        if parents is None or parents >= n-1 or degree == 0 or term_cap == 0:
            size = len(allowed) if term_cap is None else min(term_cap, len(allowed))
            yield from itertools.combinations(allowed, size)
            return
        choices = []
        for target in range(n):
            other = [k for k in range(n) if k != target]
            choices.append([sum(1 << k for k in group)
                            for group in itertools.combinations(other, parents)])
        for family in itertools.product(*choices):
            pool = [term for term in allowed if term[1] & family[term[0]] == term[1]]
            size = len(pool) if term_cap is None else min(term_cap, len(pool))
            yield from itertools.combinations(pool, size)

    def accept(encoding, paths, comparisons):
        
        for support in supports():
            witness = realize_support(n, table, encoding, paths, comparisons,
                                      support, strict, flips)
            if witness is not None:
                return witness
        return None
    return find(n, table, flips, flips, strict, True, candidate=accept)


def dimension_bound(table, flips=None, degree=None, term_cap=None, parents=None):
    m, q = len(table), len(table[0])
    if m == 1:
        return 0
    if parents is None:
        devices = m*(q+2)
        compiler_activity, compiler_terms = 2*q+1, devices*(devices-1)
    elif parents >= 3:
        devices = 6*m + 2*m*q + 3*q
        compiler_activity, compiler_terms = devices, 3*devices
    else:
        devices = compiler_activity = compiler_terms = None
    c = components(table)
    frozen = 2 * ((1 << c)-2)
    candidates = []
    if devices is not None:
        candidates.append(dimension_bound_for_full_frontier(table, parents))
    if flips is not None:
        candidates.append(m*(q+1)*flips + frozen)
    if term_cap is not None:
        candidates.append((m+1)*term_cap + m-1)
        if degree is not None:
            candidates.append((degree+1)*term_cap + m-1)
    if degree == 0 or parents == 0:
        candidates.append(m-1)
    if (devices is not None and (flips is None or flips >= compiler_activity)
            and (term_cap is None or term_cap >= compiler_terms)
            and (degree is None or degree >= 1)):
        candidates.append(devices)
    if flips is None and degree is None and term_cap is None and parents is None:
        candidates.append(2*(m-1).bit_length()+q+1)
    return min(candidates, default=None)


def solve(table, switches=None, flips=None, degree=None, term_cap=None, strict=True, parents=None):
    validate_table(table)
    if any(value is not None and value < 0 for value in (switches, flips, degree, term_cap, parents)):
        raise ValueError("resource caps must be nonnegative")
    limit = dimension_bound(table, flips, degree, term_cap, parents)
    if switches is not None:
        limit = switches if limit is None else min(limit, switches)
    if limit is None:
        raise ValueError("For a parent cap of 1 or 2, supply a switch, flip or term cap.")
    for n in range((len(table)-1).bit_length(), limit+1):
        w = find_with_budgets(n, table, n if flips is None else min(n, flips),
                              max(0, n-1) if degree is None else degree, term_cap, strict, parents)
        if w is not None:
            return dict(status="feasible", minimum_switches=n, witness=w)
    return dict(status="infeasible within requested caps", searched_through=limit)


def dominates(a, b):
    return all(x <= y for x, y in zip(a, b))


def frontier(table, switches=None, strict=True, parents=None):
    validate_table(table)
    if switches is not None and switches < 0:
        raise ValueError("switch cap must be nonnegative")
    if parents is not None and parents < 0:
        raise ValueError("parent cap must be nonnegative")
    bound = dimension_bound_for_full_frontier(table, parents)
    if bound is None and switches is None:
        raise ValueError("For a parent cap of 1 or 2 a frontier search needs a switch cap.")
    limit = switches if bound is None else bound if switches is None else min(bound, switches)
    points = {}
    for n in range((len(table)-1).bit_length(), limit+1):
        for flips in range(n+1):
            for degree in range(max(0, n-1 if parents is None else min(parents,n-1))+1):
                possible = sum(1 for _ in monomials(n, degree))
                best = min([possible+1] + [h for k, b, d, h in points
                                           if k <= n and b <= flips and d <= degree])
                
                
                lo, hi = 0, best-1
                witness = None
                while lo <= hi:
                    mid = (lo+hi) // 2
                    w = find_with_budgets(n, table, flips, degree, mid, strict, parents)
                    if w is None:
                        lo = mid+1
                    else:
                        witness = w
                        hi = w["resources"][3]-1
                if witness is not None:
                    key = tuple(witness["resources"])
                    if not any(dominates(k, key) for k in points):
                        points = {k:v for k, v in points.items() if not dominates(key, k)}
                        points[key] = witness
    return dict(complete=limit == bound, searched_through=limit,
                resources=[list(k) for k in sorted(points)],
                witnesses=[points[k] for k in sorted(points)])


def dimension_bound_for_full_frontier(table, parents=None):
    m, q = len(table), len(table[0])
    if m == 1:
        return 0
    if parents == 0:
        return m-1
    if parents is not None and parents < 3:
        return None
    if parents is None:
        n0 = m * (q+2)
        b0, h0 = 2*q+1, n0*(n0-1)
    else:
        n0 = 6*m + 2*m*q + 3*q
        b0, h0 = n0, 3*n0
    return max(n0, (m+1)*h0 + m-1,
               m*(q+1)*b0 + 2*((1 << components(table))-2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", help="JSON logical-output rows by source")
    parser.add_argument("--switches", type=int)
    parser.add_argument("--flips", type=int)
    parser.add_argument("--degree", type=int)
    parser.add_argument("--parents", type=int, help="maximum distinct inputs per switch")
    parser.add_argument("--terms", type=int)
    parser.add_argument("--allow-aligned-avalanches", action="store_true")
    parser.add_argument("--frontier", action="store_true")
    parser.add_argument("--out", type=Path, help="write result including integer witnesses")
    args = parser.parse_args()
    table = json.loads(args.table)
    strict = not args.allow_aligned_avalanches
    if args.frontier:
        if any(v is not None for v in (args.flips, args.degree, args.terms)):
            parser.error("--frontier accepts only the optional switch cap")
        result = frontier(table, args.switches, strict, args.parents)
    else:
        result = solve(table, args.switches, args.flips, args.degree, args.terms, strict, args.parents)
    if args.out:
        args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k:v for k, v in result.items() if k not in ("witness", "witnesses")}))
