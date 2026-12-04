



from dataclasses import dataclass
from itertools import product
import json, random, time
from pathlib import Path

@dataclass
class Device:
    table: tuple
    n: int
    span: int
    upper: dict
    peaks: tuple
    changes: tuple
    witnesses: tuple
    def threshold(self, bit, state):
        return self.upper.get((bit, state & ~(1 << bit)), self.span - 2)

def compile_table(table):
    table=tuple(tuple(row) for row in table)
    if not table or not table[0]: raise ValueError('nonempty table required')
    m=len(table); q=len(table[0])
    if any(len(row)!=q for row in table): raise ValueError('rectangular table required')
    if any(not isinstance(x,int) or not 0<=x<m for row in table for x in row): raise ValueError('bad target')
    D=4*q+4; nxt=m; rows=[]
    for i,row in enumerate(table):
        prev=i; seen={i}; stages=[]
        for s,tgt in enumerate(row,1):
            if tgt!=prev:
                stages.append([s,tgt,tgt not in seen,None]);seen.add(tgt)
            prev=tgt
        if not stages: rows.append((None,stages));continue
        tag=nxt;nxt+=1
        for stage in stages:
            if stage[2]:stage[3]=stage[1]
            else:stage[3]=nxt;nxt+=1
        rows.append((tag,stages))
    ups={};downs={};witnesses=[]
    def edge(dst,bit,state,value):
        key=(bit,state&~(1<<bit))
        if key in dst and dst[key]!=value:raise AssertionError(('inconsistent edge',key))
        dst[key]=value
    for i,(tag,stages) in enumerate(rows):
        if tag is None:continue
        st=1<<i
        edge(ups,tag,st,4*stages[0][0]-1)
        st|=1<<tag
        for s,tgt,fresh,piv in stages:
            assert not st>>piv&1
            edge(ups,piv,st,4*s)
            st|=1<<piv
            p=st;trace=[p]
            keep=(1<<tgt)|(1<<tag)|(1<<piv)
            for b in range(nxt):
                if p>>b&1 and not keep>>b&1:
                    edge(downs,b,p,D+1);p^=1<<b;trace.append(p)
            edge(downs,tag,p,D+1);p^=1<<tag;trace.append(p)
            if piv!=tgt:
                edge(downs,piv,p,D+1);p^=1<<piv;trace.append(p)
            assert p==1<<tgt
            witnesses.append((i,s,tuple(trace)))
    assert not ups.keys()&downs.keys(), 'oppositely scheduled edge'
    return Device(table,nxt,D,ups|downs,tuple(4*s+1 for s in range(1,q+1)),tuple(tuple(s[0] for s in stages) for _,stages in rows),tuple(witnesses))

def pulse(dev, source, command, order='first'):
    state=1<<source;H=dev.peaks[command-1];h=0;up=down=0;history=[]
    def unstable(st,lev):
        return [b for b in range(dev.n) if (lev<=dev.threshold(b,st)-dev.span if st>>b&1 else lev>=dev.threshold(b,st))]
    assert not unstable(state,0),'initial instability'
    for ascending in (True,False):
        while True:
            bad=unstable(state,h)
            if bad:
                b=bad[0] if order=='first' else bad[-1]
                going_up=not bool(state>>b&1)
                if going_up!=ascending:raise AssertionError(('reverse',state,h,b,ascending))
                state^=1<<b;up+=int(going_up);down+=int(not going_up)
                history.append((h,b,int(going_up),state))
                if len(history)>4*dev.n+4:raise AssertionError('loop')
                continue
            if ascending:
                levels=[dev.threshold(b,state) for b in range(dev.n) if not state>>b&1 and h<dev.threshold(b,state)<=H]
                if not levels:h=H;break
                h=min(levels)
            else:
                levels=[dev.threshold(b,state)-dev.span for b in range(dev.n) if state>>b&1 and 0<=dev.threshold(b,state)-dev.span<h]
                if not levels:h=0;break
                h=max(levels)
    assert not unstable(state,0),'final instability'
    target=dev.table[source][command-1]
    assert state==1<<target,(source,command,state,target)
    r=sum(s<=command for s in dev.changes[source]);want=r+1 if r else 0
    assert up==down==want,(up,down,want)
    return up,down

def test():
    t0=time.time();count=trans=0;bycase=[]
    for m,q in [(1,4),(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(4,1),(4,2)]:
        ncase=0
        for flat in product(range(m),repeat=m*q):
            tab=tuple(tuple(flat[i*q:(i+1)*q]) for i in range(m));d=compile_table(tab)
            for i in range(m):
                for s in range(1,q+1):pulse(d,i,s);trans+=1
            ncase+=1;count+=1
        bycase.append(dict(m=m,q=q,tables=ncase));print(bycase[-1],flush=True)
    rng=random.Random(260627)
    for m,q in [(5,7),(20,10),(60,6),(2,40)]:
        for _ in range(5):
            tab=[[rng.randrange(m) for s in range(q)] for i in range(m)];d=compile_table(tab)
            for i in range(m):
                for s in range(1,q+1):pulse(d,i,s,order='last');trans+=1
            count+=1
    out=dict(status='PASS',tables=count,transitions=trans,seconds=time.time()-t0,cases=bycase,
        scope='finite checks; all-size claims require the written proof')
    p=Path(__file__).resolve().parent.parent/'results'/'activity_checks.json';p.write_text(json.dumps(out,indent=2))
    print(json.dumps(out),flush=True)
if __name__=='__main__':test()
