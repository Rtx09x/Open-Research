


from fractions import Fraction as F
from pathlib import Path
import itertools, json, time, random
from model import integerize, replay, export_witness


def depths(f):
    m=len(f)
    if not m or any(type(j) is not int or not 0<=j<m for j in f):
        raise ValueError('invalid finite map')
    result=[]
    for i in range(m):
        seen=set(); j=i; d=0
        while f[j]!=j:
            if j in seen: raise ValueError('map contains a nonfixed cycle')
            seen.add(j);j=f[j];d+=1
        result.append(d)
    return result


def compile_acyclic(f, H=F(1), Delta=F(2)):
    f=list(f);m=len(f);H=F(H);Delta=F(Delta);dep=depths(f)
    if not 0<H<=Delta: raise ValueError('requires 0 < H <= Delta')
    u=H/4;v=3*H/4;d0=H/2;e=H/8
    C=u+v-d0-e-2*Delta
    aa=[-H+C*(max(dep)-d) for d in dep]
    P=-min(aa)+Delta+4*H
    trans=[(i,j) for i,j in enumerate(f) if i!=j]
    tagrows=[]
    for i,j in trans:
        s=d0-aa[i]-P;t=v-Delta-aa[j]-P;b=u-Delta-s
        assert s<0 and t<0
        assert b+t==e
        tagrows.append((b,s,t))
    K=H+Delta+max([F(0)]+[-(b+s+t) for b,s,t in tagrows])+H
    n=m+len(trans);W=[[F(0)]*n for _ in range(n)]
    def edge(i,j,w):
        assert i!=j
        W[i][j]+=w;W[j][i]+=w
    for i in range(m):
        for j in range(i):edge(i,j,P)
    for k,((i,j),(b,s,t)) in enumerate(zip(trans,tagrows)):
        tag=m+k;aa.append(b)
        edge(tag,i,s);edge(tag,j,t)
        for q in range(k):edge(tag,m+q,K)
    rows=[(aa[i],[(j,W[i][j]) for j in range(n) if W[i][j]]) for i in range(n)]
    raw={'table':[[j] for j in f], 'names':[['D',i] for i in range(m)]+[['E',i] for i,j in trans], 'rows':rows,'span':Delta,'heights':[H],'codes':[1<<i for i in range(m)],'scale':1,'mode':'reciprocal_acyclic','max_incoming':max(len(cs) for b,cs in rows)}
    out=integerize(raw)
    out['parameters']={'depths':dep,'C':str(C),'P':str(P),'K':str(K),'margin_lower_bound':str(H/8)}
    return out


def run_tests(max_m=5):
    start=time.monotonic();cases=pulses=events=0;rejected=0
    for m in range(1,max_m+1):
        for f in itertools.product(range(m),repeat=m):
            try:depths(f)
            except ValueError:rejected+=1;continue
            for H,D in [(F(1),F(2)),(F(1),F(1))]:
                device=compile_acyclic(f,H,D);r=replay(device,record=True)
                assert F(r['minimum_margin'])>=H/8
                assert r['maximum_occupancy']<=3
                for tr in r['traces']:
                    i=tr['source'];j=f[i]
                    actual=[(x[0],device['names'][x[1]]) for x in tr['trace']]
                    expected=[] if i==j else [(1,['E',i]),(1,['D',j]),(-1,['D',i]),(-1,['E',i])]
                    assert actual==expected,(f,i,actual,expected)
                cases+=1;pulses+=r['pulses'];events+=r['events']
    for H,D in [(F(1),F(10**20)),(F(1,10**20),F(1)),(F(10**20),F(10**20))]:
        for m in [2,9,19]:
            f=[min(i+1,m-1) for i in range(m)]
            device=compile_acyclic(f,H,D);r=replay(device)
            assert F(r['minimum_margin'])>=H/8
            cases+=1;pulses+=r['pulses'];events+=r['events']
    result={'compiler':'reciprocal acyclic unary','exhaustive_through_m':max_m,'amplitude_regimes_per_map':2,'cases':cases,'pulses':pulses,'events':events,'rejected_nonfixed_cycle_maps':rejected,'seconds':time.monotonic()-start,'arithmetic':'exact integers after rational scaling'}
    print(json.dumps(result,indent=2));return result

if __name__=='__main__':
    import sys
    root=Path(__file__).resolve().parent.parent
    (root/'results/reciprocal_acyclic_tests.json').write_text(json.dumps(run_tests(int(sys.argv[1]) if len(sys.argv)>1 else 5),indent=2)+'\n')
    (root/'results/reciprocal_acyclic_example.json').write_text(json.dumps(export_witness(compile_acyclic([1,2,2,2,3,4])),indent=2)+'\n')
