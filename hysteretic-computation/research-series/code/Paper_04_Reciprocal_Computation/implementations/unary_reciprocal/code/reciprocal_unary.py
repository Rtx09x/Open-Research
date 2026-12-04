


from fractions import Fraction as F
from math import lcm
import sys, itertools, json, random, time
from pathlib import Path
from model import replay, integerize, export_witness

def compile_unary(f, H=F(2), Delta=F(1)):
    f=list(f);m=len(f);H=F(H);Delta=F(Delta)
    if not m or any(type(j) is not int or not 0<=j<m for j in f): raise ValueError('invalid finite map')
    if not 0<Delta<H: raise ValueError('requires 0 < Delta < H')
    d=min(Delta/2, (H-Delta)/8)
    V=10*d;c=9*d
    P=H+20*d
    A=V-c
    L=A+2*P
    T=2*L-V-13*d
    S=T+d
    b=T+2*d
    s1=L-V-8*d
    s2=4*d-L
    t1=L-6*d
    t2=L-V-7*d
    K=H+2*T+10*d
    n=3*m
    aa=[A]*(2*m)+[b]*m
    W=[[F(0)]*n for _ in range(n)]
    def edge(i,j,w):
        assert i!=j
        W[i][j]+=w; W[j][i]+=w
    for i in range(m):
        edge(2*i,2*i+1,-V)
        for j in range(i):
            for x in [2*i,2*i+1]:
                for y in [2*j,2*j+1]: edge(x,y,P)
    for i,j in enumerate(f):
        e=2*m+i
        if j==i:
            
            Q=H+T+10*d
            aa[e]=2*Q+d
            edge(e,2*i,-Q);edge(e,2*i+1,-Q)
        else:
            edge(e,2*i,-s1);edge(e,2*i+1,s2)
            edge(e,2*j,-t1);edge(e,2*j+1,-t2)
        for j0 in range(i): edge(e,2*m+j0,K)
    rows=[(aa[i],[(j,W[i][j]) for j in range(n) if W[i][j]]) for i in range(n)]
    raw={'table':[[j] for j in f], 'names':[['a' if k%2==0 else 'b',k//2] for k in range(2*m)]+[['E',i] for i in range(m)],'rows':rows,'span':Delta,'heights':[H], 'codes':[(1<<(2*i))+(1<<(2*i+1)) for i in range(m)], 'scale':1,'mode':'reciprocal_unary','max_incoming':max(len(x) for _,x in rows)}
    out=integerize(raw)
    assert all(W[i][j]==W[j][i] for i in range(n) for j in range(n))
    out['parameters']={'delta':str(d),'P':str(P),'V':str(V),'T':str(T)}
    fixed=sum(i==j for i,j in enumerate(f))
    assert sum(len(deps) for _,deps in rows)//2 == (5*m*m+5*m-4*fixed)//2
    assert all(abs(v)<24*H for b0,deps in rows for v in [b0]+[w for _,w in deps])
    return out

def run_tests(max_m=5):
    t0=time.monotonic();cases=pulses=events=0;mind=None
    for m in range(1,max_m+1):
        for f in itertools.product(range(m),repeat=m):
            d=compile_unary(f)
            r=replay(d,record=True)
            assert F(r['minimum_margin']) >= F(d['parameters']['delta'])
            assert r['maximum_occupancy'] <= 5
            for tr in r['traces']:
                i=tr['source'];trace=tr['trace'];j=f[i]
                actual=[(x[0],d['names'][x[1]]) for x in trace]
                expected=[(1,['E',i]),(-1,['E',i])] if i==j else [(1,['E',i]),(1,['a',j]),(1,['b',j]),(-1,['a',i]),(-1,['b',i]),(-1,['E',i])]
                assert actual==expected,(f,i,actual,expected)
            cases+=1;pulses+=r['pulses'];events+=r['events']
    rng=random.Random(2801126)
    for H,D in [(F(1000000),F(1)),(F(1000001,1000000),F(1)),(F(1),F(1,1000000)),(F(10**20+1),F(10**20)),(F(1,10**20),F(1,2*10**20))]:
        for m in [2,3,5,9,17]:
            f=[rng.randrange(m) for _ in range(m)]
            d=compile_unary(f,H,D);r=replay(d)
            assert F(r['minimum_margin']) >= F(d['parameters']['delta'])
            assert r['maximum_occupancy'] <= 5
            cases+=1;pulses+=r['pulses'];events+=r['events']
    result={'compiler':'reciprocal unary, constructive all-size working theorem','exhaustive_through_m':max_m,'cases':cases,'pulses':pulses,'events':events,'seconds':time.monotonic()-t0,'arithmetic':'exact integers after rational scaling'}
    print(json.dumps(result,indent=2))
    return result

if __name__=='__main__':
    p=Path(__file__).resolve().parent.parent
    result=run_tests(int(sys.argv[1]) if len(sys.argv)>1 else 5)
    (p/'results/reciprocal_unary_tests.json').write_text(json.dumps(result,indent=2)+'\n')
    d=compile_unary([1,2,0,2,3,6,6])
    (p/'results/reciprocal_unary_example.json').write_text(json.dumps(export_witness(d),indent=2)+'\n')
