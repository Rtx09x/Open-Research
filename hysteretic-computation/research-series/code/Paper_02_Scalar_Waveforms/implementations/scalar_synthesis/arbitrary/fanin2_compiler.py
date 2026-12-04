#!/usr/bin/env python3


from fractions import Fraction
from itertools import product
import json
from math import lcm
from random import Random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fanin3_compiler import build_gates, verify
from shannon_compiler import lookup


def direct_decoder(table):
    m, q = len(table), len(table[0])
    assert m and q and all(len(row) == q and all(0 <= target < m for target in row)
                           for row in table)
    gates, add, reduce_gate = build_gates()
    stages = [add('stage_and', ('M', t), ('N', t+1)) for t in range(q-1)]+[('M', q-1)]
    buckets = [[] for _ in range(m)]
    for i, row in enumerate(table):
        for s, target in enumerate(row):
            buckets[target].append(add('term_and', ('I', i), stages[s]))
    return gates, [reduce_gate('or', items) for items in buckets]


def compile_circuit(m, q, gates, outputs, *, direct=False):
    depth = {('I', i): 0 for i in range(m)}
    depth.update({('M', s): 0 for s in range(q)})
    depth.update({('N', s): 0 for s in range(1, q)})
    for name, kind, parents in gates:
        assert name not in depth and len(set(parents)) == len(parents) <= 2
        assert kind in ('and', 'stage_and', 'term_and', 'or')
        assert kind == 'or' or len(parents) == 2
        depth[name] = 1+max((depth[parent] for parent in parents), default=0)
    assert len(outputs) == m and all(signal in depth for signal in outputs)

    d_max = max(1, max(depth.values()))
    lock = 1300 if direct else 300*3**(d_max-1)+100
    span = 20*lock
    rows = {}

    def row(name, bias, *parents):
        assert name not in rows and len({signal for signal, _ in parents}) == len(parents) <= 2
        assert all(signal != name for signal, _ in parents)
        rows[name] = bias, parents

    B, C, J = ('B', 0), ('C', 0), ('J', 0)
    row(B, 1)
    row(C, -90, (B, 6*lock+90))
    row(J, -80, (B, 100))
    for i in range(m):
        D, F, I = [(s, i) for s in 'DFI']
        eta = Fraction(i+1, m+1)
        row(D, -1+eta, (J, 50), (outputs[i], -60))
        row(F, 5+eta, (D, -50), (B, 4*lock))
        row(I, 3+eta, (C, 3*lock), (F, -2*lock))
    for s in range(q):
        zeta = Fraction(s+1, q+1)
        M = ('M', s)
        row(M, 5+zeta, (C, lock+20))
        if s:
            row(('N', s), 7+zeta, (C, lock+5), (M, 2*lock))
    for index, (name, kind, parents) in enumerate(gates, 1):
        offset = Fraction(index, len(gates)+1)
        hold = 10+offset
        if direct and kind == 'or':
            base = 101-offset
            inhibition = base-hold
        else:
            factor = 1 if kind == 'or' else 2
            inhibition = ({'stage_and': 400, 'term_and': 150}[kind] if direct else
                          100*3**(d_max-depth[name]))
            base = hold+factor*inhibition
        row(name, base, *((parent, -inhibition) for parent in parents))

    scale = lcm(m+1, 2*(q+1), len(gates)+1)
    symbols = {name: 1 << i for i, name in enumerate(rows)}

    def integer(x):
        value = scale*x
        assert value == int(value)
        return int(value)

    codes = [symbols['D', i] for i in range(m)]
    heights = [integer(span+lock+25+Fraction(2*s+3, 2*(q+1))) for s in range(q)]
    coefficients = [(integer(bias), tuple((symbols[parent], integer(weight)) for parent, weight in wires))
                    for bias, wires in rows.values()]
    assert len(rows) == 3*m+2*q+2+len(gates)
    return codes, heights, integer(span), coefficients


def compile_table(table):
    return compile_circuit(len(table), len(table[0]), *direct_decoder(table), direct=True)


def audit_decoder(table, gates, outputs):
    m, q = len(table), len(table[0])
    true_or_controls = 0
    for i, row in enumerate(table):
        for s, target in enumerate(row):
            values = {('I', j): i == j for j in range(m)}
            values.update({('M', j): j <= s for j in range(q)})
            values.update({('N', j): j > s for j in range(1, q)})
            for name, kind, parents in gates:
                occupancy = sum(values[parent] for parent in parents)
                if kind == 'or':
                    assert occupancy <= 1, (name, i, s, 'overlapping OR inputs')
                    values[name] = bool(occupancy)
                    true_or_controls += occupancy
                else:
                    values[name] = occupancy == 2
            assert [j for j, output in enumerate(outputs) if values[output]] == [target]
    return true_or_controls


def run():
    rng = Random(26403)
    direct = []
    for m, q in ((1, 1), (1, 3), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2)):
        direct.extend([flat[i*q:(i+1)*q] for i in range(m)]
                      for flat in product(range(m), repeat=m*q))
    bigger = []
    for m, q in ((3, 5), (4, 4), (5, 3), (7, 5), (4, 9), (8, 5)):
        bigger.extend([[rng.randrange(m) for _ in range(q)] for _ in range(m)]
                      for _ in range(2))

    def replay(table, decoder, direct_bound=False):
        gates, outputs = decoder(table)
        or_tests = audit_decoder(table, gates, outputs)
        m, q = len(table), len(table[0])
        compiled = compile_circuit(m, q, gates, outputs, direct=direct_bound)
        hardware = len(compiled[3])
        assert all(len(coefficients) <= 2 for _, coefficients in compiled[3])
        if direct_bound:
            assert hardware <= 4*m+2*m*q+3*q+1
            scale = lcm(m+1, 2*(q+1), len(gates)+1)
            assert compiled[2] == 26000*scale
            assert all(abs(c) <= 7890*scale for _, wires in compiled[3] for _, c in wires)
        return verify(table, lambda _: compiled), or_tests, hardware

    def batch(tables, decoder, direct_bound=False):
        outcomes = [replay(t, decoder, direct_bound) for t in tables]
        return dict(tables=len(tables), pulses=sum(row[0] for row in outcomes),
                    true_or_controls=sum(row[1] for row in outcomes),
                    maximum_switches=max(row[2] for row in outcomes))

    unary = lambda _: ([('empty', 'or', ()), ('unary1', 'or', (('I', 0),)),
                         ('unary2', 'or', ('unary1',))], [('I', 0)])
    special, unary_controls, _ = replay([[0, 0, 0]], unary)

    print(json.dumps({
        "status": "PASS",
        "exhaustive_direct": batch(direct, direct_decoder, True),
        "random_direct": batch(bigger, direct_decoder, True),
        "random_shannon_lupanov": batch(bigger, lookup),
        "empty_and_unary_or_with_root_output": {"pulses": special, "true_or_controls": unary_controls},
    }, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    run()
