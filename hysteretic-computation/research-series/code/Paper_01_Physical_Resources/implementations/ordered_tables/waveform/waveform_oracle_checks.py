

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from waveform_oracle import candidate_paths, encodings, prepare, replay, solve


def encoding_orbits():
    total = 0
    for n in range(1, 4):
        for m in range(1, min(4, (1 << n)+1)):
            def signature(codes):
                return tuple(sorted(sum(((x >> j) & 1) << i for i, x in enumerate(codes))
                                    for j in range(n)))
            expected = {signature(codes)
                        for codes in itertools.permutations(range(1 << n), m)}
            actual = [signature(codes) for codes in encodings(n, m)]
            assert len(actual) == len(set(actual)) and set(actual) == expected
            total += len(actual)
    return total


def path_coverage():
    n, cap = 3, 2
    legs = ((0, 2), (2, -2), (-2, 0))
    sequences = [p for k in range(cap+1) for p in itertools.permutations((1, 2, 4), k)]
    by_endpoints = {}
    for start in range(1 << n):
        for trace in itertools.product(sequences, repeat=len(legs)):
            state = start
            valid = True
            for leg, path in zip(legs, trace):
                rising = leg[0] < leg[1]
                for bit in path:
                    if bool(state & bit) == rising:
                        valid = False
                        break
                    state ^= bit
                if not valid:
                    break
            if valid:
                by_endpoints.setdefault((start, state), set()).add(trace)
    for start, end in itertools.product(range(1 << n), repeat=2):
        exact = list(candidate_paths(start, end, legs, n, cap))
        assert len(exact) == len(set(exact))
        assert set(exact) == by_endpoints.get((start, end), set())
    return sum(map(len, by_endpoints.values()))


def run():
    swap = ([[0, 1, 0]], [[1], [0]])
    cases = [
        ("three-state storage", ([[0, "1/7", -2, 0]], [[0], [1], [2]]),
         {}, "feasible", 2, [2, 0, 0, 0]),
        ("signed autonomous SET/RESET",
         ([[0, "1/3", "-3/7", 0], [0, "-3/7", "1/3", 0]], [[0, 1], [0, 1]]),
         {"flips": 1, "degree": 0, "terms": 0}, "feasible", 1, [1, 1, 0, 0]),
        ("same normalized word with inconsistent outputs",
         ([[0, 1, 2, 0], [0, 2, 0]], [[0, 1], [1, 0]]),
         {}, "incompatible waveforms", None, None),
        ("shared-prefix deterministic contradiction",
         ([[0, 1, 0], [0, 1, 0, -1, 0]], [[0, 0], [0, 1]]),
         {}, "incompatible waveforms", None, None),
        ("swap incompatible with independent switches", swap, {"degree": 0},
         "infeasible within requested caps", None, None),
        ("swap impossible with one flip per measured leg", swap, {"flips": 1},
         "infeasible within requested caps", None, None),
        ("swap impossible on two switches", swap, {"switches": 2, "degree": 1},
         "infeasible within requested caps", None, None),
        ("three-switch swap impossible with two terms", swap,
         {"switches": 3, "degree": 1, "terms": 2},
         "infeasible within requested caps", None, None),
        ("three-switch swap with three terms", swap, {"degree": 1, "terms": 3},
         "feasible", 3, [3, 2, 1, 3]),
        ("intentional incomplete query", swap, {"switches": 3, "max_systems": 0},
         "inconclusive", None, None),
    ]
    results = []
    for label, (waves, table), caps, expected, minimum, resources in cases:
        result = solve(waves, table, **caps)
        assert result["status"] == expected, (label, result)
        if minimum is not None:
            assert result["minimum_switches"] == minimum
            assert result["witness"]["resources"] == resources
        results.append({"case": label, "caps": caps, **result})

    
    
    waves, table = [[0, 2, 0], [0, 2, 1, 0]], [[1, 1], [1, 1]]
    measured, levels, _ = prepare(waves, table)
    assert Fraction(1) in levels
    events, _ = replay(1, [0, 1], measured, table, [Fraction(-1)], [], Fraction(2))
    assert events[0][0] == events[1][0] == [[0, "1"]]

    print(json.dumps({"status": "PASS", "encoding_orbits_checked": encoding_orbits(),
                      "three_leg_traces_checked": path_coverage(),
                      "artificial_subdivision_crossing": "PASS", "queries": results}, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
