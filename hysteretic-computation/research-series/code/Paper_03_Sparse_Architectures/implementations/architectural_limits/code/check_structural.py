
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,random
from core import *
ROOT=Path(__file__).resolve().parents[1]

def dag_checks():
    rng=random.Random(20261129);tested=0;wordtests=0;eventcount=0;depthmax=0
    
    for n in range(1,6):
        for sample in range(350):
            a=[F(rng.randint(-22,14),5)+F(i+1,997) for i in range(n)]
            W=[[F(rng.randint(-8,8),3) if j<i and rng.random()<.5 else F(0)
                for j in range(n)] for i in range(n)]
            depth=[0]*n
            for i in range(n):depth[i]=max([depth[j]+1 for j in range(i) if W[i][j]]+[0])
            D=max(depth);span=F(4)
            commands=[(0,F(9,2),0),(0,F(3),F(-2),0)]
            states=[]
            for x in range(1<<n):
                try:check_stable(a,W,span,x,F(0));states.append(x)
                except InvalidTrace:pass
            if not states:continue
            local=[]
            try:
                for command in commands:
                    outs=[]
                    for x in states:
                        y,events=waveform(a,W,span,x,command)
                        outs.append(states.index(y));eventcount+=len(events)
                    local.append(tuple(outs))
            except (InvalidTrace,ValueError):continue
            for l in range(1,4):
                for word in product(range(len(local)),repeat=l):
                    f=tuple(range(len(states)))
                    for c in word:f=compose(local[c],f)
                    assert power(f,D+1)==power(f,D+2),(n,a,W,word,D)
                    wordtests+=1
            tested+=1;depthmax=max(depthmax,D)
    assert tested>50
    return {'status':'PASS','networks_with_closed_strict_state_sets':tested,
      'word_exponent_tests':wordtests,'largest_graph_depth':depthmax,
      'scope':'random finite strict controls; all-size result is proved separately'}

def energy_checks():
    rng=random.Random(9123);identities=0;decreases=0
    for n in range(1,6):
        for rep in range(24):
            d=tuple(F(rng.randint(1,7)) for _ in range(n))
            S=[[F(0) for j in range(n)] for i in range(n)]
            for i in range(n):
                for j in range(i):S[i][j]=S[j][i]=F(rng.randint(-4,4))
            W=[[S[i][j]/d[i] for j in range(n)] for i in range(n)]
            found=symmetrizer(W);assert found is not None
            a=[F(rng.randint(-4,4)) for _ in range(n)];span=F(4);hc=F(1)
            for x in range(1<<n):
                for i in range(n):
                    xi=-1 if x>>i&1 else 1;y=x^(1<<i)
                    delta=weighted_energy(a,W,span,d,y,hc)-weighted_energy(a,W,span,d,x,hc)
                    assert delta==d[i]*xi*(lower(a,W,x,i)+span/2-hc)
                    identities+=1
                    for h in (F(0),F(1),F(2)):
                        enabled=(lower(a,W,x,i)+span<=h if xi==1 else h<=lower(a,W,x,i))
                        if enabled:assert delta<0;decreases+=1
    
    asymmetric=((F(0),F(2)),(F(1),F(0)))
    assert symmetrizer(asymmetric)==(F(1),F(2))
    inconsistent=((F(0),F(2),F(1)),(F(1),F(0),F(2)),(F(2),F(1),F(0)))
    assert symmetrizer(inconsistent) is None
    assert symmetrizer(((F(0),F(1)),(F(0),F(0)))) is None
    return {'status':'PASS','exact_flip_identities':identities,
      'enabled_flip_decrease_checks':decreases,'asymmetric_example_weights':[1,2],
      'invalid_cycle_and_one_way_controls_rejected':True}

def partitions(n):
    def rec(a):
        if len(a)==n:yield tuple(a);return
        for k in range(max(a,default=-1)+2):yield from rec(a+[k])
    yield from rec([])

def congruences(table):
    n=len(table);q=len(table[0]);out=[]
    for p in partitions(n):
        if all(p[table[i][c]]==p[table[j][c]] for i in range(n) for j in range(i)
               if p[i]==p[j] for c in range(q)):
            out.append(p)
    return out

def algebra_checks():
    
    c5=tuple(((i+1)%5,) for i in range(5))
    s3=((1,1),(2,0),(0,2))
    c4=tuple(((i+1)%4,) for i in range(4))
    assert len(congruences(c5))==2
    assert len(congruences(s3))==2
    assert len(congruences(c4))==3
    
    a=(F(-3),F(-2));W=((F(0),F(1)),(F(1),F(0)));span=F(5)
    table=[];trace=[]
    for x in range(4):
        row=[]
        for H in (F(5,2),F(9,2)):
            y,e=waveform(a,W,span,x,(0,H,0));row.append(y)
            trace.append({'start':x,'peak':str(H),'finish':y,
                          'events':[[s,i,k,str(h),t] for s,i,k,h,t in e]})
        table.append(row)
    assert table==[[1,3],[1,3],[2,3],[3,3]]
    (ROOT/'results/two_switch_saving.json').write_text(json.dumps({'bias':[-3,-2],
      'W':[[0,1],[1,0]],'span':5,'peaks':['5/2','9/2'],'table':table,
      'traces':trace,'minimum_switches':2,'independent_minimum':3},indent=2))
    return {'status':'PASS','C5_congruences':2,'S3_action_congruences':2,
       'C4_congruences':3,'two_switch_example_pulses':len(trace)}

if __name__=='__main__':
    results={'dag':dag_checks(),'weighted_reciprocity':energy_checks(),'algebra':algebra_checks()}
    (ROOT/'results/structural_checks.json').write_text(json.dumps(results,indent=2))
    print(json.dumps(results,indent=2))
