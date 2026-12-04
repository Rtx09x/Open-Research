#!/usr/bin/env python3


import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
from itertools import product
from pathlib import Path
from random import Random


def popcount(value):
    return bin(value).count("1")


def bit_of(mask):
    assert mask > 0 and not mask & (mask - 1), f"not one changed bit: {mask}"
    return mask.bit_length() - 1


def gray(address):
    return address ^ (address >> 1)


def check_layout(mapping, addresses, alignments, codes, k):
    m = len(mapping)
    assert len(addresses) == m == len(alignments)
    assert all(type(a) is int and a >= 0 for a in addresses)
    assert all(type(a) is int and a >= 0 for a in alignments)
    assert len(set(addresses)) == m, "duplicate addresses"
    assert all(addr & ((1 << a) - 1) == 0 for addr, a in zip(addresses, alignments))
    assert [gray(a) for a in addresses] == list(codes), "Gray addresses do not match codes"
    assert all(0 <= c < (1 << k) for c in codes)

    total_weight_bound = m * (2 + (m.bit_length() - 1))
    assert max(addresses) < total_weight_bound
    assert k <= (total_weight_bound - 1).bit_length()
    B = 8 * ((m - 1).bit_length() + 3)
    b = B.bit_length()  
    quotient_max = high_mask_max = 0
    semantic_options = []
    for i, target in enumerate(mapping):
        ell = max(0, max(alignments[i], alignments[target]) - 1)
        left, right = addresses[i] >> ell, addresses[target] >> ell
        gap = abs(left - right)
        assert gap <= B, (i, target, ell, gap, B)
        quotient_max = max(quotient_max, gap)
        source_high = codes[i] >> ell
        target_high = codes[target] >> ell
        changed = source_high ^ target_high
        assert popcount(changed >> b) <= 1, (i, target, ell, b, changed)
        high_mask_max = max(high_mask_max, popcount(changed))
        suffix_mask = (1 << ell) - 1
        source_empty = not (codes[i] & suffix_mask)
        target_empty = not (codes[target] & suffix_mask)
        assert source_empty or target_empty, (i, target, ell, codes[i], codes[target])
        sem = (ell, target_high & ~source_high, source_high & ~target_high)
        options = set()
        if source_empty:
            options.add((sem, "source"))
        if target_empty:
            options.add((sem, "target"))
        semantic_options.append(options)
    tag_bound = 2 * (k + 1) * (2 * k + 1) * 3**b
    return quotient_max, high_mask_max, tag_bound, semantic_options


@dataclass
class Margins:
    stability: int = None
    travel: int = None
    runner_up: int = None

    def add(self, field, value):
        assert value > 0, (field, value)
        previous = getattr(self, field)
        setattr(self, field, value if previous is None else min(previous, value))


def validate_thresholds(device, m):
    n = device["n"]
    k = device["data_bits"]
    span = device["delta"]
    height = device["height"]
    default = device["default_lower"]
    assert all(type(a) is int for a in (n, k, span, height, default))
    assert n >= k >= 0 and span > 0 and height > 0
    codes = device["codes"]
    assert len(codes) == len(set(codes)) == m
    assert all(type(code) is int and 0 <= code < 1 << k for code in codes)
    lower = device["lower"]
    assert isinstance(lower, dict)
    for (bottom, bit), level in lower.items():
        assert type(bottom) is int and type(bit) is int and type(level) is int
        assert 0 <= bottom < 1 << n and 0 <= bit < n and not bottom & (1 << bit)
    return n, span, height, default, lower


def physical_trace(start, n, span, height, default, lower):
    bits = [(bit, 1 << bit) for bit in range(n)]
    margins = Margins()

    def signed_thresholds(state, field):
        rising = []
        falling = []
        for bit, mask in bits:
            occupied = bool(state & mask)
            bottom = state ^ mask if occupied else state
            level = lower.get((bottom, bit), default)
            if occupied:
                falling.append((level, mask))
                margins.add("stability", field - level)
            else:
                level += span
                rising.append((level, mask))
                margins.add("stability", level - field)
        return rising, falling

    actual = []
    state, field = start, 0
    for go_up, end in ((True, height), (False, 0)):
        direction = 1 if go_up else -1
        path = [state]
        while True:
            rising, falling = signed_thresholds(state, field)
            candidates = rising if go_up else falling
            if not candidates:
                break
            ranked = sorted((direction * level, mask) for level, mask in candidates)
            event, mask = ranked[0]
            edge = direction * end
            assert event != edge, ("threshold at leg endpoint", go_up, state, end)
            if event > edge:
                break
            if len(ranked) >= 2:
                margins.add("runner_up", ranked[1][0] - event)
            margins.add("travel", event - direction * field)
            margins.add("travel", edge - event)
            state ^= mask
            field = direction * event
            path.append(state)
            assert len(path) <= n + 1, "too many events on a monotone leg"
        signed_thresholds(state, end)
        actual.append(path)
        field = end
    return actual[0], actual[1], margins


def check_advertised_paths(mapping, device, options, tag_bound):
    k, n = device["data_bits"], device["n"]
    payload = (1 << k) - 1
    codes, rise, fall = map(device.get, ("codes", "rise", "fall"))
    assert len(rise) == len(fall) == len(mapping)
    root_control = arm_control = None
    tag_by_semantic = {}
    observed_tags = set()
    successors = {}, {}
    edge_levels = {}
    edges_by_direction = set(), set()
    for i, target in enumerate(mapping):
        up, down = rise[i], fall[i]
        assert up and down and all(type(s) is int and 0 <= s < (1 << n) for s in up + down)
        assert up[0] == codes[i] and down[-1] == codes[target] and up[-1] == down[0]
        assert all(a & b == a and popcount(a ^ b) == 1 for a, b in zip(up, up[1:]))
        assert all(a & b == b and popcount(a ^ b) == 1 for a, b in zip(down, down[1:]))
        assert len(up) >= 3 and len(down) >= 3
        for direction, path in enumerate((up, down)):
            following = path[1:] + [None]
            for state, next_state in zip(path, following):
                previous = successors[direction].setdefault(state, next_state)
                assert previous == next_state, ("path merge", direction, state, previous, next_state)
                if next_state is None:
                    continue
                edge = (min(state, next_state), bit_of(state ^ next_state))
                level = popcount(state) if direction else -n-3+popcount(state)
                previous = edge_levels.setdefault(edge, level)
                assert previous == level
                edges_by_direction[direction].add(edge)

        up_changes = [a ^ b for a, b in zip(up, up[1:])]
        down_changes = [a ^ b for a, b in zip(down, down[1:])]
        T = up_changes[0]
        assert T == down_changes[0] and not T & payload
        last_control_id = max(j for j,x in enumerate(up_changes) if not x & payload)
        A = up_changes[last_control_id]
        assert last_control_id >= 1 and T != A and A in down_changes
        assert all(not x & payload for x in up_changes[:last_control_id])
        assert all(x & payload for x in up_changes[last_control_id + 1:])
        remove_arm_id = down_changes.index(A)
        assert all(x & payload for x in down_changes[1:remove_arm_id])
        assert all(not x & payload for x in down_changes[remove_arm_id + 1:])
        if root_control is None:
            root_control, arm_control = T, A
        assert (T, A) == (root_control, arm_control)
        peak = up[-1]
        assert peak & payload == codes[i] | codes[target]
        tag = peak & ~(payload | T | A)
        assert all(
            state & ~(payload | T | A) == tag
            for state in up[last_control_id + 1:]
        )
        assert all(state & ~(payload | T | A) == tag for state in down[:remove_arm_id + 2])
        assert [bit_of(x) for x in up_changes[last_control_id + 1:]] == sorted(
            bit_of(x) for x in up_changes[last_control_id + 1:]
        )
        assert [bit_of(x) for x in down_changes[1:remove_arm_id]] == sorted(
            bit_of(x) for x in down_changes[1:remove_arm_id]
        )
        if tag in tag_by_semantic:
            overlap = tag_by_semantic[tag] & options[i]
            assert overlap, (i, target, tag, tag_by_semantic[tag], options[i])
            tag_by_semantic[tag] = overlap
        else:
            tag_by_semantic[tag] = options[i].copy()
        observed_tags.add(tag)
    assert edges_by_direction[0].isdisjoint(edges_by_direction[1])
    assert edge_levels == device["lower"]
    assert len(observed_tags) == device["tag_count"] <= tag_bound
    assert n == k + (len(observed_tags) - 1).bit_length() + 2, (n, k, len(observed_tags))
    return len(observed_tags)


def adversarial_cases(m):
    
    yield "star", [0] * m
    yield "chain", [max(0, i-1) for i in range(m)]
    yield "cycle", [(i+1) % m for i in range(m)]
    yield "disjoint cycles", [
        i - i % 7 + (i % 7 + 1) % min(7, m - (i-i % 7))
        for i in range(m)
    ]
    yield "many cycles and in-trees", [
        i+1 if i % 11 == 0 and i+1 < m else i-1 if i % 11 == 1 else i-i % 11
        for i in range(m)
    ]
    yield "wide reverse tree", [max(0, (i-1) // 9) for i in range(m)]
    split = m // 2
    yield "heavy chain and many light children", [
        0 if i == 0 or i >= split else i-1 for i in range(m)
    ]
    yield "heavy branching child and many light children", [
        0 if i == 0 or i >= split else (i-1) // 3 for i in range(m)
    ]


def samples_for(mapping, addresses, alignments, codes, rng, limit):
    m = len(mapping)
    if m <= limit:
        return range(m)
    indegree = Counter(mapping)
    sets = [set(range(min(m, 8))), set(range(max(0, m-8), m))]
    sets.append(set(sorted(range(m), key=lambda i: indegree[i], reverse=True)[:16]))
    sets.append(set(sorted(range(m), key=lambda i: alignments[i], reverse=True)[:16]))
    sets.append(set(sorted(range(m), key=lambda i: abs(addresses[i]-addresses[mapping[i]]),
                           reverse=True)[:16]))
    sets.append(set(sorted(range(m), key=lambda i: popcount(codes[i] ^ codes[mapping[i]]),
                           reverse=True)[:16]))
    result = set.union(*sets)
    result.update(rng.sample([i for i in range(m) if i not in result], limit-len(result)))
    return sorted(result)


def assert_rejects(*args):
    try:
        physical_trace(*args)
    except AssertionError:
        return
    raise AssertionError("accepted a physically irregular threshold example")


def irregular_controls():
    
    assert_rejects(0, 1, 10, 10, 0, {})
    assert_rejects(0, 2, 10, 12, 1, {})
    assert_rejects(0, 2, 10, 12, 0, {(0,0):-5, (0,1):-4, (1,1):-7})


def main():
    import unary_compiler

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--large", type=int, default=2048)
    parser.add_argument("--sample", type=int, default=160)
    args = parser.parse_args()
    assert args.large >= 8 and args.sample >= 96
    irregular_controls()
    rng = Random(283601)
    cases = []
    for m in range(1, 5):
        for mapping in product(range(m), repeat=m):
            cases.append(("exhaustive", list(mapping)))
    for m in (5, 8, 9, 15, 17, 32, 63, 64, 99, 127, 128, 257):
        for _ in range(5):
            cases.append(("random", [rng.randrange(m) for _ in range(m)]))
    for m in (17, 63, 257, args.large):
        cases.extend(adversarial_cases(m))
    cases.append(("large random", [rng.randrange(args.large) for _ in range(args.large)]))
    receipts = Counter()
    margins = Margins()
    max_tag_count = max_qgap = max_hamming = max_switches = max_events = 0
    for name, mapping in cases:
        try:
            addresses, alignments = unary_compiler.layout(mapping)
            device = unary_compiler.compile_device(mapping)
            properties = validate_thresholds(device, len(mapping))
            qgap, hamming, tag_cap, options = check_layout(
                mapping, addresses, alignments, device["codes"], device["data_bits"]
            )
            tag_count = check_advertised_paths(mapping, device, options, tag_cap)
            sources = samples_for(mapping, addresses, alignments, device["codes"], rng, args.sample)
            for i in sources:
                rise, fall, observed = physical_trace(device["codes"][i], *properties)
                assert fall[-1] == device["codes"][mapping[i]], ("wrong endpoint", i, fall)
                assert rise == device["rise"][i], ("rise differs from design", i, rise)
                assert fall == device["fall"][i], ("fall differs from design", i, fall)
                receipts["physical_edges"] += len(rise) + len(fall) - 2
                for field in ("stability", "travel", "runner_up"):
                    value = getattr(observed, field)
                    if value is not None:
                        margins.add(field, value)
                max_events = max(max_events, len(rise) + len(fall) - 2)
            receipts[f"{name}_maps"] += 1
            receipts["all_design_paths"] += len(mapping)
            receipts["physical_pulses"] += len(sources)
            max_tag_count = max(max_tag_count, tag_count)
            max_qgap = max(max_qgap, qgap)
            max_hamming = max(max_hamming, hamming)
            max_switches = max(max_switches, device["n"])
        except AssertionError as error:
            raise AssertionError((name, len(mapping), str(error))) from error
    path = Path(unary_compiler.__file__)
    print("Compiler SHA-256:", hashlib.sha256(path.read_bytes()).hexdigest())
    print("PASS: independent integer threshold replay. Three irregular controls rejected.")
    for key, value in sorted(receipts.items()):
        print(f"{key}: {value}")
    print("minimum strict margins", margins)
    print(f"maximum observed tags={max_tag_count}, high quotient gap={max_qgap}, "
          f"high Hamming changes={max_hamming}, switch count={max_switches}, "
          f"total signed events in one pulse={max_events}")


if __name__ == "__main__":
    main()
