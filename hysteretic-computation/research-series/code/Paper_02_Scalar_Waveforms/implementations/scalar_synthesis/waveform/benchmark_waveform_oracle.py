#!/usr/bin/env python3


import argparse
import itertools
import json
import platform
import statistics
import time
from fractions import Fraction
from pathlib import Path

from autonomous_rule_checks import count_embeddings, span_samples
from waveform_oracle import solve


SWAP = ([[0,1,0]],[[1],[0]])
PREFIX_RESET = ([[0,1,0],[0,1,0,'1/2',0]],[[0,1],[1,1]])
CASES = [
    ('three-switch swap, two terms (infeasible)',SWAP,
     {'switches':3,'degree':1,'terms':2},'infeasible within requested caps',None),
    ('three-term interacting swap (exact minimum)',SWAP,
     {'switches':3,'degree':1,'terms':3},'feasible',3),
    ('shared-prefix identity/reset (exact minimum)',PREFIX_RESET,
     {'switches':3,'degree':1,'terms':4,'flips':3,'max_systems':12000},'feasible',3),
    ('three-state counter/reset on two heights (exact minimum)',
     ([[0,50,0],[0,70,0]],[[1,0],[2,0],[0,0]]),
     {'switches':3,'degree':1,'terms':6,'flips':2,'max_systems':4000},'feasible',3),
]


def benchmark(repetitions):
    measured = []
    for name,(waves,table),caps,expected,minimum in CASES:
        elapsed = {True:[],False:[]}
        receipts = {}
        for repeat in range(repetitions):
            for optimized in ((False,True) if repeat%2==0 else (True,False)):
                start = time.perf_counter()
                answer = solve(waves,table,**caps,optimize=optimized)
                elapsed[optimized].append(time.perf_counter()-start)
                fields = {key:value for key,value in answer.items()
                          if key in ('status','minimum_switches','reason','lower_bounds',
                                     'linear_systems','exact_eliminations','trace_order_pruned',
                                     'support_order_pruned','winner_conflicts','symmetry_pruned',
                                     'matched_leg_contexts')}
                if 'witness' in answer:
                    fields['witness_resources'] = answer['witness']['resources']
                assert optimized not in receipts or receipts[optimized]==fields
                receipts[optimized] = fields
        assert receipts[True]['status']==expected and receipts[True].get('minimum_switches')==minimum
        if receipts[False]['status']!='inconclusive':
            assert receipts[False]['status']==expected and receipts[False].get('minimum_switches')==minimum
        else:
            assert 'max_systems' in caps
        for mode in (False,True):
            receipts[mode].update(median_seconds=statistics.median(elapsed[mode]),
                                  measured_seconds=elapsed[mode])
        measured.append(dict(case=name,cap=caps,baseline=receipts[False],optimized=receipts[True],
                             elapsed_ratio=receipts[False]['median_seconds']/receipts[True]['median_seconds']))
    return measured


def parity_controls():
    comparisons = 0
    wave_sets = (
        [[0,1,0],[0,1,-1,0]],
        [[0,1,-1,0],[0,2,-1,0]],
        [[0,3,1,2,0],[0,2,1,0]],
    )
    for waves in wave_sets:
        rational = [tuple(map(Fraction,wave)) for wave in waves]
        spans = span_samples(rational)
        for flat in itertools.product(range(2),repeat=4):
            table = [list(flat[:2]),list(flat[2:])]
            reference = any(count_embeddings(rational,table,span,1) for span in spans)
            new = solve(waves,table,switches=1,degree=0,optimize=True)
            assert (new['status']=='feasible')==reference, (waves,table,new)
            comparisons += 1
    for wave in ([0,1,-1,0],[0,-1,3,0],[0,3,1,0]):
        for flat in itertools.product(range(2),repeat=2):
            table = [[value] for value in flat]
            query = dict(switches=2,degree=1,flips=1)
            old = solve([wave],table,**query,optimize=False)
            new = solve([wave],table,**query,optimize=True)
            assert (old['status'],old.get('minimum_switches')) == (new['status'],new.get('minimum_switches'))
            comparisons += 1
    return comparisons


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repetitions',type=int,default=5)
    parser.add_argument('--write',action='store_true',help='write waveform_oracle_benchmark.json')
    args = parser.parse_args()
    assert args.repetitions>0
    result = dict(machine=platform.machine(),system=platform.system(),python=platform.python_version(),
                  repetitions=args.repetitions,benchmarks=benchmark(args.repetitions),
                  parity_controls=parity_controls())
    formatted = json.dumps(result,indent=2)+'\n'
    if args.write:
        Path(__file__).with_name('waveform_oracle_benchmark.json').write_text(formatted)
    print(formatted,end='')
