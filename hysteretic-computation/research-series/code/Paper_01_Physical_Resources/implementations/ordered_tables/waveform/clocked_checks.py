#!/usr/bin/env python3


from fractions import Fraction
from itertools import product

from check_waveform_witness import verify
from clocked_oracle import fixed_waveforms, search
from waveform_oracle import solve


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def replay(result, table, slew, settle, *, deadline=None, **caps):
    require(result["status"] == "feasible", f"expected a witness, got {result}")
    waves = result["waveforms"]
    witness = result["witness"]
    report = verify({"waveforms": waves, "table": table}, witness, **caps)
    require(report["recorded_traces_checked"], "certificate must include every event")
    require(witness["n"] == result["minimum_switches_at_objective"],
            "reported switch count must agree with witness")
    elapsed = [[] for _ in table]
    for i, command in product(range(len(table)), range(len(waves))):
        levels = tuple(map(Fraction, waves[command]))
        travel = sum(abs(right-left) for left, right in zip(levels, levels[1:]))
        trace = witness["traces"][i * len(waves) + command]
        event_count = sum(len(leg) for leg in trace)
        elapsed[i].append(travel / Fraction(slew) + event_count * Fraction(settle))
    maximum = max(map(max, elapsed))
    require([[str(t) for t in row] for row in elapsed] == result["times_by_source_command"],
            "clocked result disagrees with independently recomputed command durations")
    require(maximum == Fraction(result["worst_time"]), "wrong maximum elapsed time")
    if deadline is not None:
        require(maximum <= Fraction(deadline), "witness exceeds its exact deadline")
    return maximum, elapsed


def check_swap():
    table = [[1], [0]]
    result = search(table, 0, 1, 1)
    maximum, elapsed = replay(result, table, 1, 1)
    require(witness_resources(result) == (3, 2) and maximum == 5 and elapsed == [[5], [5]],
            "unit-clock swap must attain the three-switch, three-event lower bounds")

    for deadline in (5, 6):
        result = search(table, 0, 1, 1, deadline=deadline)
        maximum, _ = replay(result, table, 1, 1, deadline=deadline)
        require(maximum == 5 and result["minimum_switches_at_objective"] == 3,
                "deadline mode must minimize switches and report unpadded time")
    for restrictions in ({"deadline": "4999/1000"}, {"switches": 2}, {"flips": 1},
                         {"degree": 0}, {"terms": 0}):
        require(search(table, 0, 1, 1, **restrictions)["status"] == "infeasible",
                f"swap accepted under impossible caps {restrictions}")

    caps = {"switches": 3, "flips": 2, "degree": 1, "terms": 3}
    result = search(table, 0, "3/5", "7/11", **caps)
    maximum, _ = replay(result, table, "3/5", "7/11", **caps)
    require(maximum == Fraction(173, 33), "wrong fractional-clock swap optimum")
    require(solve([[0, 1, 0]], table, command_events=[3], **caps)["status"] == "feasible",
            "the command cap must be per source, permitting three events from each of two sources")


def witness_resources(result):
    return tuple(result["witness"]["resources"][:2])


def check_grid():
    table = [[0, 0, 1], [1, 1, 1]]
    caps = {"switches": 1, "flips": 1, "degree": 0, "terms": 0}
    slew, settle = "3/5", "7/11"
    bound = Fraction(131, 33)
    for deadline in (None, bound):
        result = search(table, 2, slew, settle, deadline=deadline, **caps)
        maximum, elapsed = replay(result, table, slew, settle, deadline=deadline, **caps)
        peaks = tuple(Fraction(wave[1]) for wave in result["waveforms"])
        require(peaks[0] > 0 and peaks[0] < peaks[1] < peaks[2] == 1
                and all((4 * peak).denominator == 1 for peak in peaks),
                "planned peaks must be strictly ordered on the two-bit grid")
        require(result["grid_bit_cap"] == result["bits_used"] == 2 and maximum == bound,
                "short holds and the full-scale reset attain the travel plus one-event lower bound")
        require(elapsed[0][:2] == elapsed[1][:2] and elapsed[1][2] == Fraction(10, 3),
                "hold commands and the already-set source should spend only travel time")

    require(search(table, 1, slew, settle, **caps)["status"] == "infeasible",
            "a one-bit grid has too few positive levels for three commands")
    require(search(table, 2, slew, settle, deadline=bound-Fraction(1, 100), **caps)["status"]
            == "infeasible", "reset should miss any deadline below its exact optimum")
    waves = [[0, "1/4", 0], [0, "1/2", 0], [0, 1, 0]]
    require(solve(waves, table, command_events=[0, 0, 1], **caps)["status"] == "feasible",
            "a hold and reset should fit separate per-command event caps")
    require(solve(waves, table, command_events=[1, 0, 0], **caps)["status"] != "feasible",
            "unused events on a hold cannot be borrowed by the reset")


def check_signed_waveforms():
    
    
    
    waves = [[0, 0, "1/3", "1/3", "-3/7", 0], [0, "-3/7", "1/3", 0], [0, 0, 0]]
    table = [[0, 1, 0], [0, 1, 1]]
    caps = {"switches": 1, "flips": 1, "degree": 0, "terms": 0}
    slew, settle = "3/5", "7/11"
    bound = Fraction(2642, 693)
    one_event = Fraction(2201, 693)
    for deadline in (None, bound, 4):
        result = fixed_waveforms(waves, table, slew, settle, deadline=deadline, **caps)
        maximum, elapsed = replay(result, table, slew, settle, deadline=deadline, **caps)
        require(maximum == bound, "wrong signed waveform optimum")
        require(sorted(map(tuple, elapsed)) == sorted([(bound, one_event, 0), (one_event, bound, 0)]),
                "signed reset must account for two events on one source and one on the other")
    require(fixed_waveforms(waves, table, slew, settle, deadline=bound-Fraction(1, 693), **caps)
            ["status"] == "infeasible", "accepted a signed waveform below its exact deadline")


if __name__ == "__main__":
    check_swap()
    check_grid()
    check_signed_waveforms()
    print("Clock controls passed for swaps, designed grids, and signed fixed waveforms.")
