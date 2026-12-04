


from __future__ import annotations
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd
from functools import reduce
from pathlib import Path
import json, random, time


def forms(n: int,q: int):
    edges=[(i,j) for i in range(n) for j in range(i+1,n)]
    P=n+len(edges)+1+q;delta=n+len(edges);h0=delta+1
    out=[(0,)*P]
    for i in range(n):
        others=[j for j in range(n) if j!=i]
        for env in range(1<<(n-1)):
            mask=sum(((env>>r)&1)<<j for r,j in enumerate(others));v=[0]*P;v[i]=1
            for z,(a,b) in enumerate(edges):
                j=b if a==i else a if b==i else None
                if j is not None:v[n+z]=(mask>>j)&1
            out.append(tuple(v));u=v[:];u[delta]=1;out.append(tuple(u))
    for s in range(q):v=[0]*P;v[h0+s]=1;out.append(tuple(v))
    hp=set()
    for u,v in __import__('itertools').combinations(out,2):
        w=tuple(a-b for a,b in zip(u,v));g=reduce(gcd,map(abs,w),0)
        if g:
            sign=1 if next(x for x in w if x)>0 else -1
            hp.add(tuple(sign*x//g for x in w))
    domain=[];v=[0]*P;v[delta]=1;domain.append(tuple(v))
    for s in range(q):
        v=[0]*P;v[h0+s]=1
        if s:v[h0+s-1]=-1
        domain.append(tuple(v))
    return {'n':n,'q':q,'P':P,'edges':edges,'delta':delta,'h0':h0,'hyperplanes':sorted(hp),'domain':domain}


def dot(a,b):return sum(Q(x)*Q(y) for x,y in zip(a,b))


def decide(rows):
    import numpy as np
    from scipy.optimize import linprog
    A=np.asarray(rows,dtype=float);P=A.shape[1]
    res=linprog(np.zeros(P),A_ub=-A,b_ub=-np.ones(len(rows)),bounds=[(None,None)]*P,method='highs')
    if res.success:
        x=[Q(float(v)).limit_denominator(10**8) for v in res.x]
        if not all(dot(row,x)>=1 for row in rows):raise ArithmeticError('Uncertified floating primal')
        return {'kind':'primal','vector':list(map(str,x))}
    
    eq=np.vstack([A.T,np.ones(len(rows))]);rhs=np.r_[np.zeros(P),1.]
    rr=linprog(np.zeros(len(rows)),A_eq=eq,b_eq=rhs,bounds=(0,None),method='highs')
    if not rr.success:raise ArithmeticError('Neither primal nor dual certificate was found')
    y=[Q(float(v)).limit_denominator(10**8) for v in rr.x]
    if not (all(v>=0 for v in y) and sum(y)==1 and all(sum(y[r]*rows[r][j] for r in range(len(rows)))==0 for j in range(P))):
        raise ArithmeticError('Uncertified floating dual')
    return {'kind':'dual','vector':list(map(str,y))}


def enumerate_cells(n=1,q=2):
    spec=forms(n,q);record=[];leaves=[];hp=spec['hyperplanes']
    def walk(signs,rows):
        cert=decide(rows);record.append({'signs':signs,'certificate':cert})
        if cert['kind']=='dual':return
        d=len(signs)
        if d==len(hp):leaves.append({'signs':signs,'vector':cert['vector']});return
        walk(signs+[-1],rows+[tuple(-x for x in hp[d])])
        walk(signs+[1],rows+[hp[d]])
    walk([],spec['domain'])
    return {'spec':spec,'tree':record,'leaves':leaves}


def verify_tree(record):
    spec=forms(record['spec']['n'],record['spec']['q'])
    assert json.loads(json.dumps(spec))==json.loads(json.dumps(record['spec'])), 'Altered atlas specification'
    hp=spec['hyperplanes'];nodes={tuple(x['signs']):x['certificate'] for x in record['tree']}
    if len(nodes)!=len(record['tree']):raise AssertionError('Repeated nodes')
    seen=set();leaves=[]
    def walk(signs):
        if signs not in nodes:raise AssertionError('Missing branch')
        seen.add(signs);rows=spec['domain']+[tuple(s*x for x in hp[j]) for j,s in enumerate(signs)]
        c=nodes[signs];v=list(map(Q,c['vector']))
        if c['kind']=='dual':
            assert len(v)==len(rows) and all(x>=0 for x in v) and sum(v)==1
            assert all(sum(v[r]*rows[r][j] for r in range(len(rows)))==0 for j in range(spec['P']))
        elif c['kind']=='primal':
            assert len(v)==spec['P'] and all(dot(row,v)>=1 for row in rows)
            if len(signs)==len(hp):leaves.append(signs)
            else:walk(signs+(-1,));walk(signs+(1,))
        else:raise AssertionError('Unknown certificate type')
    walk(())
    assert seen==set(nodes)
    assert len(record['leaves'])==len(leaves)
    assert set(leaves)=={tuple(x['signs']) for x in record['leaves']}
    for leaf in record['leaves']:
        assert list(map(Q,leaf['vector']))==list(map(Q,nodes[tuple(leaf['signs'])]['vector'])), 'Uncertified leaf vector'
    return {'tree_nodes':len(nodes),'cells':len(leaves),'hyperplanes':len(hp),'all_certificates_exact':True}


def source_scc_roots(table):
    m=len(table[0]);adj=[sorted({row[i] for row in table}) for i in range(m)];rev=[[] for _ in range(m)]
    for i,row in enumerate(adj):
        for j in row:rev[j].append(i)
    seen=set();order=[]
    for root in range(m):
        if root in seen:continue
        seen.add(root);stack=[(root,0)]
        while stack:
            i,pos=stack[-1]
            if pos<len(adj[i]):
                j=adj[i][pos];stack[-1]=(i,pos+1)
                if j not in seen:seen.add(j);stack.append((j,0))
            else:stack.pop();order.append(i)
    comp=[-1]*m;groups=[]
    for root in reversed(order):
        if comp[root]>=0:continue
        c=len(groups);groups.append([]);comp[root]=c;stack=[root]
        while stack:
            i=stack.pop();groups[c].append(i)
            for j in rev[i]:
                if comp[j]<0:comp[j]=c;stack.append(j)
    incoming=[False]*len(groups)
    for i,row in enumerate(adj):
        for j in row:
            if comp[i]!=comp[j]:incoming[comp[j]]=True
    return [min(g) for c,g in enumerate(groups) if not incoming[c]]


def embed(table, physical, baselines=None):
    m=len(table[0]);M=len(physical[0]);roots=source_scc_roots(table)
    if baselines is None:baselines=list(range(M))
    if m>len(baselines):return None
    for seed in product(baselines,repeat=len(roots)):
        assignment={};reverse={};queue=[];bad=False
        def put(i,x):
            nonlocal bad
            if x is None or x not in baseline_set or (i in assignment and assignment[i]!=x) or (x in reverse and reverse[x]!=i):
                bad=True;return
            if i not in assignment:assignment[i]=x;reverse[x]=i;queue.append(i)
        baseline_set=set(baselines)
        for i,x in zip(roots,seed):put(i,x)
        while queue and not bad:
            i=queue.pop();x=assignment[i]
            for s,row in enumerate(table):put(row[i],physical[s][x])
        if not bad and len(assignment)==m:return [assignment[i] for i in range(m)]
    return None


def physical_maps(spec,vector):
    from compact_reciprocal import Device
    from verify_exact import ExactDevice
    x=list(map(Q,vector));n=spec['n'];q=spec['q'];W=[{} for _ in range(n)]
    for idx,(i,j) in enumerate(spec['edges']):
        w=x[n+idx]
        if w:W[i][j]=w;W[j][i]=w
    dd=Device((),[f'x{i}' for i in range(n)],x[:n],W,x[spec['delta']],[x[spec['h0']+s] for s in range(q)],[],{})
    eng=ExactDevice(dd);base=[];maps=[[None]*(1<<n) for _ in range(q)]
    for mask in range(1<<n):
        lo=[dd.a[i]+sum(w for j,w in row.items() if mask>>j&1) for i,row in enumerate(dd.W)]
        if not all((lo[i]<0 if mask>>i&1 else lo[i]+dd.delta>0) for i in range(n)):continue
        base.append(mask)
        for s in range(q):
            try:maps[s][mask]=eng.pulse(mask,s)['mask']
            except AssertionError:pass
    return dd,base,maps


def main():
    ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'results';start=time.time()
    path=OUT/'one_switch_cell_certificates.json'
    if path.exists():rec=json.loads(path.read_text())
    else:rec=enumerate_cells();path.write_text(json.dumps(rec,indent=2)+'\n')
    stats=verify_tree(rec)
    tampered=json.loads(json.dumps(rec));tampered['leaves'][0]['vector'][0]='99999999'
    try:verify_tree(tampered)
    except AssertionError:pass
    else:raise AssertionError('Tampered leaf was accepted')
    assert source_scc_roots([list(range(1,10000))+[9999]])==[0]
    stats['tampered_leaf_rejected']=True
    stats['long_chain_root_check']=10000
    devices=[physical_maps(rec['spec'],z['vector']) for z in rec['leaves']]
    realized=[]
    for entries in product(range(2),repeat=4):
        table=[list(entries[:2]),list(entries[2:])]
        yes=any(embed(table,maps,base) is not None for _,base,maps in devices)
        identity=(0,1);f0=tuple(table[0]);f1=tuple(table[1]);expected=(f0==identity and f1 in [identity,(0,0),(1,1)]) or (f0==f1 and f0 in [(0,0),(1,1)])
        assert yes==expected
        if yes:realized.append(table)
    rng=random.Random(20261201);rchecks=0
    for trial in range(300):
        m=rng.randrange(1,5);M=rng.randrange(m,7);q=rng.randrange(1,4)
        tab=[[rng.randrange(m) for _ in range(m)] for _ in range(q)]
        physical=[[rng.choice(list(range(M))+[None]) for _ in range(M)] for _ in range(q)]
        ans=embed(tab,physical)
        brute=None
        for enc in permutations(range(M),m):
            if all(physical[s][enc[i]]==enc[row[i]] for s,row in enumerate(tab) for i in range(m)):
                brute=enc;break
        assert (ans is None)==(brute is None)
        if ans is not None:assert len(set(ans))==m and all(physical[s][ans[i]]==ans[row[i]] for s,row in enumerate(tab) for i in range(m))
        rchecks+=1
    summary={**stats,'two_state_two_command_tables_checked':16,'realized_tables':realized,'root_propagation_vs_bruteforce_cases':rchecks,'seconds':round(time.time()-start,3),'qualification':'Only the N=1,q=2 cell atlas is enumerated. The general complexity argument is in the proof note; this is not a scalable exact optimizer.'}
    (OUT/'cell_search_verification.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
