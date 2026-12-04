


from itertools import permutations, product, combinations
from pathlib import Path
import json, math, time, sys

ROOT=Path(__file__).resolve().parent.parent

def traces(n, src, dst, budget=2):
    base=src|dst; others=((1<<n)-1)^base
    for extras in range(1<<n):
        if extras&~others: continue
        peak=base|extras
        up=[i for i in range(n) if (peak^src)>>i&1]
        down=[i for i in range(n) if (peak^dst)>>i&1]
        if len(up)>budget or len(down)>budget: continue
        for u in permutations(up):
            for d in permutations(down):yield [list(u),list(d)]


def encodings(n=4):
    autos=list(permutations(range(n)))
    def tr(x,p):return sum(((x>>i)&1)<<p[i] for i in range(n))
    def canon(a,b):return min((tr(x,p),tr(y,p)) for p in autos for x,y in [(a,b),(b,a)])
    return [(a,b) for a in range(1<<n) for b in range(1<<n) if a!=b and canon(a,b)==(a,b)]


def matrix(n, encoding, paths):
    pairs=list(combinations(range(n),2));wi={p:n+j for j,p in enumerate(pairs)}
    dim=n+len(pairs)+2; rows=[]
    zero=(0,)*dim; height=[0]*dim;height[-1]=1;height=tuple(height)
    def threshold(state,i,up=False):
        r=[0]*dim;r[i]=1;r[-2]=int(up)
        for j in range(n):
            if j!=i and state>>j&1:r[wi[tuple(sorted((i,j)))]]=1
        return tuple(r)
    def less(a,b):rows.append(tuple(y-x for x,y in zip(a,b)))
    def stable(state,h):
        for i in range(n):
            if state>>i&1:less(threshold(state,i),h)
            else:less(h,threshold(state,i,True))
    for source,target,legs in zip(encoding,encoding[::-1],paths):
        state=source
        for sign,start,end,path in [(1,zero,height,legs[0]),(-1,height,zero,legs[1])]:
            stable(state,start);previous=start
            for i in path:
                assert bool(state>>i&1)==(sign<0)
                level=threshold(state,i,sign>0)
                if sign>0:
                    less(previous,level);less(level,end)
                    for j in range(n):
                        if j!=i and not state>>j&1:less(level,threshold(state,j,True))
                else:
                    less(level,previous);less(end,level)
                    for j in range(n):
                        if j!=i and state>>j&1:less(threshold(state,j),level)
                state^=1<<i;stable(state,level);previous=level
            stable(state,end)
        assert state==target
    r=[0]*dim;r[-2]=1;rows.append(tuple(r));rows.append(height)
    return sorted(set(rows))


def exact_dual(rows):
    for i,row in enumerate(rows):
        if not any(row):return [[i,1]]
    ids={r:i for i,r in enumerate(rows)}
    for i,r in enumerate(rows):
        neg=tuple(-v for v in r)
        if neg in ids:return [[i,1],[ids[neg],1]]
    import numpy as np
    import sympy as sp
    from scipy.optimize import linprog
    A=np.asarray(rows,dtype=int);dim=A.shape[1]
    lp=linprog(np.zeros(len(rows)),A_eq=np.vstack([A.T,np.ones(len(rows),dtype=int)]),b_eq=np.r_[np.zeros(dim),1],bounds=(0,None),method='highs')
    if not lp.success:
        primal=linprog(np.zeros(dim),A_ub=-A,b_ub=-np.ones(len(rows)),bounds=[(None,None)]*dim,method='highs')
        return None, {'dual_status':lp.message,'primal_success':primal.success,'primal':primal.x.tolist() if primal.success else None}
    support=np.flatnonzero(lp.x>1e-10).tolist()
    M=sp.Matrix(np.vstack([A[support].T,np.ones(len(support),dtype=int)]).tolist())
    y,params=M.gauss_jordan_solve(sp.Matrix([0]*dim+[1]))
    if params.rows:y=y.subs({t:0 for t in params})
    assert all(q>=0 for q in y) and sum(y)>0
    scale=math.lcm(*(int(q.q) for q in y));integer=[int(q*scale) for q in y];g=math.gcd(*integer)
    out=[[i,k//g] for i,k in zip(support,integer) if k]
    assert check_dual(rows,out)
    return out


def check_dual(rows,dual):
    if not dual or any(type(i) is not int or type(k) is not int or not 0<=i<len(rows) or k<=0 for i,k in dual):return False
    return all(sum(k*rows[i][j] for i,k in dual)==0 for j in range(len(rows[0])))


def generate():
    t0=time.monotonic();cases=[];failed=[];cache={};orbits=encodings()
    for enc in orbits:
        for a,b in product(traces(4,*enc),traces(4,*enc[::-1])):
            rows=matrix(4,enc,[a,b]);key=tuple(rows)
            if key not in cache:cache[key]=exact_dual(rows)
            dual=cache[key]
            if isinstance(dual,tuple):failed.append({'encoding':enc,'traces':[a,b],'solver':dual[1]})
            else:cases.append({'encoding':enc,'traces':[a,b],'dual':dual})
    result={'claim':'No strict aligned reciprocal common-span toggle, with at most two up-flips and two down-flips per pulse, at any hardware count, positive span, or positive peak.','status':'PASS' if not failed else 'FAIL','active_bit_reduction':4,'encoding_orbits':orbits,'cases':cases,'uncertified':failed,'unique_systems':len(cache),'seconds':time.monotonic()-t0}
    (ROOT/'results/two_per_leg_toggle_certificate.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    print({k:(len(v) if isinstance(v,list) else v) for k,v in result.items()},flush=True)
    return result


def verify(path):
    t0=time.monotonic();data=json.loads(Path(path).read_text())
    assert data['status']=='PASS' and not data['uncertified']
    expected={json.dumps([list(enc),a,b],separators=(',',':')) for enc in encodings() for a,b in product(traces(4,*enc),traces(4,*enc[::-1]))}
    seen=set()
    for case in data['cases']:
        enc=case['encoding'];a,b=case['traces']
        key=json.dumps([enc,a,b],separators=(',',':'))
        assert key in expected and key not in seen
        seen.add(key)
        assert check_dual(matrix(4,enc,[a,b]),case['dual'])
    assert seen==expected
    result={'status':'VERIFIED','cases':len(seen),'arithmetic':'integers only; no solver used','seconds':time.monotonic()-t0}
    print(json.dumps(result,indent=2));return result

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='verify':
        out=verify(ROOT/'results/two_per_leg_toggle_certificate.json')
        (ROOT/'results/two_per_leg_toggle_verification.json').write_text(json.dumps(out,indent=2)+'\n')
    else:generate()
