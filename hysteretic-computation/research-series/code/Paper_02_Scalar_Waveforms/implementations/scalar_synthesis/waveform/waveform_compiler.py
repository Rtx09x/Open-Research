#!/usr/bin/env python3


from fractions import Fraction
from random import Random


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def weight(mask):
    return bin(mask).count('1')


class Incompatible(ValueError):
    pass


def quotient(waveforms, table):
    m, q = len(table), len(waveforms)
    assert m and all(len(row)==q and all(0<=j<m for j in row) for row in table)
    raw = [tuple(map(Fraction, wave)) for wave in waveforms]
    assert all(wave and wave[0]==0 and wave[-1]==0 for wave in raw)
    levels = sorted({Fraction(0)} | {h for wave in raw for h in wave})
    index = {h:r for r,h in enumerate(levels)}
    zero = index[0]
    words = []
    for wave in raw:
        walk = [zero]
        for h in wave[1:]:
            r, s = walk[-1], index[h]
            if r != s:
                step = 1 if s>r else -1
                walk.extend(range(r+step,s+step,step))
        words.append(list(zip(walk,walk[1:])))

    layer = [zero]*m
    arrows = {}
    end_merges = []
    for i in range(m):
        for w,letters in enumerate(words):
            vertex = i
            for letter in letters:
                key = vertex, letter
                if key not in arrows:
                    arrows[key] = len(layer)
                    layer.append(letter[1])
                vertex = arrows[key]
            end_merges.append((vertex, table[i][w]))

    parent = list(range(len(layer)))
    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    def merge(v,w):
        assert layer[v] == layer[w]
        a,b = find(v),find(w)
        if a == b:
            return False
        parent[max(a,b)] = min(a,b)
        return True

    for a,b in end_merges:
        merge(a,b)
    changed = True
    while changed:
        options = {}
        changed = False
        for (v,letter),w in arrows.items():
            key = find(v),letter
            if key in options:
                changed = merge(options[key],w) or changed
            else:
                options[key] = w
    for i in range(m):
        for j in range(i+1,m):
            if find(i)==find(j):
                raise Incompatible(f'baseline roots {i} and {j} are forced equal')

    ordered = sorted({find(v) for v in range(len(layer))},key=lambda v:(layer[v],v))
    renaming = {v:i for i,v in enumerate(ordered)}
    root_classes = [renaming[find(i)] for i in range(m)]
    transitions = {(renaming[find(v)],letter):renaming[find(w)] for (v,letter),w in arrows.items()}
    return raw,levels,[layer[v] for v in ordered],root_classes,transitions


def compile_waveforms(waveforms,table):
    raw,levels,layer,roots,transitions = quotient(waveforms,table)
    n = 2*len(layer)
    supports = [3<<(2*v) for v in range(len(layer))]
    predecessors = [[] for _ in layer]
    for (v,(a,b)),w in transitions.items():
        lower,higher = (v,w) if a<b else (w,v)
        assert layer[lower]+1==layer[higher]
        predecessors[higher].append(lower)
    for y,parents in enumerate(predecessors):
        for x in parents:
            assert x<y
            supports[y] |= supports[x]
    assert len(set(supports))==len(supports)

    up,down = {},{}
    for (v,(a,b)),w in transitions.items():
        band = min(a,b)
        high = w if a<b else v
        first,last = 1<<(2*high),1<<(2*high+1)
        source,target = supports[v],supports[w]
        lower_mask,higher_mask = (source,target) if a<b else (target,source)
        assert lower_mask&higher_mask==lower_mask
        assert not lower_mask & (first|last)
        extra = (higher_mask^lower_mask) & ~(first|last)
        direction = up if a<b else down
        current = source
        for bit in [first,*bits(extra),last]:
            next_state = current^bit
            assert bool(next_state&bit)==(a<b)
            prescription = next_state,band
            assert current not in direction or direction[current]==prescription
            direction[current] = prescription
            current = next_state
        assert current==target
    assert all(down.get(y,(None,None))[0]!=x for x,(y,_) in up.items())
    span = levels[-1]-levels[0]+1
    return raw,levels,n,span,[supports[i] for i in roots],up,down


def verify(waveforms,table):
    raw,levels,n,span,baselines,up,down = compile_waveforms(waveforms,table)
    default_lower = levels[0]-Fraction(1,2)
    upper_edgetable = {}
    for source,(target,band) in up.items():
        l,h = levels[band:band+2]
        midpoint = (l+h)/2
        upper_edgetable[source,target] = midpoint+(h-midpoint)*Fraction(weight(source)+1,n+2)
    for source,(target,band) in down.items():
        l,h = levels[band:band+2]
        midpoint = (l+h)/2
        upper_edgetable[target,source] = l+(midpoint-l)*Fraction(weight(source)+1,n+2)+span

    def candidates(state):
        up_values,down_values = [],[]
        for j in range(n):
            bit = 1<<j
            other = state^bit
            if state&bit:
                U = upper_edgetable.get((other,state),default_lower+span)
                down_values.append((U-span,other))
            else:
                U = upper_edgetable.get((state,other),default_lower+span)
                up_values.append((U,other))
        return sorted(up_values),sorted(down_values,reverse=True)

    events,margin = replay(raw,baselines,table,candidates)
    return n,events,margin


def verify_pairwise(waveforms,table):
    from pair_clock import compile_machine

    raw,levels,layers,roots,transitions = quotient(waveforms,table)
    groups = [[v for v,k in enumerate(layers) if k==j] for j in range(len(levels))]
    assert all(groups)
    local = {v:i for group in groups for i,v in enumerate(group)}
    up,down = [],[]
    for k in range(len(levels)-1):
        up.append([local[transitions[v,(k,k+1)]] if (v,(k,k+1)) in transitions else 0
                   for v in groups[k]])
        down.append([local[transitions[v,(k+1,k)]] if (v,(k+1,k)) in transitions else 0
                     for v in groups[k+1]])
    span,bias,wires,codes = compile_machine(levels,list(map(len,groups)),up,down)
    n = len(bias)
    assert n==len(layers)+10*(len(levels)-1)
    baselines = [sum(1<<j for j in codes[layers[r]][local[r]]) for r in roots]
    wire_masks = [tuple((1<<j,v) for j,v in row.items()) for row in wires]

    def candidates(state):
        rises,falls = [],[]
        for i,row in enumerate(wire_masks):
            bit = 1<<i
            upper = bias[i]+sum(c for mask,c in row if state&mask)
            if state&bit:
                falls.append((upper-span,state^bit))
            else:
                rises.append((upper,state|bit))
        return sorted(rises),sorted(falls,reverse=True)

    events,margin = replay(raw,baselines,table,candidates)
    return n,events,margin


def replay(raw,baselines,table,candidates,record=None):
    field_margin = None
    total_events = 0

    def slack(value):
        nonlocal field_margin
        assert value>0
        field_margin = value if field_margin is None else min(field_margin,value)

    def stable(state, field):
        upwards,downwards = candidates(state)
        if upwards:
            slack(upwards[0][0]-field)
        if downwards:
            slack(field-downwards[0][0])
        return upwards,downwards

    for i,start in enumerate(baselines):
        for k,wave in enumerate(raw):
            state = start
            for leg,(legstart,legstop) in enumerate(zip(wave,wave[1:])):
                field = legstart
                rises,falls = stable(state,field)
                if legstart<legstop:
                    while rises and rises[0][0]<legstop:
                        (next_field,next_state),*rest = rises
                        slack(next_field-field)
                        if rest:
                            slack(rest[0][0]-next_field)
                        if record is not None:
                            record.append((i,k,leg,next_field,state^next_state,next_state))
                        field,state = next_field,next_state
                        total_events += 1
                        rises,_ = stable(state,field)
                elif legstart>legstop:
                    while falls and falls[0][0]>legstop:
                        (next_field,next_state),*rest = falls
                        slack(field-next_field)
                        if rest:
                            slack(next_field-rest[0][0])
                        if record is not None:
                            record.append((i,k,leg,next_field,state^next_state,next_state))
                        field,state = next_field,next_state
                        total_events += 1
                        _,falls = stable(state,field)
                stable(state,legstop)
            stable(state,Fraction(0))
            assert state == baselines[table[i][k]]
    return total_events,field_margin


def check_autonomous_projection():
    span = Fraction(6)
    autonomous = tuple(map(Fraction,(-5,-4,-3,-2,-1)))+(Fraction(-1,2),)
    original_factors = (1<<6)-1
    raw = [tuple(map(Fraction,(0,Fraction(23,4),Fraction(-9,4),Fraction(13,4),Fraction(-23,4),0))),
           tuple(map(Fraction,(0,Fraction(-11,4),Fraction(19,4),Fraction(-23,4),0)))]
    table = [(0,0),(0,0)]
    baselines = [1<<6,(1<<6)|(1<<5)]
    selected = (4,5,6)

    def project(word):
        return sum(1<<new for new,old in enumerate(selected) if word&(1<<old))

    def candidates_for(constants, factors):
        def candidates(state):
            rises,falls = [],[]
            levels = (*constants,Fraction(-20)+int(state&factors==factors))
            for i,lower in enumerate(levels):
                bit = 1<<i
                if state&bit:
                    falls.append((lower,state^bit))
                else:
                    rises.append((lower+span,state|bit))
            return sorted(rises),sorted(falls,reverse=True)
        return candidates

    original_trace,new_trace = [],[]
    old_events,_ = replay(raw,baselines,table,candidates_for(autonomous,original_factors),original_trace)
    new_events,_ = replay(raw,list(map(project,baselines)),table,candidates_for(autonomous[4:],3),new_trace)
    for *_,state in original_trace:
        assert (state&original_factors==original_factors) == (project(state)&3==3)
    assert [(i,j,k,h,project(bit),project(state)) for i,j,k,h,bit,state in original_trace if project(bit)] == new_trace
    assert new_events<old_events
    return old_events,new_events


if __name__ == '__main__':
    for waveforms,table in [([(0,1,0),(0,1,0,-1,0)],[(0,0),(0,1)]),
                            ([(0,1,2,0),(0,2,0)],[(0,1),(1,0)])]:
        try:
            quotient(waveforms,table)
        except Incompatible:
            pass
        else:
            raise AssertionError('incompatible waveform table passed')
    waveforms = [(0,1,0),(0,-1,0),(0,1,0,-1,0),(0,-1,0,1,0),(0,0)]
    table = [(1,2,2,0,0),(2,2,2,0,1),(0,2,2,0,2)]
    n,events,slack = verify(waveforms,table)
    print(f'Shared-prefix realization: {n} switches, {events} events, margin {slack}.')
    pairwise_n,pairwise_events,pairwise_margin = verify_pairwise(waveforms,table)
    print(f'Pairwise realization of same quotient: {pairwise_n} switches, {pairwise_events} events, margin {pairwise_margin}.')

    rng = Random(6528)
    levels = (Fraction(-3),Fraction(-1,2),Fraction(0),Fraction(4,3),Fraction(3))
    tests,events,pairwise_events = 0,0,0
    for _ in range(4):
        m,q = 2,4
        action = {(v,w):[rng.randrange(m) for _ in range(m)]
                  for v in range(len(levels)) for w in (v-1,v+1) if 0<=w<len(levels)}
        waves,outputs = [],[]
        for command in range(q):
            walk = [2]
            for _ in range(4+command):
                ends = [w for w in (walk[-1]-1,walk[-1]+1) if 0<=w<len(levels)]
                walk.append(rng.choice(ends))
            while walk[-1]!=2:
                walk.append(walk[-1]+(1 if walk[-1]<2 else -1))
            waves.append([levels[i] for i in walk])
            states = list(range(m))
            for a,b in zip(walk,walk[1:]):
                states = [action[a,b][x] for x in states]
            outputs.append(states)
        transitions = list(zip(*outputs))
        _,count,slack = verify(waves,transitions)
        _,pairwise_count,pairwise_slack = verify_pairwise(waves,transitions)
        assert slack>0 and pairwise_slack>0
        pairwise_events += pairwise_count
        tests += m*q
        events += count
    print(f'Rational signed multi-reversal replay: {tests} pulses, {events} table-model events, {pairwise_events} pairwise events; two infeasibility controls passed.')
    before,after = check_autonomous_projection()
    print(f'Few-terms projection preserved every surviving trigger level: {before} to {after} events.')
