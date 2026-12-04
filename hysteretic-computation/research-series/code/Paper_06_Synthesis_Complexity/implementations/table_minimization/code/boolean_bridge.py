


from __future__ import annotations
from fractions import Fraction as Q
import random
from threshold_bridge import Gate,Circuit,compile_circuit

class BooleanBuilder:
    def __init__(self,k):self.k=k;self.gates=[]
    def add(self,weights,t):
        r=self.k+len(self.gates);self.gates.append(Gate(tuple(weights),t));return r
    def neg(self,x):return self.add(((x,-1),),0)
    def conjunction(self,x,y):
        if x==y:return x
        return self.add(((x,1),(y,1)),2)
    def disjunction(self,x,y):
        if x==y:return x
        return self.add(((x,1),(y,1)),1)
    def xor(self,x,y):
        
        return self.conjunction(self.disjunction(x,y),self.neg(self.conjunction(x,y)))
    def increment(self):
        carry=0;out=[self.neg(0)]
        for j in range(1,self.k):
            out.append(self.xor(j,carry));carry=self.conjunction(j,carry)
        return tuple(out)


def toy_cycle_function(k,extra_gates,seed):
    b=BooleanBuilder(k);inc=b.increment();rng=random.Random(seed)
    for _ in range(extra_gates):
        nodes=range(k+len(b.gates));u=rng.choice(nodes);v=rng.choice(nodes)
        op=rng.randrange(3)
        if op==0:b.neg(u)
        elif op==1:b.conjunction(u,v)
        else:b.disjunction(u,v)
    other=tuple(rng.randrange(k+len(b.gates)) for _ in range(k))
    c=Circuit(k,tuple(b.gates),(inc,other));c.check();return c


def menu_values(dev):
    k=dev.meta['k'];g=dev.meta['gates'];q=dev.meta['q']
    if q!=2:raise ValueError('This menu certificate is for two commands')
    if any(abs(w)!=1 for gate in dev.meta['circuit']['gates'] for _,w in gate['weights']):
        raise ValueError('Unit nonzero circuit weights required')
    c=2*k;ar=4*g+120;zr=ar+1;K=4*(k+g)+200;F=1000;J=2*k*K
    CP=F*(c+1)+J;T=50*c-49*k-ar*c+4-zr+J
    B=1000*(abs(T)+CP+zr+K+40*k+2+2000)
    rp=[];rq=[]
    for s in range(2):
        p=Q(B+4*(s+1));t=p+1;beta=Q(2*s+1,12);alpha=Q(2*s+2,12)
        rp.append((p-beta-F*(c+1)-(J if s==0 else 0))/2)
        rq.append((t-alpha-(T if s==0 else 0)+F*(c+1)+(J if s==0 else 0))/2)
    values=[-(40*k+50),20,-dev.meta['eps'],K,dev.meta['eps'],-10,Q(41,4),-Q(41,4),
            dev.meta['lock'],-20,F,1-ar-F,50-ar-F,49-F,-49-F,4-zr-F,-F,Q(B,4),
            rp[0],rp[1],rq[0],rq[1],-(40*k+60),-(CP+10)]
    assert len(values)==24
    return set(map(Q,values))


def check_menu(dev):
    expected=menu_values(dev);actual={Q(v) for row in dev.W for v in row.values() if v}
    if not actual<=expected:raise AssertionError('An unlisted interaction value occurs')
    return {'distinct_nonzero_values':len(actual),'menu_bound':24}
