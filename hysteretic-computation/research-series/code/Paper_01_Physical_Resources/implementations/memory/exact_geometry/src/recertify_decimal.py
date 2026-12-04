


from itertools import combinations,product
from pathlib import Path
import json,time
from synthesis import Problem,verify_certificate

def candidate_maps():
    lo=sorted(sum(1<<j for j in a) for a in combinations(range(5),2))
    hi=sorted(sum(1<<j for j in a) for a in combinations(range(5),3))
    adj=[[p for p in hi if p&a==a] for a in lo]
    matches=[c for c in product(*adj) if len(set(c))==10]
    assert len(matches)==60
    for up in matches:
        if up[0]!=7:continue
        for reverse_down in matches:
            inv={p:i for i,p in enumerate(reverse_down)};f=[inv[p] for p in up]
            visited=set();x=0
            while x not in visited:visited.add(x);x=f[x]
            if x==0 and len(visited)==10:yield lo,f

if __name__=='__main__':
    R=Path(__file__).resolve().parents[1]/'results';results=[];start=time.monotonic()
    for codes,f in candidate_maps():
        cert=Problem(codes,f,5,degree=1).solve()
        assert cert['status']=='infeasible';verify_certificate(cert);results.append(cert)
    assert len(results)==16
    (R/'decimal_duals.json').write_text(json.dumps({'certificates':results,
                  'enumeration':'pairs of perfect matchings','seconds':time.monotonic()-start},indent=2))
    print(len(results),'new exact impossibility certificates',round(time.monotonic()-start,3))
