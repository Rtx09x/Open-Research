#!/usr/bin/env python3


import json
from copy import deepcopy
from pathlib import Path

from check_waveform_witness import Rejected, verify


HERE = Path(__file__).resolve().parent


def require(condition, description):
    if not condition:
        raise RuntimeError(description)


def rejects(problem, witness, reason, **caps):
    try:
        verify(problem, witness, **caps)
    except Rejected as exc:
        require(reason in str(exc), f"expected {reason!r}, received {str(exc)!r}")
    else:
        raise RuntimeError(f"invalid input accepted ({reason})")


def run():
    problem = json.loads((HERE / "oracle_example_swap.json").read_text())
    result = json.loads((HERE / "oracle_example_swap_witness.json").read_text())
    raw = result["witness"]
    receipt = json.loads((HERE / "oracle_example_swap_verification.json").read_text())
    report = verify(problem, result, switches=3, flips=2, degree=1, terms=3)
    require(report == receipt, "interacting example differs from the saved receipt")
    without_metadata = {key: value for key, value in raw.items()
                        if key not in ("resources", "traces")}
    report = verify(problem, without_metadata)
    require(report["events_replayed"] == 6 and not report["recorded_traces_checked"],
            "bare witness should replay with no recorded trace")

    signed = {"waveforms": [[0, 0, "1/3", "1/3", "-3/7", 0], [0, "-3/7", "1/3", 0]],
              "table": [[0, 1], [0, 1]]}
    relay = {"n": 1, "encoding": [0, 1], "span": "0.5", "biases": ["-1/4"], "terms": []}
    report = verify(signed, relay, flips=1, terms=0)
    require(report["events_replayed"] == 6 and report["measured_legs_replayed"] == 12,
            "signed commands or repeated levels were replayed incorrectly")
    report = verify({"waveforms": [[0, -2, 0]], "table": [[0]]},
                    {"n": 0, "encoding": [0], "span": 1, "biases": [], "terms": []})
    require(report["events_replayed"] == 0 and report["minimum_strict_margin"] is None,
            "empty device should have no events or margins")

    rejects(problem, result, "terms cap exceeded", terms=2)
    rejects(problem, result, "exceeds the flips cap", flips=1)
    rejects({**problem, "table": [[0], [0]]}, result, "expected state")
    tampered = deepcopy(raw)
    tampered["traces"][0][0][0][1] = "5/13"
    rejects(problem, tampered, "recorded events differ")
    tampered = deepcopy(raw)
    tampered["biases"][0] = tampered["biases"][1]
    rejects(problem, tampered, "tied winner")
    tampered = deepcopy(raw)
    next(row for row in tampered["terms"] if row[0] == 2)[2] = "-2"
    rejects(problem, tampered, "after bit 1 switches is not strictly stable")
    tampered = deepcopy(raw)
    tampered["terms"].append(tampered["terms"][0])
    rejects(problem, tampered, "duplicates a monomial")
    first_event = raw["traces"][0][0][0][1]
    rejects({**problem, "waveforms": [[0, first_event, 0]]}, raw, "endpoint is not strictly stable")
    print("Witness checker passed four acceptance and eight rejection controls.")


if __name__ == "__main__":
    run()
