#!/usr/bin/env python3


import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from waveform_oracle import (
    Incompatible, StrictOrder, candidate_traces, dimension_ceiling, encodings,
    fit_support, make_witness, monomials, prepare, support_order_impossible,
    trace_constraints,
)
from pair_clock import compile_machine


def normalize(intervals, templates, table):
    if any(len(pair) != 2 or any(type(value) not in (int, str, Fraction) for value in pair)
           for pair in intervals):
        raise ValueError("each interval needs two exact rational endpoints")
    intervals = [tuple(map(Fraction, pair)) for pair in intervals]
    if ((Fraction(0), Fraction(0)) not in intervals or
            any(lo > hi for lo, hi in intervals) or
            any(first[1] >= second[0] for first, second in zip(intervals, intervals[1:]))):
        raise ValueError("intervals must be ordered and disjoint, with the singleton baseline [0,0]")
    if any(type(label) is not int or not 0 <= label < len(intervals)
           for word in templates for label in word):
        raise ValueError("template entries must be zero-based interval indices")
    representatives = [(lo+hi)/2 for lo, hi in intervals]
    words = [[representatives[i] for i in word] for word in templates]
    bounds = dict(zip(representatives, intervals))
    measured, levels, vertices, quotient_data = prepare(words, table, with_quotient=True)
    return intervals, bounds, measured, levels, vertices, quotient_data


def robust_constraints(comparisons, bounds):
    return {(bounds[a][1] if isinstance(a, Fraction) else a,
             bounds[b][0] if isinstance(b, Fraction) else b)
            for a, b in comparisons}


def robust_margin(n, comparisons, biases, terms, span):
    terms_by_bit = [[] for _ in range(n)]
    for target, mask, value in terms:
        terms_by_bit[target].append((mask, value))

    @lru_cache(maxsize=None)
    def evaluate(symbol):
        if isinstance(symbol, Fraction):
            return symbol
        context, bit, upper = symbol
        return biases[bit]+span*upper+sum(value for mask, value in terms_by_bit[bit]
                                         if context & mask == mask)

    result = min((evaluate(large)-evaluate(small) for small, large in comparisons), default=span)
    assert result > 0
    return result


def pairwise_witness(intervals, templates, table):
    _, bounds, measured, levels, vertices, graph = normalize(intervals, templates, table)
    layers, roots, transitions, _, _ = graph
    groups = [[v for v, k in enumerate(layers) if k == j] for j in range(len(levels))]
    local = {v: i for group in groups for i, v in enumerate(group)}
    sizes = list(map(len, groups))
    starts = [sum(sizes[:i]) for i in range(len(sizes))]
    bands = len(levels)-1
    upward, downward = [], []
    for k in range(bands):
        ascent, descent = (k, k+1), (k+1, k)
        upward.append([local[transitions[v, ascent]] if (v, ascent) in transitions else 0
                       for v in groups[k]])
        downward.append([local[transitions[v, descent]] if (v, descent) in transitions else 0
                         for v in groups[k+1]])
    unit_span, reference, wires, codes = compile_machine(range(len(levels)), sizes, upward, downward)
    collars = [bounds[h] for h in levels]
    gaps = [(a[1], b[0]) for a, b in zip(collars, collars[1:])]
    widths = [right-left for left, right in gaps]
    scale = min(widths, default=Fraction(1))
    original_eps = Fraction(1, 5000*(vertices+1))
    pilot = [Fraction(0)]
    for lo, hi in gaps:
        pilot.append(lo+hi-pilot[-1])
    field_bound = max(abs(h) for collar in collars for h in collar)
    span = 10*(1+field_bound+max(map(abs, pilot)))
    biases = [Fraction(0)]*len(reference)
    terms = []

    def wire(row, bit, coefficient):
        if coefficient:
            terms.append((row, 1 << bit, coefficient))

    for i in range(vertices):
        biases[i] = pilot[0]-span/2+scale*(reference[i]-unit_span/2)
        for j, value in wires[i].items():
            if j < vertices:
                wire(i, j, scale*value)
                continue
            band, in_band = divmod(j-vertices, 10)
            slot, partner = divmod(in_band, 2)
            if slot == 0:
                wire(i, j, (pilot[band+1]-pilot[band])/2)
                continue
            sign = -1 if partner else 1
            correction = (Fraction(0) if slot != 3 or band == 0 else
                          -original_eps*upward[band-1].count(i-starts[band]))
            centered = sign*value+unit_span/2-correction
            wire(i, j, sign*(-span/2+widths[band]*centered+scale*correction))

    for k, (start, end) in enumerate(gaps):
        def at(relative):
            return start+(end-start)*(relative-k)

        for slot in range(5):
            r = vertices+10*k+2*slot
            s = r+1
            u1 = at(reference[r])
            u2 = at(reference[s]+wires[s][r])
            d1 = at(reference[r]+wires[r][s]-unit_span)
            d2 = at(reference[s]-unit_span)
            biases[r], biases[s] = u1-span, d2
            wire(r, s, d1+span-u1)
            wire(s, r, u2-d2-span)

    n = len(biases)
    encoding = [sum(1 << j for j in codes[layers[r]][local[r]]) for r in roots]
    witness = make_witness(n, encoding, measured, table, biases, terms, span)
    nominal = set()
    for index, trace in enumerate(witness["traces"]):
        source, command = divmod(index, len(measured))
        paths = [tuple(1 << j for j, _ in leg) for leg in trace]
        rows, _ = trace_constraints(encoding[source], measured[command], paths, n)
        nominal.update(rows)
    comparisons = robust_constraints(nominal, bounds)
    witness["robust_margin"] = str(robust_margin(n, comparisons, biases, terms, span))
    assert n == vertices+10*bands
    return witness


def solve(intervals, templates, table, switches=None, flips=None, degree=None, terms=None,
          max_systems=None):
    caps = (switches, flips, degree, terms, max_systems)
    if any(x is not None and (type(x) is not int or x < 0) for x in caps):
        raise ValueError("budget caps must be nonnegative integers")
    try:
        intervals, bounds, measured, levels, vertices, _ = normalize(intervals, templates, table)
    except Incompatible as error:
        return {"status": "incompatible waveforms", "reason": str(error)}
    m = len(table)
    minimum_storage = (m-1).bit_length()
    ceiling, sources = dimension_ceiling(m, sum(map(len, measured)), vertices, len(levels)-1,
                                         table, switches, flips, degree, terms)
    report = {"quotient_vertices": vertices, "dimension_ceiling": ceiling,
              "ceiling_sources": sources, "candidate_supports": 0, "exact_eliminations": 0}
    if ceiling >= minimum_storage and all(i == target for i, row in enumerate(table) for target in row):
        span = intervals[-1][1]-intervals[0][0]+2
        witness = make_witness(minimum_storage, tuple(range(m)), measured, table,
                               [intervals[0][0]-1]*minimum_storage, [], span)
        return dict(report, status="feasible", minimum_switches=minimum_storage,
                    robust_margin="1", witness=witness)

    endpoints = sorted({end for interval in intervals for end in interval})
    scale = math.lcm(*(end.denominator for end in endpoints))
    for n in range(minimum_storage, ceiling+1):
        activity = n if flips is None else min(n, flips)
        order = max(0, n-1) if degree is None else degree
        pool = tuple(monomials(n, 0 if terms == 0 else order))
        term_count = len(pool) if terms is None else min(terms, len(pool))
        orderer, stats = StrictOrder(levels), Counter()
        
        
        full = m == 1 << n
        retained = [tuple(not full or not (a > b >= 0 or a < b <= 0) for a, b in legs)
                    for legs in measured]
        routed = [tuple(leg for leg, keep in zip(legs, use) if keep)
                  for legs, use in zip(measured, retained)]

        @lru_cache(maxsize=512)
        def cached_constraints(start, command, path):
            return trace_constraints(start, routed[command], path, n)

        for encoding in encodings(n, m):
            for paths, nominal in candidate_traces(encoding, routed, table, n, activity,
                                                     orderer, stats, cached_constraints):
                if full:
                    complete = []
                    nominal = set(nominal)
                    for i, path in enumerate(paths):
                        source, command = divmod(i, len(measured))
                        route = iter(path)
                        actual = tuple(next(route) if keep else () for keep in retained[command])
                        rows, _ = trace_constraints(encoding[source], measured[command], actual, n)
                        nominal.update(rows)
                        complete.append(actual)
                    paths = tuple(complete)
                comparisons = robust_constraints(nominal, bounds)
                for support in combinations(pool, term_count):
                    if max_systems is not None and report["candidate_supports"] >= max_systems:
                        return dict(report, status="inconclusive", stopped_at_switches=n)
                    report["candidate_supports"] += 1
                    if support_order_impossible(comparisons, support, n, endpoints):
                        continue
                    report["exact_eliminations"] += 1
                    solution = fit_support(n, comparisons, support, scale)
                    if solution is None:
                        continue
                    coefficients = [(j, mask, value) for (j, mask), value in zip(support, solution[n:-1])
                                    if value]
                    biases, span = solution[:n], solution[-1]
                    witness = make_witness(n, encoding, measured, table, biases, coefficients, span, paths)
                    margin = robust_margin(n, comparisons, biases, coefficients, span)
                    assert witness["resources"][1] <= activity
                    return dict(report, status="feasible", minimum_switches=n,
                                robust_margin=str(margin), witness=witness)
    return dict(report, status="infeasible within requested caps", searched_through=ceiling)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON intervals, waveform label words, and logical table")
    parser.add_argument("--switches", type=int)
    parser.add_argument("--flips", type=int)
    parser.add_argument("--degree", type=int)
    parser.add_argument("--terms", type=int)
    parser.add_argument("--max-systems", type=int, help="optional incomplete candidate limit")
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    result = solve(data["intervals"], data["waveforms"], data["table"],
                   args.switches, args.flips, args.degree, args.terms, args.max_systems)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
