

import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from check_waveform_witness import verify
from design_bounds import design_bounds


def summary(problem, answer):
    receipt = verify(problem, answer)
    assert receipt["resources"] == answer["verified_resources"]
    return {
        "lower": answer["switch_lower_bound"], "upper": answer["switch_upper_bound"],
        "gap": answer["switch_gap"], "exact": answer["exact"],
        "source": answer["witness_source"], "refinement_status": answer["refinement"]["status"],
        "supports_examined": answer["refinement"].get("linear_systems"),
        "events_replayed": receipt["events_replayed"],
        "measured_legs_replayed": receipt["measured_legs_replayed"],
        "minimum_strict_margin": receipt["minimum_strict_margin"],
        "resources": receipt["resources"],
    }


def run():
    small = json.loads((HERE/"design_bounds_counter_reset.json").read_text())
    initial = design_bounds(small)
    capped = design_bounds(small, 0)
    exact = design_bounds(small, 16)
    assert (initial["switch_lower_bound"], initial["switch_upper_bound"]) == (2, 32)
    assert (capped["switch_lower_bound"], capped["switch_upper_bound"]) == (3, 32)
    assert capped["refinement"]["status"] == "inconclusive" and capped["witness"] == initial["witness"]
    assert exact["exact"] and exact["minimum_switches"] == 3

    large = json.loads((HERE/"design_bounds_large_example.json").read_text())
    large_result = design_bounds(large)
    assert (large_result["switch_lower_bound"], large_result["switch_upper_bound"]) == (5, 116)
    assert not large_result["exact"] and large_result["refinement"]["status"] == "not requested"

    incompatible = {"waveforms": [[0, 1, 2, 0], [0, 2, 0]], "table": [[0, 1], [1, 0]]}
    assert design_bounds(incompatible)["status"] == "incompatible waveforms"
    identity = {"waveforms": [[0, "1/4", -2, 0]], "table": [[0], [1], [2]]}
    assert design_bounds(identity, 0)["minimum_switches"] == 2
    print(json.dumps({
        "status": "PASS",
        "counter_reset_constructive": summary(small, initial),
        "counter_reset_cutoff_zero": summary(small, capped),
        "counter_reset_cutoff_sixteen": summary(small, exact),
        "constructive_32_states": summary(large, large_result),
    }, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
