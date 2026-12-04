#!/usr/bin/env python3


import argparse
import json
import sys
from fractions import Fraction
from itertools import permutations
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from check_waveform_witness import duplicate_free_object, verify


def require(condition, message):
    if not condition:
        raise ValueError(message)


def obstruct_two_targets(cycle):
    successor = dict(zip(cycle, cycle[1:] + cycle[:1]))
    feasible_shapes = 0
    for baselines in permutations(range(4), 3):
        for peaks in permutations(range(4), 3):
            if any((baselines[i] | baselines[successor[i]]) & ~peaks[i] for i in cycle):
                continue
            feasible_shapes += 1
            witnesses = [i for i in cycle if baselines[i] in (1, 2)
                         and baselines[successor[i]] == 0 and peaks[i] == baselines[i]]
            require(witnesses, "a two-target geometry escaped the fixed-bias deletion obstruction")
    require(feasible_shapes == 6, "unexpected number of compatible two-target shapes")
    return feasible_shapes


def minimum_grid_bits_from_heights(heights):
    denominators = [height.denominator for height in heights]
    require(all(not d & (d-1) for d in denominators), "heights must be dyadic")
    return max(d.bit_length()-1 for d in denominators)


def replay(document):
    waves = [tuple(map(Fraction, wave)) for wave in document['waveforms']]
    table = document['table']
    proof = document['lower_proof']
    cycle, cycle_command = proof['cycle'], proof['cycle_command']
    source = proof['return_source']
    slew = Fraction(document['clock']['slew'])
    settling = Fraction(document['clock']['settling'])
    require(slew > 0 and settling > 0, 'positive slew and settling are required')
    require(all(len(wave) == 3 and wave[0] == wave[2] == 0 for wave in waves),
            'all commands must be single positive pulses')
    heights = [wave[1] for wave in waves]
    require(heights[-1] == 1 and all(a < b for a, b in zip([0]+heights,heights)),
            'positive peaks must be strictly ordered and end at full scale')
    require(len(table) == 3 and sorted(cycle) == list(range(3)), 'expected a 3-cycle')
    require(all(table[i][cycle_command] == j for i,j in zip(cycle,cycle[1:]+cycle[:1])),
            'counter command does not contain the claimed cycle')
    require(all(row[-1] == source for row in table), 'last command does not reset to the stated source')

    
    shapes = obstruct_two_targets(cycle)
    required_switches = (2*len(cycle)-1).bit_length()
    outputs = [source]+table[source]
    changes = sum(a != b for a,b in zip(outputs,outputs[1:]))
    require(changes == 2 and outputs[-1] == source, 'expected two changes returning to the source')
    required_grid_bits = (len(waves)-1).bit_length()
    required_time = 2*heights[-1]/slew + 2*changes*settling
    lower = {'switches': required_switches, 'flips': changes, 'degree': 1, 'terms': 3}

    
    witness = document['witness']
    physical = verify(document, witness, **lower)
    require(physical['recorded_traces_checked'], 'the timing receipt needs replayed traces')
    require(physical['resources'] == lower, 'witness resource maxima disagree with the lower bounds')
    actual_grid_bits = minimum_grid_bits_from_heights(heights)
    require(actual_grid_bits == required_grid_bits, 'dyadic grid bit count is not minimal')
    times = []
    for i in range(len(table)):
        row = []
        for command, height in enumerate(heights):
            events = sum(len(leg) for leg in witness['traces'][i*len(waves)+command])
            row.append(2*height/slew + events*settling)
        times.append(row)
    worst_time = max(map(max, times))
    require(worst_time == required_time, 'witness does not attain the certified time lower bound')
    return {
        'status': 'independently verified optimum',
        'lower_bounds': dict(lower, grid_bits=required_grid_bits, worst_time=str(required_time)),
        'two_dependent_target_geometries_checked': shapes,
        'times_by_source_and_command': [[str(t) for t in row] for row in times],
        'physical_replay': physical,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=HERE / 'counter_reset.json')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    document = json.loads(args.input.read_text(encoding='utf-8'), object_pairs_hook=duplicate_free_object)
    receipt = json.dumps(replay(document), indent=2)+'\n'
    if args.output:
        args.output.write_text(receipt, encoding='utf-8')
    print(receipt, end='')


if __name__ == '__main__':
    main()
