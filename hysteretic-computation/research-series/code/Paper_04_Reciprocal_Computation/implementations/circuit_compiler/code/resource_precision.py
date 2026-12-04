
from __future__ import annotations
from math import log2,ceil

def capacity_log2(n:int,q:int,choices:int)->float:
    if n<1 or q<2 or choices<1:raise ValueError('n>=1, q>=2, choices>=1 required')
    e=n*(n-1)//2;p=n+q+1;s=n*(1<<n)+q+1;d=s*(s-1)//2
    return n+e*log2(choices)+log2(p+1)+p*log2(d)

def necessary_bits_per_edge(m:int,q:int,n:int)->float:
    if m<2 or q<2 or n<2:raise ValueError('m,q,n must be >=2')
    e=n*(n-1)//2
    residual=m*(q-1)*log2(m)-capacity_log2(n,q,1)
    return max(0.0,residual/e)

def robust_grid_choices(range_bound,absolute_error):
    if range_bound<0 or absolute_error<=0:raise ValueError('R>=0 and error>0 required')
    return ceil(2*range_bound/absolute_error)+1

if __name__=='__main__':
    import json
    from fractions import Fraction
    from pathlib import Path
    for n in range(2,30):
        assert capacity_log2(n,2,4)>=capacity_log2(n,2,2)
        assert capacity_log2(n+1,2,2)>=capacity_log2(n,2,2)
    assert robust_grid_choices(Fraction(1),Fraction(1,100))==201
    
    r={'status':'PASS','example':{'logical_states':1<<20,'commands':2,'hypothetical_switch_budget':1024,
        'necessary_log2_number_of_edge_choices':necessary_bits_per_edge(1<<20,2,1024)},
       'qualification':'Worst-case necessary conditions only. No sufficiency or exact-minimum conclusion.'}
    out=Path(__file__).resolve().parents[1]/'results/precision_bound_checks.json'
    out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
