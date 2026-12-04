


from fractions import Fraction as F
from pathlib import Path
from random import Random
import json
from compilers import compile_table
from unary_fanin1 import compile_unary
ROOT=Path(__file__).resolve().parents[1]
class AvalancheCycle(ValueError):pass

def pulse(rows,span,x,H,keep=False):
    n=len(rows);span=F(span);H=F(H);field=F(0);trace=[];counts=[];reverse=0
    def low(x):return [b+sum(w for j,w in deps if x>>j&1) for b,deps in rows]
    def enabled(x,h):return [i for i,l in enumerate(low(x)) if (h<=l if x>>i&1 else h>=l+span)]
    assert not enabled(x,0)
    for direction,end in [(1,H),(-1,F(0))]:
        seen_stable=set();steps=avals=0
        while True:
            assert not enabled(x,field)
            L=low(x);candidates=[(l+(span if direction==1 else 0),i) for i,l in enumerate(L) if bool(x>>i&1)==(direction<0)]
            if not candidates:break
            at,i=(min(candidates) if direction==1 else max(candidates))
            if direction*(at-end)>=0:break
            assert direction*(at-field)>0
            assert x not in seen_stable;seen_stable.add(x);field=at;avals+=1
            seen=set();size=0
            while True:
                e=enabled(x,field)
                if not e:break
                if x in seen:raise AvalancheCycle((field,x))
                seen.add(x);j=min(e);sign=-1 if x>>j&1 else 1;old=x;x^=1<<j;size+=1;steps+=1;reverse+=sign!=direction
                if keep:trace.append({'field':str(field),'node':j,'flip':sign,'leg':direction,'before':old,'after':x})
            assert size<=(1<<n)-1
        field=end;assert not enabled(x,field)
        assert avals<=(1<<n) and steps<=(1<<n)*((1<<n)-1)
        counts.append({'avalanches':avals,'flips':steps})
    return x,{'legs':counts,'reverse_flips':reverse,'trace':trace if keep else None}

def main():
    
    rows=[(1,[(1,10)]),(3,[])];end,report=pulse(rows,1,0,5,True);assert end==0 and report['reverse_flips']==2 and sum(k['flips'] for k in report['legs'])==6
    (ROOT/'results/reversing_avalanche_example.json').write_text(json.dumps({'rows':rows,'span':1,'start':0,'peak':5,'end':end,'report':report},indent=2))
    
    caught=False
    try:pulse([(0,[(1,4)]),(2,[(0,-4)])],1,0,5)
    except AvalancheCycle:caught=True
    assert caught
    R=Random(20261128);replayed=0
    for mode in ['original','fixed2','fixed3']:
        for _ in range(5):
            table=[[R.randrange(3) for s in range(2)] for i in range(3)]
            H=None if mode=='original' else [F(1),F(3,2) if mode=='fixed2' else F(10**6)]
            d=compile_table(table,mode,H)
            for i,x in enumerate(d['codes']):
                for s,H in enumerate(d['heights']):
                    end,rep=pulse(d['rows'],d['span'],x,H);assert end==d['codes'][table[i][s]] and rep['reverse_flips']==0;replayed+=1
    for _ in range(20):
        f=[R.randrange(8) for i in range(8)];d=compile_unary(f)
        for i,x in enumerate(d['codes']):
            end,rep=pulse(d['rows'],d['span'],x,d['heights'][0]);assert end==d['codes'][f[i]] and rep['reverse_flips']==0;replayed+=1
    sampled=settled=cycling=reverse=0
    for n in range(1,6):
        for _ in range(80):
            span=R.randrange(1,8);rows=[(F(R.randrange(-4,8))+F(1,2),[(j,R.randrange(-10,11)) for j in range(n) if j!=i]) for i in range(n)]
            for x in range(1<<n):
                L=[b+sum(w for j,w in deps if x>>j&1) for b,deps in rows]
                if any(0<=l if x>>i&1 else 0>=l+span for i,l in enumerate(L)):continue
                sampled+=1
                try:
                    y,r=pulse(rows,span,x,F(41,4));settled+=1;reverse+=r['reverse_flips']
                except AvalancheCycle:cycling+=1
    result={'explicit_reversing_example':'PASS','nonterminating_avalanche_rejection':'PASS','old_strict_pulses_replayed':replayed,'sampled_stable_starts':sampled,'settling_pulses':settled,'cycling_pulses_rejected':cycling,'sampled_reverse_flips':reverse,'status':'PASS'}
    (ROOT/'results/avalanche_checks.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=='__main__':main()
