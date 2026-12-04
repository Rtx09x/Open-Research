


from fractions import Fraction as F
from dataclasses import dataclass
import sys,json,itertools,random,time
from pathlib import Path

@dataclass
class Device:
    table: tuple
    names: list
    a: list
    W: list
    delta: F
    peaks: list
    codes: list
    meta: dict

def compile_machine(table) -> Device:
    table=tuple(tuple(row) for row in table)
    if not table or not table[0]:raise ValueError('nonempty table required')
    q=len(table);m=len(table[0])
    if any(len(row)!=m or any(not isinstance(t,int) or t<0 or t>=m for t in row) for row in table):raise ValueError('invalid transition table')
    names=[f'D{j}.{v}' for j in range(m) for v in (0,1)]+[f'F{j}' for j in range(m)]+[f'G{j}.{r}' for j in range(m) for r in range(q)]+['C0','C1']+[f'M{k}.{v}' for k in range(q) for v in (0,1)]
    n=len(names);a=[F(0)]*n;W=[[F(0) for _ in range(n)] for _ in range(n)]
    D=lambda j,v:2*j+v
    I=lambda j:2*m+j
    G=lambda j,r:3*m+j*q+r
    C0=3*m+m*q;C1=C0+1
    P=lambda k:C1+1+2*k
    Q=lambda k:C1+2+2*k
    def edge(i,j,v):
        assert i!=j
        W[i][j]+=F(v);W[j][i]+=F(v)
    d=F(1,4*m+4);rho=[F(r+1,4*q+4) for r in range(q)]
    g=[-5+r for r in rho];lo=[1+r for r in rho];hi=[50+r for r in rho]
    LD=20*q+50;LC=40*m+20;LM=100*q+10;RC=40*m+10
    B=1000*(m+q+1)
    p=[F(B+4*(k+1)) for k in range(q)];t=[v+1 for v in p]
    bp=[F(2*k+1,4*q+4) for k in range(q)]
    aq=[F(2*k+2,4*q+4) for k in range(q)]
    steps=[[F((6 if r==0 else 55) if k==0 else (49 if r==k-1 else -49 if r==k else 0)) for k in range(q)] for r in range(q)]
    sums=[sum(steps[r][k] for r in range(q)) for k in range(q)]
    RP=[p[k]-bp[k]-100*q for k in range(q)]
    RQ=[t[k]-aq[k]-sums[k]+100*q for k in range(q)]
    Lock=t[-1]+100
    delta=10*(RC+sum(RP)+sum(RQ)+B+LD+LC+LM+100)
    for j in range(m):
        eta=(2*j+1)*d
        a[D(j,0)]=-10+eta
        a[D(j,1)]=LD-10+eta+d
        edge(D(j,0),D(j,1),-LD)
        a[I(j)]=-20
        edge(I(j),D(j,0),-1)
        for k in range(j):edge(I(j),I(k),Lock)
        for r in range(q):
            a[G(j,r)]=g[r]
            target=table[r][j]
            edge(G(j,r),D(target,0),20)
            edge(G(j,r),D(target,1),-20)
            for k in range(m):
                if k!=j:edge(G(j,r),I(k),Lock)
        edge(C1,I(j),RC)
        for v in (0,1):edge(C0,D(j,v),20)
    a[C0]=-38;a[C1]=LC+3;edge(C0,C1,-LC)
    for k in range(q):
        a[P(k)]=bp[k];a[Q(k)]=LM+aq[k]
        edge(P(k),Q(k),-LM)
        for j in range(m):
            edge(P(k),I(j),RP[k]);edge(Q(k),I(j),RQ[k])
            for r in range(q):
                edge(P(k),G(j,r),100)
                edge(Q(k),G(j,r),steps[r][k]-100)
    peaks=[delta+u+F(1,2) for u in t]
    codes=[(1<<D(j,0))|(1<<D(j,1)) for j in range(m)]
    return Device(table,names,a,W,delta,peaks,codes,{'m':m,'q':q,'d':d,'rho':rho,'g':g,'lo':lo,'hi':hi,'LD':LD,'LC':LC,'LM':LM,'RC':RC,'B':B,'p':p,'t':t,'bp':bp,'aq':aq,'steps':steps,'sums':sums,'RP':RP,'RQ':RQ,'Lock':Lock})

def simulate(dev,x,s):
    n=len(dev.a);ev=[];h=F(0);mxocc=x.bit_count();minslack=None
    def slack(v,why):
        nonlocal minslack
        if v<=0:raise AssertionError((why,v,x,h,ev[-3:]))
        if minslack is None or v<minslack:minslack=v
    def lowers(x):return [dev.a[i]+sum(dev.W[i][j] for j in range(n) if x>>j&1) for i in range(n)]
    def stable(x,h,why):
        L=lowers(x)
        for i in range(n):slack(h-L[i] if x>>i&1 else L[i]+dev.delta-h,(why,dev.names[i]))
    stable(x,h,'baseline')
    for rising,end in [(True,dev.peaks[s]),(False,F(0))]:
        while True:
            L=lowers(x)
            candidates=[(L[i]+(dev.delta if rising else 0),i) for i in range(n) if bool(x>>i&1)!=rising]
            if not candidates:break
            hn,i=min(candidates) if rising else max(candidates)
            if hn>end if rising else hn<end:break
            slack(hn-h if rising else h-hn,('chronology',dev.names[i]))
            slack(end-hn if rising else hn-end,('endpoint',dev.names[i]))
            for v,j in candidates:
                if i!=j:slack(v-hn if rising else hn-v,('winner',dev.names[i],dev.names[j]))
            x^=1<<i;h=hn;ev.append((dev.names[i],1 if rising else -1,hn))
            stable(x,h,'landing');mxocc=max(mxocc,x.bit_count())
        h=end;stable(x,h,'leg_end')
    return x,ev,minslack,mxocc

def check(dev):
    m=dev.meta['m'];q=dev.meta['q'];total=0;events=0;mingap=None;mxocc=0
    assert all(dev.W[i][j]==dev.W[j][i] for i in range(len(dev.a)) for j in range(len(dev.a)))
    for i in range(m):
        for s in range(q):
            out,ev,gap,occ=simulate(dev,dev.codes[i],s)
            assert out==dev.codes[dev.table[s][i]],(i,s,out,dev.codes[dev.table[s][i]])
            total+=1;events+=len(ev);mxocc=max(mxocc,occ)
            if mingap is None or gap<mingap:mingap=gap
    return {'pulses':total,'events':events,'min_slack':str(mingap),'max_occupancy':mxocc,'switches':len(dev.a),'delta':str(dev.delta)}

def save(dev,path):
    obj={'table':dev.table,'names':dev.names,'a':list(map(str,dev.a)),'W':[[str(v) for v in row] for row in dev.W],'delta':str(dev.delta),'peaks':list(map(str,dev.peaks)),'codes':dev.codes,'meta':{k:str(v) for k,v in dev.meta.items()}}
    Path(path).write_text(json.dumps(obj,indent=2)+'\n')

if __name__=='__main__':
    for m,q in [(1,1),(2,1),(2,2),(3,2),(3,3),(4,4),(8,5)]:
        rng=random.Random(100*m+q);tb=[[rng.randrange(m) for _ in range(m)] for _ in range(q)]
        t0=time.time();dev=compile_machine(tb)
        try:r=check(dev)
        except Exception as e:
            print('FAIL',m,q,tb,e,flush=True);save(dev,Path(__file__).resolve().parents[1]/'results/failed_formula.json');raise
        print('PASS',m,q,r,'seconds',round(time.time()-t0,2),flush=True)
        save(dev,Path(__file__).resolve().parents[1]/f'results/formula_{m}_{q}.json')


def normalize_to_span(device, span, relative_headroom):


    span=F(span);eta=F(relative_headroom)
    if span<=0 or eta<=0:raise ValueError('positive span and relative headroom required')
    offsets=[h-device.delta for h in device.peaks]
    enlarged=device.delta+(max(offsets)+1)/eta
    scale=span/enlarged
    meta=dict(device.meta);meta['scale']=meta.get('scale',F(1))*scale
    return Device(device.table,list(device.names),[v*scale for v in device.a],
        [[v*scale for v in row] for row in device.W],span,
        [span+v*scale for v in offsets],list(device.codes),meta)
