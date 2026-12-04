#!/usr/bin/env python3
"""Exact exclusion of minimum joint-support codes at radii two and three."""
from fractions import Fraction as Q
from math import prod, isqrt
from collections import Counter
from itertools import accumulate
import json

def compositions_at_most(k, budget):
    if k==0:
        yield ()
    else:
        for x in range(budget+1):
            for y in compositions_at_most(k-1,budget-x):
                yield (x,)+y

def fall(n,k): return prod(range(n-k+1,n+1))
def root_bounds(x, bits=120):
    scale=1<<bits
    a=isqrt((x.numerator*scale**2)//x.denominator)
    return Q(a,scale),Q(a+1,scale)
def divdiff(xs,ys):
    levels=[ys]
    for k in range(1,len(xs)):
        last=levels[-1]
        levels.append([(last[i+1]-last[i])/(xs[i+k]-xs[i]) for i in range(len(last)-1)])
    return [u[0] for u in levels]

def obstruction(n,t,w, groups):
    p=[Q(1,prod(abs(a-b) for b in w if a!=b)) for a in w]
    # Common normalization cancels from all homogeneous tests.
    for (parity,s),edges in groups.items():
        if s>2*t: continue
        h=2*t-s; deg=len(edges)-h-2
        xs=[w[i] for i in edges]
        A2=[p[i]*p[i+1]*fall(n-w[i],s)*fall(w[i]+s,s) for i in edges]
        mu_inv=[prod(a-b for b in xs if a!=b) for a in xs]
        B=[v*u*u for v,u in zip(A2,mu_inv)]
        coeff=divdiff(xs,B)
        if any(coeff[2*deg+1:]): return 'polynomial_degree'
        if deg==1 and len(xs)>=3:
            a=coeff[2]; b=coeff[1]-a*(xs[0]+xs[1]); c=coeff[0]-coeff[1]*xs[0]+a*xs[0]*xs[1]
            if a<0 or (a==0 and b!=0) or (a>0 and b*b>4*a*c): return 'nonnegative_quadratic'
        if h==0:
            roots=[root_bounds(a) for a in A2]; j=max(range(len(A2)),key=A2.__getitem__)
            if roots[j][0]>sum(x[1] for k,x in enumerate(roots) if k!=j): return 'polygon'
    return None

def check(t,upper):
    base=[t+1+i%2 for i in range(2*t+1)]
    rows=[]
    for n in range(sum(base),upper):
        skipped=0; verdicts=Counter(); survivors=[]
        for ex in compositions_at_most(len(base),n-sum(base)):
            gaps=[a+b for a,b in zip(base,ex)]; groups={}
            for i,s in enumerate(gaps): groups.setdefault((i%2,s),[]).append(i)
            if any(s<=2*t and len(v)<2*t-s+2 for (_,s),v in groups.items()):
                skipped+=1;continue
            for off in range(n-sum(gaps)+1):
                w=[off]+[off+i for i in accumulate(gaps)]
                why=obstruction(n,t,w,groups)
                if why is None: survivors.append(w)
                else: verdicts[why]+=1
        rows.append({'n':n,'gap_rank_pruned':skipped,'exclusions':dict(verdicts),'survivors':survivors})
        assert not survivors,(t,n,survivors[:4])
    return rows
if __name__=='__main__':
    print(json.dumps({'t2':check(2,21),'t3':check(3,43)},indent=2))
