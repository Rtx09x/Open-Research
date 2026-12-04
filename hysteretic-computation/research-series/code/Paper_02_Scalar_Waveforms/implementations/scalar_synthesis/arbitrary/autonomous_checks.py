#!/usr/bin/env python3


from argparse import ArgumentParser
from collections import defaultdict
from itertools import permutations, product
from math import comb
import json
from pathlib import Path


def width(size):
    return (size - 1).bit_length()


def algebraic(table, m):
    return all(tuple(f[g[i]] for i in range(m)) == table[max(s, t)]
               for s, f in enumerate(table) for t, g in enumerate(table))


def pareto(points):
    result = []
    for n, activity in sorted(set(points)):
        if not result or activity < result[-1][1]:
            result.append((n, activity))
    return tuple(result)


def algebraic_frontier(table, m, *, with_profiles=False):
    layers = [tuple(range(m))] + [tuple(sorted(set(f))) for f in table]
    fibers = []
    sizes = []
    for s, f in enumerate(table):
        branch = {y: tuple(x for x in layers[s] if f[x] == y) for y in layers[s+1]}
        assert all(y in xs for y,xs in branch.items())
        sizes.append(max(map(len, branch.values())))
        fibers.append(branch)
    terminal = width(len(layers[-1]))
    profiles = {}
    for widths in product(*(range(width(size), size) for size in sizes)):
        cost = dict.fromkeys(layers[0], 0)
        for stage_width, branch in zip(widths, fibers):
            weights = [k for k in range(1,stage_width+1) for _ in range(comb(stage_width,k))]
            updated = {}
            for y, children in branch.items():
                inherited = sorted((cost[x] for x in children if x != y), reverse=True)
                assert len(inherited) <= len(weights)
                updated[y] = max([cost[y]]+[d+w for d,w in zip(inherited,weights)])
            cost = updated
        best = max(cost.values())
        if widths == tuple(map(width, sizes)):
            minimum_full_width = terminal + sum(widths)
        profiles[(terminal,)+widths] = best
    previous = tuple(range(m))
    changes = [0]*m
    for f in table:
        changes = [num+int(before != after) for num,before,after in zip(changes,previous,f)]
        previous = f
    frontier = pareto((sum(profile), activity) for profile,activity in profiles.items())
    assert frontier[0][0] == minimum_full_width == terminal+sum(map(width,sizes))
    assert frontier[-1][1] == max(changes)
    return (frontier,profiles) if with_profiles else frontier


def simulate(start, height, upper, span, *, inclusive_peak=False, inclusive_zero=False):
    lower = tuple(u-span for u in upper)
    assert all(lower[i] < 0 if start & (1<<i) else upper[i] > 0 for i in range(len(upper)))
    x = start
    rises = [(u,i) for i,u in enumerate(upper) if not x & (1<<i)
             and (u < height or (inclusive_peak and u == height))]
    for drive, bit in sorted(rises):
        assert lower[bit] < drive
        x |= 1<<bit
    falls = [(l,i) for i,l in enumerate(lower) if x & (1<<i)
             and (l > 0 or (inclusive_zero and l == 0))]
    for drive, bit in sorted(falls, reverse=True):
        assert drive < height and drive < upper[bit]
        x ^= 1<<bit
    return x, len(rises), len(falls)


def device_outputs(upper, span, heights, **events):
    states = [s for s in range(1<<len(upper))
              if all(u-span < 0 if s & (1<<i) else u > 0 for i,u in enumerate(upper))]
    values = {s: tuple(simulate(s,h,upper,span,**events) for h in heights) for s in states}
    return states, values


def realized_tables(m, states, outputs):
    for encoding in permutations(states,m):
        decode = {s:i for i,s in enumerate(encoding)}
        
        
        if any(dest not in decode for s in encoding for dest,_,_ in outputs[s]):
            continue
        table = tuple(tuple(decode[column[0]] for column in command)
                      for command in zip(*(outputs[s] for s in encoding)))
        events = [(up,down) for s in encoding for _,up,down in outputs[s]]
        yield table, max((max(up,down) for up,down in events),default=0), any(down for _,down in events)


def model_tables(m,q):
    found = defaultdict(set)
    costs = defaultdict(dict)
    total_devices = 0
    total_realizations = 0
    for n in range(m):
        stride = 2*n+5
        heights = tuple(stride*s for s in range(1,q+1))
        span = stride*(q+1)+1
        
        
        for stages in product(range(q+1),repeat=n):
            total_devices += 1
            upper = tuple(s*stride+2+i for i,s in enumerate(stages))
            profile = (stages.count(q),)+tuple(stages.count(s) for s in range(q))
            states, outputs = device_outputs(upper,span,heights)
            for table, activity, has_fall in realized_tables(m,states,outputs):
                assert not has_fall
                total_realizations += 1
                found[table].add((n,activity))
                costs[table][profile] = min(activity,costs[table].get(profile,n))
    return found,costs,total_devices,total_realizations


def compare_all_tables(m,q):
    actual, costs, devices, realizations = model_tables(m,q)
    n_tables = n_valid = n_tradeoffs = profile_checks = 0
    for f in product(range(m),repeat=m*q):
        table = tuple(f[s*m:(s+1)*m] for s in range(q))
        n_tables += 1
        valid = algebraic(table,m)
        assert (table in actual) == valid, (m,q,table,valid)
        if valid:
            n_valid += 1
            predicted, profiles = algebraic_frontier(table,m,with_profiles=True)
            for profile,activity in profiles.items():
                assert costs[table].get(profile) == activity, (m,q,table,profile,activity,costs[table])
                profile_checks += 1
            observed = pareto(actual[table])
            assert predicted == observed, (m,q,table,predicted,observed)
            n_tradeoffs += int(len(predicted)>1)
    identity = tuple(tuple(range(m)) for _ in range(q))
    assert pareto(actual[identity]) == ((width(m),0),)
    return dict(states=m,commands=q,tables=n_tables,realizable=n_valid,
                nontrivial_frontiers=n_tradeoffs,fixed_width_profiles_checked=profile_checks,physical_devices=devices,
                valid_device_encodings=realizations)


def compare_excursions():
    stats = defaultdict(int)
    heights = (4,8)
    levels = (-1,1,3,4,5,7,8,9,11,13)
    for include_peak,inclusive_zero in product((False,True), repeat=2):
        for n in range(3):
            for span in (3,5,9,13):
                for upper in product(levels,repeat=n):
                    stats['physical_devices'] += 1
                    states, outputs = device_outputs(upper,span,heights,inclusive_peak=include_peak,
                                                     inclusive_zero=inclusive_zero)
                    for m in range(1,min(4,len(states))+1):
                        for table, activity, has_fall in realized_tables(m,states,outputs):
                            assert algebraic(table,m)
                            frontier = algebraic_frontier(table,m)
                            assert any(n0<=n and b0<=activity for n0,b0 in frontier)
                            stats['valid_device_encodings'] += 1
                            stats['with_falling_excursions' if has_fall else 'upper_only'] += 1
                            if activity == 0:
                                assert all(f == tuple(range(m)) for f in table)
                                stats['without_any_event'] += 1
    assert stats['with_falling_excursions'] and stats['upper_only'] and stats['without_any_event']
    return dict(stats)


def check_asymmetric_subtrees():
    
    
    table = ((0,1,2,3,1,1,1),(0,0,0,0,0,0,0))
    predicted, profiles = algebraic_frontier(table,7,with_profiles=True)
    exhaustive = []
    for w1,w2 in product((2,3),repeat=2):
        masks1 = [(seq,tuple(bin(x).count('1') for x in seq))
                  for seq in permutations(range(1,1<<w1),3)]
        masks2 = [(seq,tuple(bin(x).count('1') for x in seq))
                  for seq in permutations(range(1,1<<w2),3)]
        best = w1+w2+1
        for label1,cost1 in masks1:
            for label2,cost2 in masks2:
                
                
                value = max(max(cost1)+cost2[0],max(cost2))
                if value < best:
                    best, chosen1, chosen2 = value, label1, label2
        assert best == profiles[(0,w1,w2)]
        zeros1 = (0,0,0,0)+chosen1
        zeros2 = (0,)+chosen2
        full = (1<<(w1+w2))-1
        codes = [full ^ (zeros1[i] | zeros2[table[0][i]]<<w1) for i in range(7)]
        decode = {code:i for i,code in enumerate(codes)}
        assert len(decode) == 7
        upper = tuple(range(2,2+w1))+tuple(range(22,22+w2))
        events = [[simulate(code,height,upper,50) for code in codes] for height in (20,40)]
        assert tuple(tuple(decode[dest] for dest,_,_ in row) for row in events) == table
        assert max(max(up,down) for row in events for _,up,down in row) == best
        exhaustive.append(dict(widths=[w1,w2], assignments=len(masks1)*len(masks2), minimum=best))
    assert predicted == ((4,3),(5,2))
    return dict(frontier=predicted,width_cases=exhaustive)


def run():
    cases = ((m,q) for m in range(1,5) for q in range(3))
    cases = list(cases)+[(1,3),(2,3),(3,3),(2,4)]
    result = dict(composition_and_pareto=[compare_all_tables(m,q) for m,q in cases],
                  excursions_and_endpoint_rules=compare_excursions())
    reset4 = ((0,0,0,0),)
    frontier = algebraic_frontier(reset4,4)
    assert frontier == ((2,2),(3,1))
    result['four_state_reset'] = frontier
    result['asymmetric_subtree_check'] = check_asymmetric_subtrees()
    result['review'] = dict(
        result='PASS',
        algebra='All four checks passed: composition, exact hardware, minimum unlimited-hardware activity, and fixed-width Pareto recurrence.',
        necessity='Variable encoded bits have positive upper and negative lower thresholds. They are prefix clocks or retainers. Stage labels of a baseline state depend only on its preceding image, and must be distinct within each fiber. Survivor images have all reached clock bits equal to one.',
        widths='Reserve the all-ones mask for the self child. Distinct nonzero zero-set masks for other children are otherwise unrestricted within each fiber. Minimax exchange pairs largest inherited costs with smallest distinct mask weights. The largest fiber can use a distinct singleton zero-set per child at width M_s-1.',
        excursions='Any autonomous falling event on a closure-preserving encoded pulse came from an initially off coordinate constant on all baseline codes. Excursions never improved hardware or activity. Boundary triggering options were tested separately.',
    )
    return result


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Write autonomous_checks.json beside this checker.')
    args = parser.parse_args()
    output = json.dumps(run(),indent=2)+'\n'
    if args.write:
        Path(__file__).with_name('autonomous_checks.json').write_text(output)
    print(output,end='')
