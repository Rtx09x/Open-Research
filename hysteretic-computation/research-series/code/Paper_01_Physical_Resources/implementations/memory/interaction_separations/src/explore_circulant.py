
from pathlib import Path
RESULTS = Path(__file__).resolve().parents[1] / "results"

from itertools import product, combinations
import json

def test(n, f, k):
    J = [[0 if i==j else f[(j-i-1)%n] for j in range(n)] for i in range(n)]
    lows=[sum(1<<i for i in c) for c in combinations(range(n),k)]
    highs=[sum(1<<i for i in c) for c in combinations(range(n),k+1)]
    def val(i,S):return sum(J[i][j] for j in range(n) if S>>j&1)
    U={};D={}
    for S in lows:
        vv=sorted((val(i,S),i) for i in range(n) if not S>>i&1)
        if len(vv)>1 and vv[0][0]==vv[1][0]:return
        U[S]=S|(1<<vv[0][1])
    if len(set(U.values()))!=len(lows):return
    for P in set(U.values()):
        vv=sorted(((val(i,P),i) for i in range(n) if P>>i&1),reverse=True)
        if vv[0][0]==vv[1][0]:return
        D[P]=P^(1<<vv[0][1])
    F={S:D[U[S]] for S in lows}
    cyc=[];S=lows[0]
    while S not in cyc:
        cyc.append(S);S=F[S]
    if S!=cyc[0] or len(cyc)!=len(lows):return
    
    alpha_lo=max(min(val(i,S) for i in range(n) if not S>>i&1) for S in lows)
    alpha_hi=min(val(i,P) for P in U.values() for i in range(n) if not P>>i&1)
    beta_lo=max(val(i,S) for S in lows for i in range(n) if S>>i&1)
    beta_hi=min(max(val(i,P) for i in range(n) if P>>i&1) for P in U.values())
    if alpha_lo>=alpha_hi or beta_lo>=beta_hi:return
    return {'n':n,'k':k,'f':list(f),'J':J,'cycle':cyc,'peaks':[U[S] for S in cyc], 'alpha_interval':[alpha_lo,alpha_hi],'beta_interval':[beta_lo,beta_hi]}

if __name__=='__main__':
    out=[]
    for n in (3,5):
        count=0
        for f in product(range(1,8),repeat=n-1):
            r=test(n,f,n//2)
            if r:
                count+=1
                if len([v for v in out if v['n']==n])<3:out.append(r);print(json.dumps(r),flush=True)
        print('n',n,'solutions',count,flush=True)
    with open(RESULTS / 'circulant_search.json','w') as f:json.dump(out,f,indent=2)
