

from fractions import Fraction as F
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from robust_inputs import pairwise_witness, solve
from waveform_oracle import prepare, replay


def verify_wave(waves, table, n, encodings, biases, terms, span):
    measured, _, _ = prepare(waves, table)
    traces, budget = replay(n, encodings, measured, table, biases, terms, span)
    return traces, budget


def replay_at_vertices(fixture, witness):
    intervals, templates, table = fixture
    accepted = 0
    profiles = [lambda i, j: 0, lambda i, j: 1,
                lambda i, j: i % 2, lambda i, j: 1-i % 2,
                lambda i, j: j % 2, lambda i, j: 1-j % 2]
    for profile in profiles:
        waves = [[intervals[i][profile(i, j)] for j, i in enumerate(word)] for word in templates]
        traces, budget = verify_wave(
            waves, table, witness["n"], witness["encoding"],
            list(map(F, witness["biases"])),
            [(j, mask, F(value)) for j, mask, value in witness["terms"]], F(witness["span"]),
        )
        assert budget == witness["resources"][1]
        if accepted == 0:
            reference = traces
        else:
            
            condensed = [tuple(tuple(v) for group in trace for v in group) for trace in traces]
            ref = [tuple(tuple(v) for group in trace for v in group) for trace in reference]
            assert condensed == ref
        accepted += 1
    return accepted


def run():
    reset = ([[0, 0], [1, 2]], [[0, 1, 1, 0]], [[1], [1]])
    reset_result = solve(*reset, flips=1, degree=0, terms=0)
    assert reset_result["minimum_switches"] == 1
    assert F(reset_result["robust_margin"]) > 0
    reset_vertices = replay_at_vertices(reset, reset_result["witness"])

    intervals = [[-3, -3], [-2, -2], [-1, -1], [0, 0], [1, 5], [6, 6]]
    templates = [[3, i, 3] for i in (4, 5, 2, 1, 0)]
    table = [[i | 1, 3, i, i & 1, 0] for i in range(4)]
    separated = intervals, templates, table
    forbidden = solve(*separated, switches=2, degree=1)
    assert forbidden["status"] == "infeasible within requested caps"

    def waves(h):
        return [[0, p, 0] for p in (h, 6, -1, -2, -3)]

    pointwise = []
    for h in (F(1), F(3), F(5)):
        _, activity = verify_wave(waves(h), table, 2, [0, 2, 1, 3],
                                  [F(-3, 2), F(-5, 2)], [], h+2)
        assert activity == 2
        pointwise.append({"amplitude": str(h), "switches": 2, "span": str(h+2)})

    compact = {
        "n": 3, "encoding": [1, 2, 5, 6], "span": "7",
        "biases": ["-35/4", "-5/2", "-3/2"],
        "terms": [[0, 2, "181/20"], [1, 1, "-39/10"]],
        "resources": [3, 2, 1, 2],
    }
    compact_vertices = replay_at_vertices(separated, compact)

    touching = [[-3, -3], [-2, -2], [-1, -1], [0, 0], [2, 4], [6, 6]]
    interior = [[-3, -3], [-2, -2], [-1, -1], [0, 0], ["21/10", "39/10"], [6, 6]]
    assert solve(touching, templates, table, switches=2)["status"] == "infeasible within requested caps"
    assert solve(interior, templates, table, switches=2)["minimum_switches"] == 2

    signed = (
        [[-100, -10], ["-3/200", "-1/100"], [0, 0], ["1/5000", "9/100"], [2, 1000]],
        [[2, 4, 1, 3, 3, 0, 4, 2], [2, 0, 3, 1, 4, 2]],
        [[1, 0], [1, 1]],
    )
    guarded = pairwise_witness(*signed)
    signed_vertices = replay_at_vertices(signed, guarded)

    print(json.dumps({
        "status": "PASS",
        "one_switch_reset": {"margin": reset_result["robust_margin"], "replays": reset_vertices},
        "precision_gap": {
            "pointwise_samples": pointwise, "two_switch_common_device": forbidden,
            "three_switch_uniform_replays": compact_vertices, "uniform_witness": compact,
            "symmetric_radius_supremum_for_two_switches": "1",
        },
        "signed_guarded_pairwise": {"resources": guarded["resources"],
                                   "margin": guarded["robust_margin"], "replays": signed_vertices},
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
