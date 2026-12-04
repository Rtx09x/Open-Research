



from fractions import Fraction as F
from itertools import permutations,product
from pathlib import Path
import numpy as np,json,time,math,sympy as sp
from scipy.optimize import linprog
from reciprocal_toggle import matrix,ROOT

def traces(n,src,dst):
    base=src|dst;others=((1<<n)-1)^base
    for extras in range(1<<n):
        if extras&~others:continue
        peak=base|extras;ups=[i for i in range(n) if (peak^src)>>i&1];downs=[i for i in range(n) if (peak^dst)>>i&1]
        for up in permutations(ups):
            for down in permutations(downs):yield [list(up),list(down)]
def cert(A):
    for i,r in enumerate(A):
        if not any(r):return [[i,1]]
    A=np.array(A,dtype=int);v=A.shape[1]
    lp=linprog(np.zeros(len(A)),A_eq=np.vstack([A.T,np.ones(len(A),dtype=int)]),b_eq=np.r_[np.zeros(v),1],bounds=(0,None),method='highs')
    if not lp.success:raise ValueError(('no certificate',lp.message))
    ids=np.flatnonzero(lp.x>1e-10).tolist();M=sp.Matrix(np.vstack([A[ids].T,np.ones(len(ids),dtype=int)]).tolist());b=sp.Matrix([0]*v+[1]);y,params=M.gauss_jordan_solve(b)
    if params.rows:y=y.subs({t:0 for t in params})
    ys=[F(int(u.p),int(u.q)) for u in y];assert all(t>=0 for t in ys) and sum(ys)>0
    scale=math.lcm(*(t.denominator for t in ys));ints=[int(t*scale) for t in ys];g=math.gcd(*ints);ints=[x//g for x in ints]
    assert all(sum(A[i,j]*k for i,k in zip(ids,ints))==0 for j in range(v))
    return [[i,k] for i,k in zip(ids,ints) if k]
def main():
    start=time.monotonic();cache={};cases=[];n=3
    for src in range(1<<n):
        for dst in range(1<<n):
            if src==dst:continue
            for p0,p1 in product(traces(n,src,dst),traces(n,dst,src)):
                A,_=matrix(n,[src,dst],[p0,p1]);key=tuple(map(tuple,A))
                if key not in cache:cache[key]=cert(A)
                cases.append({'encoding':[src,dst],'traces':[p0,p1],'dual':cache[key]})
    out={'claim':'No strict aligned reciprocal common-span 3-switch toggle for any positive pulse height or span. Free encoding.','n':n,'cases':cases,'case_count':len(cases),'unique_systems':len(cache),'seconds':time.monotonic()-start}
    (ROOT/'results/reciprocal_three_switch_exclusions.json').write_text(json.dumps(out,separators=(',',':')));print({k:v for k,v in out.items() if k!='cases'},flush=True)
if __name__=='__main__':main()
