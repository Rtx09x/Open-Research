#!/usr/bin/env python3


import argparse
import json
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


class Rejected(ValueError):
    pass


def rational(value, label):
    if type(value) not in (int, str, Fraction):
        raise Rejected(f"{label} must be an integer or an exact rational string")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise Rejected(f"{label} is not a finite rational number") from exc


def integer(value, label, minimum=0, stop=None):
    if type(value) is not int or value < minimum or (stop is not None and value >= stop):
        domain = f"an integer at least {minimum}" if stop is None else f"an integer in [{minimum}, {stop})"
        raise Rejected(f"{label} must be {domain}")
    return value


def array(value, label, length=None):
    if not isinstance(value, list) or (length is not None and len(value) != length):
        size = "" if length is None else f" of length {length}"
        raise Rejected(f"{label} must be an array{size}")
    return value


def read_problem(problem):
    if not isinstance(problem, dict):
        raise Rejected("problem must be a JSON object")
    raw_waveforms = array(problem.get("waveforms"), "waveforms")
    measured = []
    for command, waveform in enumerate(raw_waveforms):
        levels = [rational(h, f"command {command}, level {i}")
                  for i, h in enumerate(array(waveform, f"waveform {command}"))]
        if not levels or levels[0] != 0 or levels[-1] != 0:
            raise Rejected(f"waveform {command} must begin and end at zero")
        measured.append(tuple((a, b) for a, b in zip(levels, levels[1:]) if a != b))
    table = array(problem.get("table"), "table")
    if not table:
        raise Rejected("table must contain a row for at least one logical state")
    output = []
    for source, row in enumerate(table):
        row = array(row, f"table row {source}", len(measured))
        output.append(tuple(integer(target, f"table[{source}][{command}]", stop=len(table))
                            for command, target in enumerate(row)))
    return measured, output


def read_device(document, states):
    if not isinstance(document, dict):
        raise Rejected("witness must be a JSON object")
    witness = document.get("witness", document)
    if not isinstance(witness, dict):
        raise Rejected("saved solver result does not contain a witness object")
    if "witness" in document and document.get("status", "feasible") != "feasible":
        raise Rejected("saved result does not claim feasibility")
    n = integer(witness.get("n"), "witness n")
    biases = tuple(rational(value, f"bias {bit}")
                   for bit, value in enumerate(array(witness.get("biases"), "biases", n)))
    span = rational(witness.get("span"), "common span")
    if span <= 0:
        raise Rejected("common span must be positive")
    enc = tuple(integer(value, f"encoding[{i}]")
                for i, value in enumerate(array(witness.get("encoding"), "encoding", states)))
    if len(set(enc)) != states or any(code.bit_length() > n for code in enc):
        raise Rejected("encoding must use distinct bitmasks within the installed switches")
    if "witness" in document and "minimum_switches" in document:
        reported = integer(document["minimum_switches"], "reported minimum_switches")
        if reported != n:
            raise Rejected("reported minimum_switches differs from the installed count")

    terms = [[] for _ in range(n)]
    supports = set()
    for row_index, term in enumerate(array(witness.get("terms"), "terms")):
        target, mask, coefficient = array(term, f"term {row_index}", 3)
        label = f"term {row_index}"
        target = integer(target, f"{label} target", stop=n)
        mask = integer(mask, f"{label} mask", minimum=1)
        weight = rational(coefficient, f"{label} coefficient")
        if mask.bit_length() > n or mask & (1 << target):
            raise Rejected(f"{label} uses an unavailable bit or its own target")
        if weight == 0 or (target, mask) in supports:
            raise Rejected(f"{label} is zero or duplicates a monomial")
        supports.add((target, mask))
        terms[target].append((mask, weight))
    degree = max((bin(mask).count("1") for _, mask in supports), default=0)
    return witness, enc, span, biases, terms, degree, len(supports)


def verify(problem, document, *, switches=None, flips=None, degree=None, terms=None):
    measured, table = read_problem(problem)
    witness, enc, span, biases, interactions, max_degree, term_count = read_device(document, len(table))
    n = len(biases)
    caps = {key: integer(value, f"{key} cap") for key, value in
            (("switches", switches), ("flips", flips), ("degree", degree), ("terms", terms))
            if value is not None}
    installed = {"switches": n, "degree": max_degree, "terms": term_count}
    for key, value in installed.items():
        if key in caps and value > caps[key]:
            raise Rejected(f"{key} cap exceeded ({value} > {caps[key]})")

    recorded = None
    if "traces" in witness:
        recorded = array(witness["traces"], "recorded traces", len(table)*len(measured))
    bitmasks = [1 << bit for bit in range(n)]
    minimum_margin = None
    total_events = 0
    max_leg = 0

    def margin(value, message):
        nonlocal minimum_margin
        if value <= 0:
            raise Rejected(message)
        if minimum_margin is None or value < minimum_margin:
            minimum_margin = value

    @lru_cache(maxsize=4096)
    def thresholds(state):
        return tuple(bias + sum(coef for mask, coef in polynomial if state & mask == mask)
                     for bias, polynomial in zip(biases, interactions))

    def stable(state, field, context):
        for bit, low in enumerate(thresholds(state)):
            if state & bitmasks[bit]:
                gap, branch = field-low, "lower"
            else:
                gap, branch = low+span-field, "upper"
            margin(gap, f"{context} is not strictly stable at {field} on bit {bit}'s {branch} branch")

    def replay_leg(state, departure, arrival, context):
        rising = departure < arrival
        direction = 1 if rising else -1
        field = departure
        actions = []
        stable(state, field, f"{context} start")
        while True:
            
            lower = thresholds(state)
            candidates = [(low+span if rising else -low, bit)
                          for bit, low in enumerate(lower)
                          if bool(state & bitmasks[bit]) != rising]
            candidates.sort()
            if not candidates or candidates[0][0] >= direction*arrival:
                stable(state, arrival, f"{context} endpoint")
                return state, actions
            signed_trigger, winner = candidates[0]
            trigger = direction*signed_trigger
            margin(direction*(trigger-field), f"{context} events are not strictly ordered")
            margin(direction*arrival-signed_trigger, f"{context} event does not precede its endpoint")
            if len(candidates)>1:
                margin(candidates[1][0]-signed_trigger, f"{context} has a tied winner at {trigger}")
            field = trigger
            state ^= bitmasks[winner]
            actions.append((winner, trigger))
            if "flips" in caps and len(actions)>caps["flips"]:
                raise Rejected(f"{context} exceeds the flips cap ({caps['flips']})")
            stable(state, field, f"{context} after bit {winner} switches")

    for source, start in enumerate(enc):
        stable(start, Fraction(0), f"baseline {source}")
        for command, legs in enumerate(measured):
            state = start
            context = f"source {source}, command {command}"
            claimed = None if recorded is None else array(recorded[source*len(measured)+command],
                                                            f"{context} recorded legs", len(legs))
            for leg, (departure, arrival) in enumerate(legs):
                label = f"{context}, leg {leg}"
                state, actions = replay_leg(state, departure, arrival, label)
                total_events += len(actions)
                max_leg = max(max_leg, len(actions))
                if claimed is not None:
                    expected = []
                    for step in array(claimed[leg], f"{label} recorded events"):
                        bit, field = array(step, f"{label} recorded event", 2)
                        expected.append((integer(bit, f"{label} recorded bit", stop=n),
                                         rational(field, f"{label} recorded field")))
                    if expected != actions:
                        raise Rejected(f"{label} recorded events differ from the exact replay")
            target = table[source][command]
            if state != enc[target]:
                raise Rejected(f"{context} ends at bitmask {state}, expected state {target} (bitmask {enc[target]})")

    resources = [n, max_leg, max_degree, term_count]
    if "resources" in witness:
        claimed = array(witness["resources"], "reported resources", len(resources))
        if [integer(value, "reported resource") for value in claimed] != resources:
            raise Rejected("reported resources differ from the exact replay")
    return {
        "status": "verified witness",
        "resources": dict(zip(("switches", "flips", "degree", "terms"), resources)),
        "caps": caps,
        "logical_states": len(table),
        "commands": len(measured),
        "pulses_replayed": len(table)*len(measured),
        "measured_legs_replayed": len(table)*sum(map(len, measured)),
        "events_replayed": total_events,
        "minimum_strict_margin": str(minimum_margin) if minimum_margin is not None else None,
        "recorded_traces_checked": recorded is not None,
    }


def duplicate_free_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Rejected(f"duplicate JSON object key {key!r}")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problem", type=Path, help="original waveform and logical table JSON")
    parser.add_argument("witness", type=Path, help="saved feasible solver result or raw witness JSON")
    for cap in ("switches", "flips", "degree", "terms"):
        parser.add_argument(f"--{cap}", type=int, help=f"optional original {cap} upper bound")
    args = parser.parse_args()
    try:
        problem = json.loads(args.problem.read_text(encoding="utf-8"), object_pairs_hook=duplicate_free_object)
        witness = json.loads(args.witness.read_text(encoding="utf-8"), object_pairs_hook=duplicate_free_object)
        result = verify(problem, witness, switches=args.switches, flips=args.flips,
                        degree=args.degree, terms=args.terms)
    except (Rejected, OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "rejected", "reason": str(exc)}, indent=2))
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
