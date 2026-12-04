


from __future__ import annotations
from fractions import Fraction as Q
from itertools import permutations
from compact_reciprocal import Device
from new_simulator import ExactDevice


def device_from_cell(spec: dict, vector: list[str]) -> Device:
    if spec['q'] != 0:
        raise ValueError('A parameter-only cell, with q=0, is required')
    x=list(map(Q,vector)); n=spec['n']; W=[{} for _ in range(n)]
    for t,(i,j) in enumerate(spec['edges']):
        if x[n+t]: W[i][j]=W[j][i]=x[n+t]
    return Device((),[f'x{i}' for i in range(n)],x[:n],W,x[spec['delta']],[],[],{})


def response_catalogue(dev: Device) -> dict:
    n=len(dev.a); thresholds={Q(0)}; baselines=[]
    for mask in range(1<<n):
        lo=[dev.a[i]+sum(w for j,w in row.items() if mask>>j&1) for i,row in enumerate(dev.W)]
        for v in lo:
            if v>0: thresholds.add(v)
            if v+dev.delta>0: thresholds.add(v+dev.delta)
        if all(lo[i]<0 if mask>>i&1 else lo[i]+dev.delta>0 for i in range(n)):
            baselines.append(mask)
    cuts=sorted(thresholds)
    intervals=[(cuts[j],cuts[j+1]) for j in range(len(cuts)-1)]+[(cuts[-1],cuts[-1]+2)]
    heights=[(a+b)/2 for a,b in intervals]
    d=Device((),dev.names,dev.a,dev.W,dev.delta,heights,[],{})
    engine=ExactDevice(d); response=[]; events=0; valid=0
    for s in range(len(heights)):
        row=[None]*(1<<n)
        for mask in baselines:
            try: out=engine.pulse(mask,s)
            except AssertionError: continue
            row[mask]=out['mask'];events+=out['events'];valid+=1
        response.append(tuple(row))
    
    
    seen={}; maps=[]; kept=[]; ranges=[]
    for row,h,interval in zip(response,heights,intervals):
        if row not in seen:
            seen[row]=len(maps); maps.append(row);kept.append(h);ranges.append(interval)
    return {'baselines':tuple(baselines),'maps':tuple(maps),'heights':tuple(kept),
            'intervals':tuple(ranges),'raw_intervals':len(heights),'valid_pulses':valid,'events':events}


def table_check(table):
    t=tuple(tuple(row) for row in table)
    if not t or not t[0]: raise ValueError('Nonempty command table required')
    m=len(t[0])
    if any(len(row)!=m or any(type(x) is not int or not 0<=x<m for x in row) for row in t):
        raise ValueError('Invalid transition table')
    return t


def compatible_commands(table, encoding, catalogue):
    chosen=[]
    for row in table:
        desired=tuple(encoding[y] for y in row)
        options=[j for j,p in enumerate(catalogue['maps']) if tuple(p[x] for x in encoding)==desired]
        if not options: return None
        chosen.append(options[0])
    return tuple(chosen)


def embed_exhaustive(table, catalogue):
    t=table_check(table);m=len(t[0])
    if m>len(catalogue['baselines']):return None
    for enc in permutations(catalogue['baselines'],m):
        commands=compatible_commands(t,enc,catalogue)
        if commands is not None:return {'encoding':enc,'command_intervals':commands}
    return None


def embed_cycle_anchored(table, catalogue, anchor=0):
    t=table_check(table);m=len(t[0]);order=[];x=0
    for _ in range(m):
        if x in order:raise ValueError('Anchor is not a full cycle')
        order.append(x);x=t[anchor][x]
    if x!=0 or len(set(order))!=m:raise ValueError('Anchor is not a full cycle')
    base=set(catalogue['baselines'])
    for p in catalogue['maps']:
        for root in catalogue['baselines']:
            e=[None]*m;seen=set();v=root;bad=False
            for state in order:
                if v not in base or v in seen:bad=True;break
                e[state]=v;seen.add(v);v=p[v]
            if bad or v!=root:continue
            commands=compatible_commands(t,e,catalogue)
            if commands is not None:return {'encoding':tuple(e),'command_intervals':commands}
    return None


def distinct_heights(indices, catalogue):
    counts={i:indices.count(i) for i in set(indices)};used={};out=[]
    for i in indices:
        used[i]=used.get(i,0)+1;lo,hi=catalogue['intervals'][i]
        out.append(lo+(hi-lo)*Q(used[i],counts[i]+1))
    return tuple(out)


def all_logical_map_libraries(catalogue,m):
    if m>len(catalogue['baselines']):return set()
    libraries=set()
    for enc in permutations(catalogue['baselines'],m):
        reverse={v:i for i,v in enumerate(enc)};library=set()
        for p in catalogue['maps']:
            out=[p[v] for v in enc]
            if all(y in reverse for y in out):library.add(tuple(reverse[y] for y in out))
        libraries.add(frozenset(library))
    return libraries
