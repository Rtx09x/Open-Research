

from itertools import permutations, product
import json
import random
from pathlib import Path

from pairwise_compiler import compile_pairwise


def one_witness(factors, states, rising):
    first,last = factors <= states[0], factors <= states[-1]
    if first and last:
        return None
    if not first and not last:
        return min(factors-states[-1 if rising else 0])
    a,b = next((a,b) for a,b in zip(states,states[1:]) if (factors <= a) != (factors <= b))
    bit, = a ^ b
    return bit


def check_boolean_controls():
    n = 5
    labels = set(range(n))
    subsets = [set(i for i,bit in enumerate(bits) if bit)
               for bits in product((0,1),repeat=n)]
    count = 0
    for initial in subsets:
        available = labels-initial
        for length in range(len(available)+1):
            for events in permutations(available,length):
                states = [initial]
                for bit in events:
                    states.append(states[-1] | {bit})
                for factors in subsets:
                    for rising,ordered in ((True,states),(False,states[::-1])):
                        selected = one_witness(factors,ordered,rising)
                        reduced = set() if selected is None else {selected}
                        assert [factors <= s for s in ordered] == [reduced <= s for s in ordered]
                        count += 1
    return count


def replay(device):
    biases,terms = device['biases'],device['terms']
    span,heights,codes = device['span'],device['heights'],device['codes']
    size = len(biases)

    def lower(bit,state):
        return biases[bit]+sum(coef for support,coef in terms[bit].items() if support <= state)

    def stable(state,drive):
        assert all(lower(bit,state)<drive if bit in state else drive<lower(bit,state)+span
                   for bit in range(size)), (state,drive)

    traces = {}
    for source,row in enumerate(device['table']):
        for command,(height,target) in enumerate(zip(heights,row)):
            state = codes[source]
            drive = 0
            stable(state,drive)
            rising,falling = [state],[]
            ascent,descent = [],[]
            while True:
                candidates = sorted((span+lower(bit,state),bit)
                                    for bit in range(size) if bit not in state)
                if not candidates or candidates[0][0]>height:
                    break
                level,bit = candidates[0]
                assert drive<level<height and all(level<other for other,_ in candidates[1:])
                state = state | {bit}
                stable(state,level)
                rising.append(state)
                ascent.append((bit,level))
                drive = level
            stable(state,height)
            falling.append(state)
            drive = height
            while True:
                candidates = sorted(((lower(bit,state),bit) for bit in state),reverse=True)
                if not candidates or candidates[0][0]<0:
                    break
                level,bit = candidates[0]
                assert 0<level<drive and all(other<level for other,_ in candidates[1:])
                state = state-{bit}
                stable(state,level)
                falling.append(state)
                descent.append((bit,level))
                drive = level
            stable(state,0)
            assert state == codes[target]
            traces[source,command] = dict(rise=rising,fall=falling,up=ascent,down=descent)
    return traces


def maximum_lower_witnesses(factors,biases,codes):
    if not factors:
        return set()
    high = max(factors,key=biases.__getitem__)
    if biases[high]>=0:
        return {high}
    return {max(factors-code,key=biases.__getitem__) for code in codes if factors-code}


def compress(device,traces,maximum_rule):
    old_terms = device['terms']
    targets = {j for j,polynomial in enumerate(old_terms) if polynomial}
    keep = targets.copy()
    m,q = len(device['codes']),len(device['heights'])
    conjunctions = [support-targets for row in old_terms for support in row]
    for factors in conjunctions:
        if maximum_rule:
            keep.update(maximum_lower_witnesses(factors,device['biases'],device['codes']))
            continue
        for i in range(m):
            legs = [(True,traces[i,q-1]['rise'])]
            legs.extend((False,traces[i,s]['fall']) for s in range(q))
            for rising,states in legs:
                bit = one_witness(factors,states,rising)
                if bit is not None:
                    keep.add(bit)
    while True:
        groups = {}
        for code in device['codes']:
            groups.setdefault(code & keep,[]).append(code)
        collision = next((values for values in groups.values() if len(values)>1),None)
        if collision is None:
            break
        keep.add(min(collision[0] ^ collision[1]))
    order = sorted(keep)
    indices = {old:new for new,old in enumerate(order)}

    def project(state):
        return frozenset(indices[j] for j in state & keep)

    biases,terms = [],[]
    for j in order:
        bias = device['biases'][j]
        polynomial = {}
        for support,value in old_terms[j].items():
            projected = project(support)
            if not projected:
                bias += value
            else:
                polynomial[projected] = polynomial.get(projected,0)+value
        biases.append(bias)
        terms.append({s:v for s,v in polynomial.items() if v})
    result = dict(device, biases=biases, terms=terms, codes=[project(c) for c in device['codes']])
    h = sum(map(len,old_terms))
    budget = m+1 if maximum_rule else 1+m*(q+1)
    assert len(order)<=budget*h+m-1
    assert sum(map(len,terms))<=h
    assert max((len(s) for row in terms for s in row),default=0)<=max(
        (len(s) for row in old_terms for s in row),default=0)
    fresh = replay(result)
    for key,trace in traces.items():
        for direction in ('up','down'):
            assert fresh[key][direction] == [(indices[bit],level)
                                             for bit,level in trace[direction] if bit in keep]
        for leg in ('rise','fall'):
            for state in trace[leg]:
                for original,reduced in indices.items():
                    assert all((support <= state) == (project(support) <= project(state))
                               for support in old_terms[original])
                    before = device['biases'][original]+sum(
                        value for support,value in old_terms[original].items() if support <= state)
                    after = biases[reduced]+sum(
                        value for support,value in terms[reduced].items() if support <= project(state))
                    assert before == after
    omitted_events = sum(bit not in keep for trace in traces.values()
                         for direction in ('up','down') for bit,_ in trace[direction])
    return len(device['biases'])-len(keep),omitted_events


def augmented(table,rng):
    base = compile_pairwise(table)
    scale = 4096
    n,q = base['n'],len(base['heights'])
    transient = [(4*j+1)*scale+offset*(scale//4) for j in range(q) for offset in (1,2,3)]
    frozen_off = [base['heights'][-1]*scale+1+i//2 for i in range(8)]
    frozen_on = [-scale-i for i in range(8)]
    biases = [scale*v for v in base['biases']]+transient+frozen_off+frozen_on
    terms = [{frozenset((k,)):scale*v for k,v in row.items()} for row in base['couplings']]
    terms.extend({} for _ in range(len(biases)-n))
    pulse_bits = list(range(n,n+len(transient)))
    off_bits = list(range(n+len(transient),n+len(transient)+8))
    on_bits = list(range(len(biases)-8,len(biases)))
    for support in [pulse_bits[:3], pulse_bits[-3:]+on_bits[:3], off_bits[:5], off_bits[:2], on_bits,
                    pulse_bits[1::2]+off_bits[-2:], pulse_bits[::2]+on_bits[-3:]]:
        target = rng.randrange(n)
        terms[target][frozenset(support)] = rng.choice((-1,1))
    return dict(biases=biases,terms=terms,span=scale*base['span'],
                heights=[scale*h for h in base['heights']],table=table,
                codes=[frozenset([i]+on_bits) for i in range(len(table))])


def signed_constant_examples():
    
    
    codes = [frozenset(i for i in range(4) if j & (1 << i)) for j in range(16)]
    table = [[j,j|3] for j in range(16)]
    return dict(biases=[-80,-85,-68,-68,0,200],
                terms=[{},{},{},{},{},{frozenset((0,1,2,3)):2,
                                        frozenset((0,1)):5,frozenset((0,4)):-3}],
                span=100,heights=[10,30],table=table,codes=codes)


def controls():
    rng = random.Random(44211)
    checked = check_boolean_controls()
    removed_bits = removed_events = 0
    instances = 0
    devices = []
    for m,q in ((2,1),(3,3),(5,4)):
        for _ in range(12):
            devices.append(augmented([[rng.randrange(m) for _ in range(q)] for _ in range(m)],rng))
    for m in (1,4,6):
        devices.append(dict(biases=[-20]*12,terms=[{} for _ in range(12)],span=100,
                            heights=[10,20,30],table=[[i]*3 for i in range(m)],
                            codes=[frozenset([i]) for i in range(m)]))
    devices.append(signed_constant_examples())
    new_removed_bits = new_removed_events = 0
    for device in devices:
        traces = replay(device)
        bits,events = compress(device,traces,maximum_rule=False)
        removed_bits += bits
        removed_events += events
        bits,events = compress(device,traces,maximum_rule=True)
        new_removed_bits += bits
        new_removed_events += events
        instances += 1
    return dict(status='PASS',conjunction_leg_checks=checked,strict_devices=instances,
                removed_bits=removed_bits,omitted_events=removed_events,
                sharper_rule_removed_bits=new_removed_bits,sharper_rule_omitted_events=new_removed_events)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('checks require assertions')
    result = json.dumps(controls(),indent=2)
    print(result)
    Path(__file__).with_name('factor_compression.json').write_text(result+'\n')
