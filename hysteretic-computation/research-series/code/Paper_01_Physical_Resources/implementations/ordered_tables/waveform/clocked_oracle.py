
import argparse
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

from waveform_oracle import solve, validate


def clock_rates(slew, settle, deadline):
    for value in (slew, settle, deadline):
        if value is not None and type(value) not in (int, str, Fraction):
            raise ValueError('clock parameters require exact integers or rational strings')
    slew, settle = Fraction(slew), Fraction(settle)
    deadline = None if deadline is None else Fraction(deadline)
    if min(slew, settle) <= 0 or (deadline is not None and deadline < 0):
        raise ValueError('use a positive slew and settling time and a nonnegative deadline')
    return slew, settle, deadline


def durations(witness, travel, settle):
    return [travel[i % len(travel)] + settle * sum(map(len, trace))
            for i, trace in enumerate(witness['traces'])]


def event_caps(travel, settle, deadline):
    return [(deadline - ramp) // settle for ramp in travel]


def fixed_waveforms(waveforms, table, slew, settle, *, deadline=None, switches=None,
                    flips=None, degree=None, terms=None, time_ceiling=None):
    slew, settle, deadline = clock_rates(slew, settle, deadline)
    if not waveforms: raise ValueError('at least one command is required')
    waves = validate(waveforms, table)
    travel = [sum((abs(b-a) for a,b in zip(wave,wave[1:])), Fraction(0))/slew for wave in waves]
    resources = dict(switches=switches, flips=flips, degree=degree, terms=terms)
    if any(v is not None and (type(v) is not int or v < 0) for v in resources.values()):
        raise ValueError('resource caps must be nonnegative integers')

    def decide(at):
        counts = event_caps(travel, settle, at)
        if min(counts) < 0: return None
        return solve(waves, table, command_events=counts, **resources).get('witness')

    if deadline is None:
        
        if time_ceiling is None:
            initial = solve(waves, table, **resources)
            if 'witness' not in initial: return {'status': 'infeasible', 'reason': initial['status']}
            upper = max(durations(initial['witness'], travel, settle))
        else:
            upper = time_ceiling
        lower = max(travel)
        times = sorted({ramp + settle*i for ramp, cap in zip(travel, event_caps(travel, settle, upper))
                        for i in range(cap+1) if ramp + settle*i >= lower})
        left, right = 0, len(times)
        while left < right:
            mid = (left + right) // 2
            if decide(times[mid]) is None: left = mid+1
            else: right = mid
        witness = None if left == len(times) else decide(times[left])
    else:
        witness = decide(deadline)
    if witness is None: return {'status':'infeasible', 'reason':'no design within the supplied caps'}
    times = durations(witness, travel, settle)
    q = len(waves)
    return {'status':'feasible', 'objective':('minimum worst-case time, then switches'
            if deadline is None else 'minimum switches under the deadline'),
            'table':table, 'slew':str(slew), 'settle':str(settle),
            'deadline':None if deadline is None else str(deadline),
            'waveforms':[[str(v) for v in wave] for wave in waves],
            'worst_time':str(max(times)),
            'times_by_source_command':[[str(t) for t in times[i*q:(i+1)*q]] for i in range(len(table))],
            'minimum_switches_at_objective':witness['n'], 'witness':witness}


def search(table, bits, slew, settle, *, deadline=None, switches=None, flips=None, degree=None, terms=None):
    if not table or not table[0] or type(bits) is not int or bits < 0:
        raise ValueError('provide a nonempty transition table and nonnegative integer bit budget')
    slew, settle, deadline = clock_rates(slew, settle, deadline)
    q = len(table[0])
    validate([[0,1,0]]*q, table)
    scale = 1 << bits
    if q > scale: return {'status':'infeasible', 'reason':'too few distinct digital command levels'}
    best, best_score = None, None
    caps = dict(switches=switches, flips=flips, degree=degree, terms=terms)
    for ticks in combinations(range(1,scale),q-1):
        heights = tuple(Fraction(i,scale) for i in (*ticks,scale))
        waves = [[0,h,0] for h in heights]
        ceiling = best_score[0] if best_score is not None and deadline is None else None
        result = fixed_waveforms(waves, table, slew, settle, deadline=deadline, time_ceiling=ceiling, **caps)
        if 'witness' not in result: continue
        n = result['witness']['n']
        score = (Fraction(result['worst_time']),n) if deadline is None else (n,)
        if best_score is None or score < best_score:
            best, best_score = result, score
            best['grid_bit_cap'] = bits
            best['bits_used'] = max(h.denominator.bit_length()-1 for h in heights)
    return best if best is not None else {'status':'infeasible','reason':'all permitted digital assignments excluded'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('spec', type=Path, help='JSON with table and, for fixed waveforms, waveforms')
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--bits', type=int, help='design ordered normalized positive command heights')
    group.add_argument('--fixed', action='store_true', help='use the original signed waveforms')
    parser.add_argument('--slew',required=True)
    parser.add_argument('--settle',required=True)
    parser.add_argument('--deadline')
    for name in ('switches','flips','degree','terms'):
        parser.add_argument('--'+name,type=int)
    options=vars(parser.parse_args())
    data=json.loads(options.pop('spec').read_text())
    fixed, bits = options.pop('fixed'), options.pop('bits')
    result = (fixed_waveforms(data['waveforms'],data['table'],**options) if fixed
              else search(data['table'], bits, **options))
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
