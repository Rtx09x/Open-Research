


from __future__ import annotations
from dataclasses import dataclass
from collections import defaultdict
from fractions import Fraction as Q
from math import lcm
from threshold_bridge import Gate, Circuit


def add(*terms):
    c=0;w=defaultdict(int)
    for mul,(cc,ww) in terms:
        c+=mul*cc
        for j,a in ww.items():w[j]+=mul*a
    return c,{j:a for j,a in w.items() if a}

def variable(j):return 0,{j:1}

class Builder:
    def __init__(self,k):self.k=k;self.gates=[]
    def ge(self,expr,bound=0):
        c,w=expr;node=self.k+len(self.gates)
        self.gates.append(Gate(tuple(sorted(w.items())),bound-c));return node
    def gt(self,expr,bound=0):return self.ge(expr,bound+1)
    def AND(self,nodes):
        nodes=list(nodes);return self.ge(add(*[(1,variable(j)) for j in nodes]),len(nodes))
    def OR(self,nodes):return self.ge(add(*[(1,variable(j)) for j in nodes]),1)
    def NOT(self,j):return self.ge((0,{j:-1}),0)
    def IMPLIES(self,a,b):return self.ge(add((-1,variable(a)),(1,variable(b))),0)

@dataclass
class Reverse:
    circuit:Circuit
    valid_nodes:tuple[int,...]
    step_nodes:tuple[tuple[dict,...],...]
    scale:int
    def evaluate(self,mask:int,command:int,trace:bool=False):
        if type(mask) is not int or not 0<=mask<(1<<self.circuit.k):raise ValueError('Input mask out of range')
        if not 0<=command<len(self.circuit.outputs):raise ValueError('Unknown command')
        bits=[(mask>>j)&1 for j in range(self.circuit.k)]
        for g in self.circuit.gates:bits.append(int(sum(w*bits[j] for j,w in g.weights)>=g.threshold))
        end=sum(bits[j]<<i for i,j in enumerate(self.circuit.outputs[command]));events=[]
        if trace:
            for step in self.step_nodes[command]:
                selected=[i for i,node in enumerate(step['winner']) if bits[node]]
                assert len(selected)<=1
                if selected:
                    c,w=step['field'];events.append((selected[0],step['direction'],c+sum(a*bits[j] for j,a in w.items())))
        return {'mask':end,'valid':bool(bits[self.valid_nodes[command]]),'trace':events}


def compile_reverse(device,commands=None):
    n=len(device.names);q=len(device.peaks)
    if n<1 or len(device.a)!=n or len(device.W)!=n:raise ValueError('Invalid physical dimensions')
    if commands is None:commands=list(range(q))
    if not commands or any(type(s) is not int or not 0<=s<q for s in commands):raise ValueError('Invalid command list')
    vals=list(device.a)+[device.delta]+list(device.peaks)+[v for row in device.W for v in row.values()]
    scale=1
    for v in vals:scale=lcm(scale,Q(v).denominator)
    a=[int(Q(v)*scale) for v in device.a];d=int(Q(device.delta)*scale)
    H=[int(Q(v)*scale) for v in device.peaks]
    W=[{j:int(Q(v)*scale) for j,v in row.items()} for row in device.W]
    if d<=0 or any(h<=0 for h in H):raise ValueError('Positive span and peaks required')
    if any(i in row or any(type(j) is not int or not 0<=j<n for j in row) for i,row in enumerate(W)):raise ValueError('Invalid or self coupling')
    b=Builder(n);outputs=[];valid_nodes=[];all_steps=[]
    def lower(x):return [(a[i],{x[j]:w for j,w in W[i].items()}) for i in range(n)]
    def stability(x,field):
        checks=[];ll=lower(x)
        for i in range(n):
            on=b.gt(add((1,field),(-1,ll[i])))
            off=b.gt(add((1,ll[i]),(1,(d,{})),(-1,field)))
            checks.extend([b.IMPLIES(x[i],on),b.OR([x[i],off])])
        return b.AND(checks)
    for s in commands:
        x=list(range(n));valid=[stability(x,(0,{}))];steps=[]
        for direction,endpoint,starting in [(1,H[s],0),(-1,0,H[s])]:
            last=(starting,{})
            for _ in range(n):
                ll=lower(x)
                pot=[add((1,ll[i]),(1,(d if direction==1 else 0,{}))) for i in range(n)]
                winner=[]
                for i in range(n):
                    bit=b.NOT(x[i]) if direction==1 else x[i]
                    interior=b.gt(add((direction,(endpoint,{})),(-direction,pot[i])))
                    terms=[bit,interior]
                    for j in range(n):
                        if i==j:continue
                        precedes=b.gt(add((direction,pot[j]),(-direction,pot[i])))
                        irrelevant=x[j] if direction==1 else b.NOT(x[j])
                        terms.append(b.OR([irrelevant,precedes]))
                    winner.append(b.AND(terms))
                active=b.OR(winner);fw=defaultdict(int)
                for i in range(n):
                    fw[winner[i]]+=a[i]+(d if direction==1 else 0)
                    for j,weight in W[i].items():fw[b.AND([winner[i],x[j]])]+=weight
                field=(0,{j:w for j,w in fw.items() if w})
                order=b.gt(add((direction,field),(-direction,last)))
                valid.append(b.IMPLIES(active,order))
                if direction==1:nx=[b.OR([x[i],winner[i]]) for i in range(n)]
                else:nx=[b.ge(add((1,variable(x[i])),(-1,variable(winner[i]))),1) for i in range(n)]
                valid.append(b.IMPLIES(active,stability(nx,field)))
                steps.append({'direction':direction,'winner':winner,'field':field})
                x=nx;last=field
            valid.append(stability(x,(endpoint,{})))
        outputs.append(tuple(x));valid_nodes.append(b.AND(valid));all_steps.append(tuple(steps))
    circ=Circuit(n,tuple(b.gates),tuple(outputs));circ.check()
    assert len(circ.gates)<=len(commands)*(7*n**3+8*n*n+22*n+4)
    return Reverse(circ,tuple(valid_nodes),tuple(all_steps),scale)
