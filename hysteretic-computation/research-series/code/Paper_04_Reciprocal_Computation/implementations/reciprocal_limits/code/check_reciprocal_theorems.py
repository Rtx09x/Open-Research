#!/usr/bin/env python3



from fractions import Fraction as Q
from itertools import combinations,permutations,product
from pathlib import Path
import json,time
ROOT=Path(__file__).resolve().parents[1]

def inequalities(n,enc,traces):
    edges=list(combinations(range(n),2));index={p:n+i for i,p in enumerate(edges)};dim=n+len(edges)+2
    zero=(0,)*dim;H=[0]*dim;H[-1]=1;H=tuple(H);D=[0]*dim;D[-2]=1;D=tuple(D);rows={D,H}
    def sub(a,b):return tuple(x-y for x,y in zip(a,b))
    def threshold(word,i,upper):
        row=[0]*dim;row[i]=1;row[-2]=int(upper)
        for j in range(n):
            if j!=i and word&(1<<j):row[index[tuple(sorted((i,j)))]]=1
        return tuple(row)
    def stable(word,drive):
        for i in range(n):
            if word&(1<<i):rows.add(sub(drive,threshold(word,i,False)))
            else:rows.add(sub(threshold(word,i,True),drive))
    assert len(enc)==len(traces)==2 and enc[0]!=enc[1]
    for source,(word,trace) in enumerate(zip(enc,traces)):
        assert len(trace)==2
        for rising,start,end,path in [(True,zero,H,trace[0]),(False,H,zero,trace[1])]:
            stable(word,start);previous=start
            for winner in path:
                assert 0<=winner<n and bool(word&(1<<winner))!=rising
                event=threshold(word,winner,rising)
                if rising:rows.update([sub(event,previous),sub(end,event)])
                else:rows.update([sub(previous,event),sub(event,end)])
                for other in range(n):
                    if other==winner or bool(word&(1<<other))==rising:continue
                    competing=threshold(word,other,rising)
                    rows.add(sub(competing,event) if rising else sub(event,competing))
                word^=1<<winner;stable(word,event);previous=event
            stable(word,end)
        assert word==enc[1-source]
    return sorted(rows)

def alternatives(n,source,target):
    for peak in range(1<<n):
        if source&peak!=source or target&peak!=target:continue
        up=[j for j in range(n) if (peak^source)&(1<<j)];down=[j for j in range(n) if (peak^target)&(1<<j)]
        for u,d in product(permutations(up),permutations(down)):yield (u,d)

def check_dual(rows,dual):
    assert dual and all(isinstance(i,int) and isinstance(v,int) and 0<=i<len(rows) and v>0 for i,v in dual)
    assert len({i for i,_ in dual})==len(dual)
    assert all(sum(rows[i][j]*v for i,v in dual)==0 for j in range(len(rows[0])))

def main():
    start=time.monotonic();data=json.loads((ROOT/'results/reciprocal_three_switch_exclusions.json').read_text());found={};rows_cache={}
    for case in data['cases']:
        enc=tuple(case['encoding']);paths=tuple(tuple(tuple(x) for x in t) for t in case['traces']);key=(enc,paths)
        assert key not in found
        rows=inequalities(3,enc,paths);check_dual(rows,case['dual']);found[key]=True;rows_cache[key]=rows
    expected={( (a,b),(p,q)) for a in range(8) for b in range(8) if a!=b for p,q in product(alternatives(3,a,b),alternatives(3,b,a))}
    assert expected==set(found) and len(expected)==2508
    
    attacked=False
    for case in data['cases']:
        if len(case['dual'])>1:
            dual=[x[:] for x in case['dual']];dual[0][1]+=1
            try:check_dual(inequalities(3,case['encoding'],case['traces']),dual)
            except AssertionError:attacked=True;break
    assert attacked
    fam=json.loads((ROOT/'results/reciprocal_toggle_family.json').read_text());rows=inequalities(4,fam['encoding'],fam['paths']);assert rows==[tuple(r) for r in fam['strict_inequality_matrix']]
    P,B,C=(list(map(Q,fam[k])) for k in ['strict_reference','boundary_equal_span','boundary_zero_span'])
    for row in rows:
        assert sum(a*b for a,b in zip(row,P))>0
        assert sum(a*b for a,b in zip(row,B))>=0
        assert sum(a*b for a,b in zip(row,C))>=0
    assert min(sum(a*b for a,b in zip(row,P)) for row in rows)==Q(1,32)
    out={'status':'PASS','all_ordered_encoding_trace_cases':len(expected),'family_comparisons':len(rows),'mutated_dual_rejected':True,'seconds':time.monotonic()-start}
    (ROOT/'results/reciprocal_independent_check.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
if __name__=='__main__':main()
