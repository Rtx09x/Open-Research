#!/usr/bin/env python3


from copy import deepcopy
from fractions import Fraction
from itertools import product
from time import perf_counter

from independent_cover import minimum
from verify_cover import verify_certificate
from autonomous_rule_checks import brute_numeric, count_embeddings, span_samples


def check(table, waves, expected):
    problem = {"table": table, "waveforms": waves}
    result = minimum(problem)
    receipt = verify_certificate(problem, result)
    assert receipt["minimum_switches"] == expected
    return problem, result, receipt


def numeric_control():
    tested = 0
    for measured, m in (([[0, 2, -1, 0], [0, -1, 2, 0]], 2),
                        ([[0, 1, -2, 1, 0]], 3),
                        ([[0, -1, 2, -1, 0], [0, 1, -2, 2, 0]], 3)):
        waves = [tuple(map(Fraction, wave)) for wave in measured]
        feasible = {}
        for n in range(m):
            for span in span_samples(waves):
                for table in brute_numeric(waves, m, span, n):
                    feasible.setdefault(table, n)
        q = len(waves)
        for flat in product(range(m), repeat=m*q):
            table = tuple(tuple(flat[i*q:(i+1)*q]) for i in range(m))
            check([list(row) for row in table], measured, feasible.get(table))
            tested += 1
    return tested


def certificate_control():
    table = [[0, 0], [0, 0], [2, 0], [3, 0]]
    waves = [[0, 1, 0], [0, 2, 0]]
    problem, result, replay = check(table, waves, 3)
    assert replay["branch_nodes"] > 0
    changed = deepcopy(result)
    branch = next(sample for sample in changed["certificate"]["samples"] if "nodes" in sample)
    branch["nodes"].pop()
    try:
        verify_certificate(problem, changed)
    except ValueError as exc:
        assert "branch lacks" in str(exc)
    else:
        raise RuntimeError("verifier accepted an incomplete lower-bound proof")

    
    
    _, result, _ = check([[1, 0], [1, 0], [3, 2], [3, 2]], [[0, 1, 0], [0, -1, 0]], None)
    assert all("missing_pair" in sample for sample in result["certificate"]["samples"])

    check([[0]], [[0, 0, 0]], 0)
    check([[0]] * 64, [[0, 1, 0]], 6)


def benchmark():
    m = 6
    waves = [[0, 1, 0]]
    table = [[0]] * m
    start = perf_counter()
    check(table, waves, 3)
    optimized = perf_counter() - start
    rational_waves = [tuple(map(Fraction, wave)) for wave in waves]
    start = perf_counter()
    old = next(n for n in range((m-1).bit_length(), m)
               if any(count_embeddings(rational_waves, table, span, n)
                      for span in span_samples(rational_waves)))
    baseline = perf_counter() - start
    assert old == 3
    print(f"Six-state reset, cover and verification {optimized:.6f} s; "
          f"Möbius count at first feasible width {baseline:.6f} s.")


if __name__ == "__main__":
    certificate_control()
    print(f"Exact numeric agreement on {numeric_control()} waveform/table instances.")
    benchmark()
