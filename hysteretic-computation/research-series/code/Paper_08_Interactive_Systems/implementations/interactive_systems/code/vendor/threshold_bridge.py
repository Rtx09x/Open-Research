


from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as Q
from typing import Sequence
from compact_reciprocal import Device, validate, save

@dataclass(frozen=True)
class Gate:
    weights: tuple[tuple[int,int], ...]
    threshold: int

@dataclass(frozen=True)
class Circuit:
    k: int
    gates: tuple[Gate, ...]
    outputs: tuple[tuple[int,...], ...]

    def evaluate(self, state: int):
        bits=[(state>>j)&1 for j in range(self.k)]
        for g in self.gates:
            bits.append(int(sum(w*bits[j] for j,w in g.weights)>=g.threshold))
        return [sum(bits[j]<<b for b,j in enumerate(out)) for out in self.outputs]

    def check(self):
        if type(self.k) is not int or self.k<1 or not self.outputs:
            raise ValueError('Positive bit count and nonempty command list required.')
        for r,g in enumerate(self.gates):
            if type(g.threshold) is not int: raise ValueError('Integer threshold required')
            if len({j for j,w in g.weights})!=len(g.weights):raise ValueError('Repeated circuit input')
            if any(type(w) is not int or type(j) is not int or not 0<=j<self.k+r for j,w in g.weights):
                raise ValueError('Gate dependencies must precede the gate.')
        if any(len(row)!=self.k or any(type(j) is not int or not 0<=j<self.k+len(self.gates) for j in row) for row in self.outputs):
            raise ValueError('Invalid output map')


def compile_circuit(circuit: Circuit, m: int|None=None, enumerate_states: bool=True) -> Device:
    circuit.check(); k=circuit.k; q=len(circuit.outputs); ng=len(circuit.gates)
    if m is None:m=1<<k
    if not 2<=m<=1<<k: raise ValueError('Use 2 <= m <= 2**k')
    if enumerate_states:
        vals=[circuit.evaluate(i) for i in range(m)]
        if any(v>=m for row in vals for v in row):raise ValueError('The logical state subset is not invariant.')
        table=tuple(tuple(vals[i][s] for i in range(m)) for s in range(q))
    else:
        if m != 1<<k: raise ValueError('Compressed mode currently requires the full binary state space.')
        table=()
    names=[]
    def node(name):names.append(name);return len(names)-1
    DD={(b,v,z):node(f'D{b}.{v}.{z}') for b in range(k) for v in (0,1) for z in (0,1)}
    HH={(r,v,z):node(f'H{r}.{v}.{z}') for r in range(k+ng) for v in (0,1) for z in (0,1)}
    GI={(s,b,v):node(f'G{s}.{b}.{v}') for s in range(q) for b in range(k) for v in (0,1)}
    F0=node('F0');F1=node('F1');C0=node('C0');C1=node('C1');Z=node('Z')
    PP=[];QQ=[]
    for s in range(q):PP.append(node(f'P{s}'));QQ.append(node(f'Q{s}'))
    n=len(names);a=[Q(0)]*n;W=[{} for _ in range(n)]
    def edge(i,j,w):
        w=Q(w)
        if i==j:raise AssertionError('Self coupling')
        if w:
            if j in W[i]:raise AssertionError(('Repeated edge',names[i],names[j]))
            W[i][j]=w;W[j][i]=w
    c=q*k; R=2*c; d=Q(1,4*(2*k+1))
    LD=20*c+50; LC=40*k+60; LH=10; step=Q(1,8); A=Q(LH)+Q(1,4)
    ar=4*ng+120; zr=ar+1; K=4*(k+ng)+200; F=1000
    J=2*k*K
    CP=F*(c+1)+J
    T=50*c-49*k-ar*c+4-zr+J
    B=1000*(abs(T)+CP+zr+K+40*k+q+2000)
    RC=Q(B,4);p=[Q(B+4*(s+1)) for s in range(q)];t=[z+1 for z in p]
    beta=[Q(2*s+1,4*q+4) for s in range(q)];alpha=[Q(2*s+2,4*q+4) for s in range(q)]
    LM=CP+10
    RP=[p[s]-beta[s]-F*(c+1)-(J if s==0 else 0) for s in range(q)]
    RQ=[t[s]-alpha[s]-(T if s==0 else 0)+F*(c+1)+(J if s==0 else 0) for s in range(q)]
    lock=10*B+10*(n+K+100)
    logical_norm=Q(k+1)+sum(abs(Q(g.threshold)-Q(1,2))+sum(abs(w) for _,w in g.weights) for g in circuit.gates)
    eps=1/(1000*(k+1)*logical_norm)
    
    for b in range(k):
        for v in (0,1):
            eta=(2*(2*b+v)+1)*d
            a[DD[b,v,0]]=-10+eta;a[DD[b,v,1]]=LD-10+eta+d
            edge(DD[b,v,0],DD[b,v,1],-LD)
            edge(C0,DD[b,v,0],20);edge(C0,DD[b,v,1],20)
    
    for r in range(k+ng):
        center=Q(-25-4*r) if r<k else Q(100+4*(r-k))
        for v in (0,1):
            shift=eps/2 if r<k else (eps*(Q(circuit.gates[r-k].threshold)-Q(1,2))*(1 if v else -1))
            a[HH[r,v,0]]=center+shift;a[HH[r,v,1]]=LH+center+step+shift
            edge(HH[r,v,0],HH[r,v,1],-LH)
            edge(Z,HH[r,v,0],A);edge(Z,HH[r,v,1],-A)
            if r<k:
                for z in (0,1):
                    edge(HH[r,v,z],DD[r,v,0],-eps)
                    edge(HH[r,v,z],PP[0],K)
            else:
                for previous,w in circuit.gates[r-k].weights:
                    for z in (0,1):edge(HH[r,v,z],HH[previous,1,0],eps*w*(-1 if v else 1))
        for z in (0,1):
            for zz in (0,1):edge(HH[r,0,z],HH[r,1,zz],lock)
    for idx,((s,b,v),node_id) in enumerate(GI.items()):
        rho=Q(idx+1,4*(R+1));a[node_id]=ar+rho
        ref=circuit.outputs[s][b]
        edge(node_id,HH[ref,1-v,0],lock)
        edge(node_id,DD[b,v,0],20);edge(node_id,DD[b,v,1],-20)
        prior=None
        for h in range(q):
            desired=1 if h==s else 50
            ww=desired-ar if h==0 else desired-prior
            prior=desired
            edge(node_id,PP[h],F);edge(node_id,QQ[h],ww-F)
    a[Z]=zr
    for s in range(q):
        edge(Z,PP[s],F);edge(Z,QQ[s],(4-zr if s==0 else 0)-F)
    for j,node_id in enumerate([F0,F1]):
        a[node_id]=-40*k-1000+j
        edge(node_id,C1,RC)
        for s in range(q):edge(node_id,PP[s],RP[s]/2);edge(node_id,QQ[s],RQ[s]/2)
    a[C0]=2-40*k;a[C1]=LC+3;edge(C0,C1,-LC)
    for s in range(q):
        a[PP[s]]=beta[s];a[QQ[s]]=LM+alpha[s];edge(PP[s],QQ[s],-LM)
    L=max(abs(a[i])+sum(abs(w) for w in W[i].values()) for i in range(n))
    delta=4*L+4;peaks=[delta+z+Q(1,2) for z in t]
    codes=[state_code(i,k) for i in range(m)] if enumerate_states else []
    meta={'m':m,'enumerated':enumerate_states,'k':k,'q':q,'gates':ng,'c':c,'R':R,'mode':'threshold_circuit_bridge',
          'B':B,'K':K,'J':J,'T':T,'CP':CP,'eps':eps,'lock':lock,'L':L,'ar':ar,'zr':zr,
          'expected_switches':8*k+4*ng+2*q*k+2*q+5,
          'circuit':{'k':k,'gates':[{'weights':g.weights,'threshold':g.threshold} for g in circuit.gates], 'outputs':circuit.outputs}}
    assert n==meta['expected_switches']
    return Device(table,names,a,W,delta,peaks,codes,meta)


def state_code(state: int, k: int) -> int:
    if type(state) is not int or not 0<=state<(1<<k): raise ValueError('Invalid logical state')
    return sum(1<<(4*b+2*((state>>b)&1)+z) for b in range(k) for z in (0,1))


def counter_reset_circuit(k: int) -> Circuit:
    if k<1:raise ValueError('Positive bit count required')
    g=[];carry={1:0}
    for j in range(2,k+1):
        carry[j]=k+len(g);g.append(Gate(tuple((b,1) for b in range(j)),j))
    y=[k+len(g)];g.append(Gate(((0,-1),),0))
    for j in range(1,k):
        y.append(k+len(g));g.append(Gate(((j,1),(carry[j],1),(carry[j+1],-2)),1))
    zero=k+len(g);g.append(Gate((),1))
    assert len(g)==2*k
    return Circuit(k,tuple(g),(tuple(y),tuple([zero]*k)))


def table_circuit(table: Sequence[Sequence[int]]) -> Circuit:
    table=validate(table);m=len(table[0]);k=(m-1).bit_length();g=[];matches=[]
    for i in range(m):
        ws=tuple((b,1 if (i>>b)&1 else -1) for b in range(k))
        matches.append(k+len(g));g.append(Gate(ws,i.bit_count()))
    outs=[]
    for row in table:
        rr=[]
        for b in range(k):
            inds=[matches[i] for i,x in enumerate(row) if (x>>b)&1]
            rr.append(k+len(g));g.append(Gate(tuple((j,1) for j in inds),1))
        outs.append(tuple(rr))
    return Circuit(k,tuple(g),tuple(outs))

if __name__=='__main__':
    from verify_exact import ExactDevice
    examples=[[[1,0]],[[1,0],[0,0]],[[1,2,0],[2,0,1]],[[1,2,3,0],[0,0,0,0]]]
    for tab in examples:
        cc=table_circuit(tab);dev=compile_circuit(cc,len(tab[0]));print('TEST',tab, len(dev.names), flush=True)
        try:print(ExactDevice(dev).check_all())
        except AssertionError:
            ee=ExactDevice(dev)
            for i,x in enumerate(dev.codes):
                for s in range(len(dev.table)):
                    try:ee.pulse(x,s,record=True)
                    except AssertionError as er:
                        print('FAIL',i,s,er)
                        raise
