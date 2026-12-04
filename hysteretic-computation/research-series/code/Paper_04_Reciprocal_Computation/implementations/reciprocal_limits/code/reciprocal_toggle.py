
from pathlib import Path
from fractions import Fraction as F
import itertools,sys,json
import numpy as np
from scipy.optimize import linprog
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'code/vendor'))
from trace_rows import trace_constraints
sys.path.insert(0,str(ROOT/'code/vendor'))
from reference_checker import verify

def matrix(n,enc,paths):
    pairs=list(itertools.combinations(range(n),2));idx={p:n+j for j,p in enumerate(pairs)};d=n+len(pairs)+2;rows=[]
    def vec(sym):
        v=[0]*d
        if isinstance(sym,F):
            if sym==2:v[-1]=1
            elif sym!=0:raise ValueError(sym)
            return v
        state,i,up=sym;v[i]=1;v[-2]=int(up)
        for j in range(n):
            if j!=i and state>>j&1:v[idx[tuple(sorted((i,j)))]]=1
        return v
    for code,path in zip(enc,paths):
        cs,_=trace_constraints(code,[(F(0),F(2)),(F(2),F(0))],tuple(tuple(1<<j for j in leg) for leg in path),n)
        for a,b in cs:rows.append(tuple(y-x for x,y in zip(vec(a),vec(b))))
    row=[0]*d;row[-2]=1;rows.append(tuple(row));row=[0]*d;row[-1]=1;rows.append(tuple(row))
    return sorted(set(rows)),pairs

def family():
    n=4;enc=[0,1];paths=[[[3,0,1],[3,1]],[[2,1],[0,1,2]]]
    A,pairs=matrix(n,enc,paths)
    
    P=list(map(F,['-1/32','3/32','1/32','-1/16','1/8','1/8','11/32','-1/32','3/4','29/32','1','2']))
    B1=[F(0)]*10+[F(1),F(1)]
    B2=[F(0)]*9+[F(1),F(0),F(1)]
    slacks=[]
    for r in A:
        sp=sum(x*y for x,y in zip(r,P));s1=sum(x*y for x,y in zip(r,B1));s2=sum(x*y for x,y in zip(r,B2))
        assert sp>0 and s1>=0 and s2>=0,(r,sp,s1,s2)
        slacks.append(list(map(str,[sp,s1,s2])))
    assert min(F(s[0]) for s in slacks)==F(1,32)
    out={'n':n,'encoding':enc,'paths':paths,
         'order':['a'+str(i) for i in range(n)]+['w%d_%d'%ij for ij in pairs]+['Delta','H'],
         'strict_reference':list(map(str,P)),'boundary_equal_span':list(map(str,B1)),'boundary_zero_span':list(map(str,B2)),
         'formula':'lambda=min(Delta,H-Delta); theta=lambda*P+(Delta-lambda)*B1+(H-Delta-lambda)*B2',
         'strict_inequality_matrix':A,'slacks':slacks,
         'status':'ALL_COMPARISONS_POSITIVE_FOR_H_GREATER_THAN_DELTA_GREATER_THAN_ZERO'}
    results=[]
    samples=[(F(1),F(1,10**k)) for k in range(1,10)]+[(F(1),F(10**k)) for k in range(8)]+[(F(1,7),F(4,11)),(F(10**6),F(1,10**6))]
    for D,e in samples:
        lam=min(D,e);theta=[lam*x+(D-lam)*y+(e-lam)*z for x,y,z in zip(P,B1,B2)]
        w={'n':n,'span':str(D),'biases':list(map(str,theta[:n])),'encoding':enc,
           'terms':[[i,1<<j,str(theta[n+k])] for k,(i,j) in enumerate(pairs) if theta[n+k]!=0]+[[j,1<<i,str(theta[n+k])] for k,(i,j) in enumerate(pairs) if theta[n+k]!=0]}
        problem={'table':[[1],[0]],'waveforms':[['0',str(D+e),'0']]};r=verify(problem,w)
        assert F(r['minimum_strict_margin'])>=lam/32
        results.append({'Delta':str(D),'H':str(D+e),'lambda':str(lam),'replay':r})
    out['exact_replays']=results
    (ROOT/'results/reciprocal_toggle_family.json').write_text(json.dumps(out,indent=2))
    print(json.dumps({'rows':len(A),'replays':len(results),'minimum_reference_slack':'1/32','status':out['status']},indent=2))
    return out
if __name__=='__main__':family()
