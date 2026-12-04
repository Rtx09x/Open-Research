#!/usr/bin/env python3


import argparse
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from autonomous_rule_checks import cells, relay_trace, span_samples
from check_waveform_witness import read_problem, verify


def prepared(problem):
    measured, table = read_problem(problem)
    waves = [(0, *(end for _, end in legs)) for legs in measured]
    return waves, table


def coordinate_family(actions, table):
    parent = list(range(len(table)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for command, (off, on) in enumerate(actions):
        if off != on:
            for i, row in enumerate(table):
                parent[root(i)] = root(row[command])

    forced = {}
    for command, (off, on) in enumerate(actions):
        if off == on:
            for row in table:
                r = root(row[command])
                if r in forced and forced[r] != off:
                    return None
                forced[r] = off
    free = {}
    labels = []
    for i in range(len(table)):
        r = root(i)
        if r in forced:
            labels.append(forced[r])
        else:
            labels.append(free.setdefault(r, len(free) + 2))
    return tuple(labels)


def families_at(waves, table, span, cache):
    families = {}
    for low, high in cells(waves, span):
        upper = (low + high) / 2
        actions = tuple(tuple(relay_trace(wave, upper, upper-span, v)[0] for v in (0, 1))
                        for wave in waves)
        if actions not in cache:
            cache[actions] = coordinate_family(actions, table)
        family = cache[actions]
        if family is not None and len(set(family)) > 1:
            families.setdefault(family, (low, high))
    return families


def indistinguishable_pair(families, m):
    seen = {}
    for i in range(m):
        signature = tuple(family[i] for family in families)
        if signature in seen:
            return seen[signature], i
        seen[signature] = i
    return None


def one_family_codes(family, width):
    occupied = {0: 0, 1: (1 << width)-1}
    present = set(family).intersection(occupied)
    words = (i for i in range(1 << width)
             if (0 not in present or i != occupied[0]) and (1 not in present or i != occupied[1]))
    for label in family:
        if label not in occupied:
            occupied[label] = next(words)
    return [occupied[label] for label in family]


def column_cover(pairs, column):
    return sum(1 << p for p, (a, b) in enumerate(pairs) if (column >> a ^ column >> b) & 1)


def columns_at(families, pairs):
    columns = {}
    for family, interval in families.items():
        masks = {}
        for i, label in enumerate(family):
            masks[label] = masks.get(label, 0) | 1 << i
        profiles = [masks.get(1, 0)]
        for label, mask in masks.items():
            if label >= 2:
                profiles.extend([value | mask for value in profiles])
        for column in profiles:
            cover = column_cover(pairs, column)
            if cover:
                columns.setdefault(cover, (column, interval))
    return columns


def set_bits(mask):
    while mask:
        lowest = mask & -mask
        yield lowest.bit_length()-1
        mask -= lowest


def storage_bound(todo, pairs, m):
    counts = [0] * m
    for p in set_bits(todo):
        a, b = pairs[p]
        counts[a] += 1
        counts[b] += 1
    
    return max(counts).bit_length()


def covering_lists(columns, pair_count):
    by_pair = [[] for _ in range(pair_count)]
    for cover in columns:
        for p in set_bits(cover):
            by_pair[p].append(cover)
    for covers in by_pair:
        covers.sort(key=int.bit_count, reverse=True)
    return by_pair


def cover_search(columns, pairs, m):
    by_pair = covering_lists(columns, len(pairs))
    nodes = {}

    @lru_cache(maxsize=None)
    def choose(todo, room):
        if not todo:
            return ()
        if storage_bound(todo, pairs, m) > room:
            nodes[todo, room] = None
            return None
        pivot = min(set_bits(todo), key=lambda p: len(by_pair[p]))
        for cover in by_pair[pivot]:
            tail = choose(todo & ~cover, room-1)
            if tail is not None:
                return (cover, *tail)
        nodes[todo, room] = pivot
        return None

    return choose, nodes, by_pair


def proof_nodes(full, room, nodes, by_pair):
    todo = [(full, room)]
    visited = set()
    report = []
    while todo:
        old, k = todo.pop()
        if (old, k) in visited:
            continue
        visited.add((old, k))
        pivot = nodes[old, k]
        report.append([hex(old), k, pivot])
        if pivot is not None:
            todo.extend((old & ~cover, k-1) for cover in by_pair[pivot])
    return report


def device(span, profiles, state_count):
    width = len(profiles)
    encoding = [sum(((column >> i) & 1) << j for j, (column, _) in enumerate(profiles))
                for i in range(state_count)]
    upper = [low+(high-low)*(j+1)/(width+1) for j, (_, (low, high)) in enumerate(profiles)]
    return {"n": width, "encoding": encoding, "span": str(span),
            "biases": [str(u-span) for u in upper], "terms": []}


def minimum(problem):
    waves, table = prepared(problem)
    m = len(table)
    floor = (m-1).bit_length()
    if m == 1:
        return {"status": "feasible", "minimum_switches": 0,
                "witness": device(1, [], 1), "certificate": {"kind": "storage"}}

    cache = {}
    samples = [(span, families_at(waves, table, span, cache)) for span in span_samples(waves)]
    for span, families in samples:
        for family, interval in families.items():
            if len(set(family)) == m:
                codes = one_family_codes(family, floor)
                profiles = [(sum((code >> bit & 1) << i for i, code in enumerate(codes)), interval)
                            for bit in range(floor)]
                return {"status": "feasible", "minimum_switches": floor,
                        "witness": device(span, profiles, m), "certificate": {"kind": "storage"}}

    pairs = None
    best = None
    cases = []
    for span, families in samples:
        missing = indistinguishable_pair(families, m)
        if missing is not None:
            cases.append((span, {"missing_pair": list(missing)}))
            continue
        if pairs is None:
            pairs = tuple(combinations(range(m), 2))
            full = (1 << len(pairs))-1
        columns = columns_at(families, pairs)
        choose, nodes, by_pair = cover_search(columns, pairs, m)
        cases.append((span, (choose, nodes, by_pair)))
        for width in range(floor, m if best is None else best["minimum_switches"]):
            cover = choose(full, width)
            if cover is not None:
                profiles = [columns[c] for c in cover]
                best = {"status": "feasible", "minimum_switches": len(profiles),
                        "witness": device(span, profiles, m)}
                break
        if best is not None and best["minimum_switches"] == floor:
            return {**best, "certificate": {"kind": "storage"}}

    report = []
    for span, case in cases:
        if isinstance(case, dict):
            proof = case
        else:
            choose, nodes, by_pair = case
            width = best["minimum_switches"]-1
            if choose(full, width) is not None:
                raise RuntimeError("smaller cover during proof generation")
            proof = {"excluded_width": width, "nodes": proof_nodes(full, width, nodes, by_pair)}
        report.append({"span": str(span), **proof})
    return {**(best or {"status": "infeasible"}), "certificate": {"kind": "spans", "samples": report}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path, help="JSON file with signed waveforms and a logical table")
    args = parser.parse_args()
    problem = json.loads(args.spec.read_text())
    result = minimum(problem)
    if "witness" in result:
        verify(problem, result, terms=0)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
