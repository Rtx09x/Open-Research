


from pathlib import Path
from fractions import Fraction as F
from random import Random
import json,time
import reference_checker as ind
ROOT=Path(__file__).resolve().parents[1];R=Random(20261128)

def scc(graph):
    n=len(graph);seen=set();order=[]
    def visit(v):
        if v in seen:return
        seen.add(v)
        for w in graph[v]:visit(w)
        order.append(v)
    for v in range(n):visit(v)
    rev=[[] for _ in range(n)]
    for v,row in enumerate(graph):
        for w in row:rev[w].append(v)
    seen=set();out=[]
    def collect(v,c):
        if v in seen:return
        seen.add(v);c.append(v)
        for w in rev[v]:collect(w,c)
    for v in reversed(order):
        if v not in seen:c=[];collect(v,c);out.append(c)
    return out

def auto_map(x,L,U,wave):
    for a,b in zip(wave,wave[1:]):
        if b>a:
            for j,u in enumerate(U):
                if a<u<b:x|=1<<j
        else:
            for j,l in enumerate(L):
                if b<l<a:x&=~(1<<j)
    return x

def autonomous_checks():
    trials=components=nontrivial=relations=0
    for n in range(1,8):
        for rep in range(35):
            delta=30;U=sorted(R.sample(range(1,delta),n));L=[u-delta for u in U];q=6
            waves=[[F(0),F(61,2),F(0)],[F(0),F(-61,2),F(0)]]
            for _ in range(q-2):waves.append([F(0)]+[F(2*R.randrange(-30,31)+1,2) for _ in range(4)]+[F(0)])
            maps=[[auto_map(x,L,U,w) for w in waves] for x in range(1<<n)]
            for C in scc(maps):
                if any(y not in C for x in C for y in maps[x]):continue
                var=[j for j in range(n) if len({x>>j&1 for x in C})>1]
                codes=[tuple(x>>j&1 for j in var) for x in C]
                assert all(all(a>=b for a,b in zip(code,code[1:])) for code in codes)
                assert len(C)<=len(var)+1
                ordered=sorted(C,key=lambda x:sum(x>>j&1 for j in var));rank={x:i for i,x in enumerate(ordered)}
                for s in range(q):
                    a=rank[maps[ordered[0]][s]];b=rank[maps[ordered[-1]][s]];assert a<=b
                    for k,x in enumerate(ordered):assert rank[maps[x][s]]==min(max(k,a),b);relations+=1
                components+=1;nontrivial+=len(C)>1
            trials+=1
    
    
    m=4;clamps=[(a,b) for a in range(m) for b in range(a,m)]
    problem={'table':[[min(max(k,a),b) for a,b in clamps] for k in range(m)],'waveforms':[['0',str(F(2*a+1,2)),str(F(2*b+1,2)-m),'0'] for a,b in clamps]}
    witness={'n':m-1,'span':str(m),'encoding':[(1<<k)-1 for k in range(m)],'biases':[str(j-m) for j in range(1,m)],'terms':[]}
    ind.verify(problem,witness);(ROOT/'results/autonomous_clamp_witness.json').write_text(json.dumps({'problem':problem,'witness':witness},indent=2))
    return {'sampled_devices':trials,'closed_SCCs':components,'nontrivial_closed_SCCs':nontrivial,'checked_clamp_relations':relations,'independent_witness_pulses':m*len(clamps),'status':'PASS'}

def reciprocal_checks():
    tested=0;unstable=0
    for n in range(1,7):
        for _ in range(30):
            b=[R.randrange(-8,9) for _ in range(n)];W=[[0]*n for _ in range(n)]
            for i in range(n):
                for j in range(i):W[i][j]=W[j][i]=R.randrange(-9,10)
            D=R.randrange(2,10);H=D-1;mid=F(H,2)
            def energy(x,h):
                return sum((F(b[i])+F(D,2)-h) for i in range(n) if x>>i&1)+sum(W[i][j] for i in range(n) for j in range(i) if x>>i&1 and x>>j&1)
            for x in range(1<<n):
                for i in range(n):
                    l=b[i]+sum(W[i][j] for j in range(n) if x>>j&1);xx=x^(1<<i);sign=-1 if x>>i&1 else 1
                    gradient=sign*(F(l)+F(D,2)-mid);assert energy(xx,mid)-energy(x,mid)==gradient;tested+=1
                    for h in [F(0),mid,F(H)]:
                        enabled=(sign==1 and h>=l+D) or(sign==-1 and h<=l)
                        if enabled:
                            assert gradient<=F(H-D,2)<0
                            assert energy(xx,h)-energy(x,h)<=-F(D,2);unstable+=1
    
    
    b=1;D=2;H=5;h=1;dE=F(H,2)-b-F(D,2);assert dE>0
    return {'exact_energy_difference_checks':tested,'enabled_flip_checks':unstable,'outside_regime_control':'PASS: positive reference-energy increment exists when range > span','status':'PASS'}
if __name__=='__main__':
    t=time.monotonic();result={'autonomous':autonomous_checks(),'reciprocal':reciprocal_checks(),'seconds':time.monotonic()-t};(ROOT/'results/autonomous_reciprocal_checks.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
