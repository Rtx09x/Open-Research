#!/usr/bin/env python3


import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_waveform_witness import duplicate_free_object, read_problem, verify
from fast_bounds import fast_lower_bounds
from robust_inputs import pairwise_witness
from waveform_oracle import Incompatible, prepare, solve


def design_bounds(problem, max_systems=None):
    read_problem(problem)
    if max_systems is not None and (type(max_systems) is not int or max_systems < 0):
        raise ValueError("max_systems must be a nonnegative integer")
    waves, table = problem["waveforms"], problem["table"]
    try:
        _, levels, vertices, graph = prepare(waves, table, with_quotient=True)
    except Incompatible as error:
        return {"status": "incompatible waveforms", "reason": str(error)}

    lower_details = fast_lower_bounds(*graph, branch_limit=500)
    lower = lower_details["minimum_switches"]
    source = "pairwise quotient compiler"
    if all(i == target for i, row in enumerate(table) for target in row):
        witness = solve(waves, table, max_systems=0)["witness"]
        source = "identity storage"
    else:
        _, _, _, raw, _ = graph
        index = {level: i for i, level in enumerate(levels)}
        witness = pairwise_witness([(level, level) for level in levels],
                                   [[index[level] for level in wave] for wave in raw], table)
    receipt = verify(problem, witness)
    upper = receipt["resources"]["switches"]
    assert lower <= upper

    refinement = {"status": "not requested"}
    if max_systems is not None:
        if lower == upper:
            refinement = {"status": "already exact by matching bounds"}
        else:
            
            result = solve(waves, table, switches=upper-1, max_systems=max_systems)
            refinement = {key: value for key, value in result.items() if key != "witness"}
            if result["status"] == "feasible":
                witness = result["witness"]
                receipt = verify(problem, witness, switches=upper-1)
                upper = receipt["resources"]["switches"]
                lower = result["minimum_switches"]
                assert lower == upper
                source = "exact threshold search"
            elif result["status"] == "infeasible within requested caps":
                lower = upper
            elif result["status"] == "inconclusive":
                
                
                lower = max(lower, result["stopped_at_switches"])
            else:
                raise RuntimeError("the exact refinement disagreed with a verified incumbent")

    assert lower <= upper
    answer = {
        "status": "feasible",
        "scope": "unrestricted switch minimum at the prescribed rational waveforms",
        "exact": lower == upper,
        "switch_lower_bound": lower,
        "switch_upper_bound": upper,
        "switch_gap": upper-lower,
        "quotient_vertices": vertices,
        "lower_bound_details": lower_details,
        "witness_source": source,
        "verified_resources": receipt["resources"],
        "verification": receipt,
        "refinement": refinement,
        "witness": witness,
    }
    if answer["exact"]:
        answer["minimum_switches"] = upper
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problem", type=Path, help="pointwise rational waveform problem JSON")
    parser.add_argument("--max-systems", type=int, help="cap optional exact refinement; omitted means construct only")
    parser.add_argument("--out", type=Path, help="save the full result with its replayable witness")
    args = parser.parse_args()
    try:
        problem = json.loads(args.problem.read_text(encoding="utf-8"), object_pairs_hook=duplicate_free_object)
        answer = design_bounds(problem, args.max_systems)
        content = json.dumps(answer, indent=2)+"\n"
        if args.out is None:
            print(content, end="")
        else:
            args.out.write_text(content, encoding="utf-8")
            print(json.dumps({key: value for key, value in answer.items() if key != "witness"}, indent=2))
    except (ValueError, OSError) as exc:
        print(json.dumps({"status": "rejected", "reason": str(exc)}, indent=2))
        return 1
    return 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    raise SystemExit(main())
