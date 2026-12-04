


from pathlib import Path
import json,sys,time
from math import comb
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import lil_matrix,vstack
ROOT=Path(__file__).resolve().parents[1]


def find_cycle(n,k,q,limit=5.0,seed_shift=0):
    low=[s for s in range(1<<n) if s.bit_count()==k]
    high=[s for s in range(1<<n) if s.bit_count()==k+1]
    if q<3 or q>min(len(low),len(high)):raise ValueError('Invalid cycle size')
    vertices=low+high;idx={s:i for i,s in enumerate(vertices)}
    edges=[(a,a|1<<i) for a in low for i in range(n) if not a>>i&1]
    ne=len(edges);nv=len(vertices);size=ne+nv
    A=lil_matrix((nv+2,size));lb=np.zeros(nv+2);ub=np.zeros(nv+2)
    for e,(a,b) in enumerate(edges):A[idx[a],e]=1;A[idx[b],e]=1
    for i in range(nv):A[i,ne+i]=-2
    for i in range(len(low)):A[nv,ne+i]=1
    lb[nv]=ub[nv]=q;A[nv+1,ne]=1;lb[nv+1]=ub[nv+1]=1
    A=A.tocsr();rng=np.random.default_rng(n*10000+k*1000+q+seed_shift)
    objective=rng.uniform(0,1,size);start=time.monotonic()
    for iteration in range(100):
        remaining=limit-(time.monotonic()-start)
        if remaining<=0:return None
        sol=milp(objective,integrality=np.ones(size),bounds=Bounds(0,1),
                 constraints=LinearConstraint(A,lb,ub),options={'time_limit':remaining,'mip_rel_gap':1.0})
        if sol.x is None:return None
        adj={}
        for e,(a,b) in enumerate(edges):
            if sol.x[e]>.5:
                adj.setdefault(a,[]).append(b);adj.setdefault(b,[]).append(a)
        if len(adj)!=2*q or any(len(v)!=2 for v in adj.values()):
            raise RuntimeError('Numerical output failed integer degree/count check')
        unseen=set(adj);components=[]
        while unseen:
            s=min(unseen);stack=[s];C={s};unseen.remove(s)
            while stack:
                for t in adj[stack.pop()]:
                    if t in unseen:unseen.remove(t);C.add(t);stack.append(t)
            components.append(C)
        if len(components)==1:
            previous=None;x=low[0];path=[]
            while not path or x!=path[0]:
                path.append(x);nxt=next(v for v in sorted(adj[x]) if v!=previous)
                previous,x=x,nxt
            return {'n':n,'k':k,'q':q,'path':path,'milp_rounds':iteration+1,
                    'discovery_seed':n*10000+k*1000+q+seed_shift}
        cuts=lil_matrix((len(components),size))
        for r,C in enumerate(components):
            for e,(a,b) in enumerate(edges):
                if a in C and b in C:cuts[r,e]=1
        A=vstack([A,cuts.tocsr()],format='csr')
        lb=np.concatenate([lb,np.full(len(components),-np.inf)])
        ub=np.concatenate([ub,[len(C)-1 for C in components]])
    return None


def main():
    n=int(sys.argv[1]) if len(sys.argv)>1 else 7;k=(n-1)//2
    p=ROOT/'results'/f'spectrum_n{n}.json'
    data=json.loads(p.read_text()) if p.exists() else {}
    for q in range(3,comb(n,k)+1):
        if str(q) in data:continue
        row=find_cycle(n,k,q)
        if row:
            data[str(q)]=row;p.write_text(json.dumps(data,indent=2)+'\n')
        print(n,q,'FOUND' if row else 'UNRESOLVED',flush=True)
    print('TOTAL',n,len(data),'of',comb(n,k)-2,flush=True)
if __name__=='__main__':main()
