

from fractions import Fraction
from itertools import product
from pathlib import Path
from random import Random
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fast_bounds import fast_lower_bounds, forced_distinctions, measured_pairs
from waveform_compiler import quotient, replay, verify_pairwise
from waveform_oracle import solve


def args(waves, table):
    raw, levels, layers, roots, transitions = quotient(waves, table)
    return layers, roots, transitions, raw, levels


def brute_mask_assignments(n, data, cap):
    layers, roots, transitions, raw, levels = data
    conflicts = forced_distinctions(layers, roots, transitions)
    legs = measured_pairs(raw, levels, layers, roots, transitions)
    pairs = {(a, b) if layers[a] < layers[b] else (b, a)
             for (a, _), b in transitions.items()}
    total = 0
    for masks in product(range(1 << n), repeat=len(layers)):
        if any(masks[a] == masks[b] for a, b in conflicts):
            continue
        if any(masks[a] & ~masks[b] for a, b in pairs):
            continue
        if cap is not None and any((masks[a] ^ masks[b]).bit_count() > cap for a, b in legs):
            continue
        total += 1
    return total


def run():
    swap = ([[0, 1, 0]], [[1], [0]])
    first = args(*swap)
    unrestricted = fast_lower_bounds(*first)
    capped = fast_lower_bounds(*first, flips=1)
    term_capped = fast_lower_bounds(*first, terms=1)
    assert unrestricted["minimum_switches"] == 3 and capped["impossible_under_flip_cap"]
    assert term_capped["minimum_terms"] == 2
    assert brute_mask_assignments(2, first, None) == 0
    assert brute_mask_assignments(3, first, None) > 0
    assert brute_mask_assignments(4, first, 1) == 0

    two = ([[0, 1, 0], [0, 2, 0]], [[1, 0], [0, 1]])
    second = args(*two)
    alternating = fast_lower_bounds(*second)
    two_capped = fast_lower_bounds(*second, flips=2)
    assert alternating["minimum_switches"] == 4
    assert two_capped["impossible_under_flip_cap"] and two_capped["minimum_flips"] == 2
    assert solve(*two, switches=3, max_systems=1800)["status"] == "infeasible within requested caps"
    cycle = args([[0, 1, 0]], [[1], [2], [0]])
    assert fast_lower_bounds(*cycle, terms=1)["minimum_terms"] == 2

    
    fallback = fast_lower_bounds(*second, profile_limit=0)
    assert fallback["relaxation"] == "inclusion ranks"
    assert fallback["minimum_switches"] <= alternating["minimum_switches"]
    assert not fallback["impossible_under_flip_cap"]

    rng = Random(29121)
    physical = {0: 0, 1: 0}
    levels = [Fraction(-3, 2), Fraction(-1, 3), Fraction(0),
              Fraction(2, 3), Fraction(17, 10)]
    for test in range(90):
        interactions = test % 2
        
        
        waves = []
        for command in range(2):
            wave = [Fraction(0)]
            wave.extend(rng.choice(levels) for _ in range(2+command))
            waves.append(wave+[Fraction(0)])
        span = Fraction(2)

        def thresholds(state):
            rises, falls = [], []
            uppers = [Fraction(3, 5), Fraction(6, 5)+Fraction(2, 5)*interactions*(state & 1)]
            for i, upper in enumerate(uppers):
                bit = 1 << i
                if state & bit:
                    falls.append((upper-span, state ^ bit))
                else:
                    rises.append((upper, state | bit))
            return sorted(rises), sorted(falls, reverse=True)

        table = []
        for state in range(4):
            row = []
            for wave in waves:
                current = state
                for a, b in zip(wave, wave[1:]):
                    direction = 1 if a < b else -1
                    while a != b:
                        candidates = thresholds(current)[0 if direction == 1 else 1]
                        if not candidates or direction*(candidates[0][0]-b) >= 0:
                            break
                        _, current = candidates[0]
                row.append(current)
            table.append(row)
        events = []
        _, slack = replay(waves, list(range(4)), table, thresholds, events)
        actual = {}
        for source, command, leg, *_ in events:
            key = source, command, leg
            actual[key] = actual.get(key, 0)+1
        cap = max(actual.values(), default=0)
        result = fast_lower_bounds(*args(waves, table), flips=cap, terms=interactions)
        assert result["minimum_switches"] <= 2
        assert result["minimum_flips"] <= cap and not result["impossible_under_flip_cap"]
        assert result["minimum_terms"] <= interactions
        assert slack > 0
        physical[interactions] += 1
    assert verify_pairwise(*two)[0] >= alternating["minimum_switches"]
    print(json.dumps({
        "status": "PASS",
        "swap": unrestricted,
        "swap_cap_one": capped,
        "swap_term_cap_one": term_capped,
        "alternating_two_pulses": alternating,
        "alternating_two_pulses_cap_two": two_capped,
        "signed_multireversal_device_fixtures_checked": physical,
        "cutoff_fallback": fallback,
    }, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
