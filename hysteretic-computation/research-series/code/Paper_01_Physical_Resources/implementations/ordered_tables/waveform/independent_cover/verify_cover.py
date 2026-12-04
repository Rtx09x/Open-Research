#!/usr/bin/env python3


import argparse
from itertools import combinations
import json
from pathlib import Path

from independent_cover import (columns_at, covering_lists, families_at, prepared, span_samples,
                               storage_bound)
from check_waveform_witness import verify


def need(condition, message):
    if not condition:
        raise ValueError(message)


def verify_certificate(problem, result):
    waves, table = prepared(problem)
    m = len(table)
    status = result["status"]
    need(status in {"feasible", "infeasible"}, "unsupported certificate status")
    proof = result["certificate"]
    width = result["minimum_switches"] if status == "feasible" else None
    if width is not None:
        verify(problem, result, terms=0)
    if proof["kind"] == "storage":
        need(width == (m-1).bit_length(), "storage lower bound differs from the claimed width")
        return {"status": "verified", "minimum_switches": width, "branch_nodes": 0}

    need(proof["kind"] == "spans", "unknown certificate kind")
    spans = span_samples(waves)
    samples = proof["samples"]
    need([sample["span"] for sample in samples] == list(map(str, spans)),
         "certificate must cover every open span interval in order")
    branch_nodes = 0
    cache = {}
    for span, sample in zip(spans, samples):
        families = families_at(waves, table, span, cache)
        if "missing_pair" in sample:
            a, b = sample["missing_pair"]
            need(type(a) is int and type(b) is int and 0 <= a < b < m, "invalid missing pair")
            need(all(family[a] == family[b] for family in families),
                 "a claimed missing pair can be separated in this span interval")
            continue

        need(width is not None and sample["excluded_width"] == width-1,
             "partial lower bound disagrees with the claimed optimum")
        pairs = tuple(combinations(range(m), 2))
        options = covering_lists(columns_at(families, pairs), len(pairs))
        nodes = {}
        for mask, k, pivot in sample["nodes"]:
            key = (int(mask, 16), k)
            need(key not in nodes, "duplicate proof node")
            nodes[key] = pivot
        waiting = [((1 << len(pairs))-1, width-1)]
        visited = set()
        while waiting:
            todo, k = waiting.pop()
            key = (todo, k)
            if key in visited:
                continue
            visited.add(key)
            need(todo != 0 and key in nodes, "branch lacks a failed-cover proof")
            pivot = nodes[key]
            if pivot is None:
                need(storage_bound(todo, pairs, m) > k, "incorrect unresolved-block lower bound")
            else:
                need(type(pivot) is int and 0 <= pivot < len(pairs) and todo & (1 << pivot),
                     "branch pivot must be an uncovered pair")
                waiting.extend((todo & ~cover, k-1) for cover in options[pivot])
        need(len(visited) == len(nodes), "unreachable proof nodes")
        branch_nodes += len(visited)
    return {"status": "verified", "minimum_switches": width, "branch_nodes": branch_nodes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    parser.add_argument("result", type=Path)
    args = parser.parse_args()
    problem = json.loads(args.spec.read_text())
    result = json.loads(args.result.read_text())
    print(json.dumps(verify_certificate(problem, result), indent=2))


if __name__ == "__main__":
    main()
