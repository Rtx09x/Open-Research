



from __future__ import annotations
from math import gcd
from functools import reduce
from threshold_bridge import Circuit, Gate

def normalized_gate(weights, threshold):
    combined={}
    for j,w in weights: combined[j]=combined.get(j,0)+w
    ws=tuple(sorted((j,w) for j,w in combined.items() if w))
    if not ws:return Gate((),int(threshold>0))
    g=reduce(gcd,(abs(w) for _,w in ws))
    return Gate(tuple((j,w//g) for j,w in ws),-(-threshold//g))

def share(circuits:tuple[Circuit,...])->Circuit:
    if not circuits:raise ValueError('At least one circuit required.')
    k=circuits[0].k
    if any(c.k!=k for c in circuits):raise ValueError('Shared input width required.')
    gates=[];index={};outputs=[]
    for c in circuits:
        c.check();mapping={j:j for j in range(k)}
        for r,g in enumerate(c.gates):
            gg=normalized_gate(((mapping[j],w) for j,w in g.weights),g.threshold)
            if gg not in index:
                index[gg]=k+len(gates);gates.append(gg)
            mapping[k+r]=index[gg]
        outputs.extend(tuple(mapping[j] for j in row) for row in c.outputs)
    out=Circuit(k,tuple(gates),tuple(outputs));out.check();return out

def product(a:Circuit,b:Circuit)->Circuit:
    a.check();b.check()
    if len(a.outputs)!=len(b.outputs):raise ValueError('Synchronized command alphabets required.')
    k=a.k+b.k;gates=[];maps=[]
    for c,offset in ((a,0),(b,a.k)):
        mapping={j:offset+j for j in range(c.k)}
        for r,g in enumerate(c.gates):
            mapping[c.k+r]=k+len(gates)
            gates.append(normalized_gate(((mapping[j],w) for j,w in g.weights),g.threshold))
        maps.append(mapping)
    outputs=tuple(tuple(maps[0][j] for j in ra)+tuple(maps[1][j] for j in rb)
                  for ra,rb in zip(a.outputs,b.outputs))
    out=Circuit(k,tuple(gates),outputs);out.check();return out

def sequence(a:Circuit,b:Circuit)->Circuit:
    a.check();b.check()
    if a.k!=b.k or len(a.outputs)!=1 or len(b.outputs)!=1:
        raise ValueError('Equal-width, one-command circuits required.')
    k=a.k;gates=list(a.gates);mapping={j:a.outputs[0][j] for j in range(k)}
    for r,g in enumerate(b.gates):
        mapping[k+r]=k+len(gates)
        gates.append(normalized_gate(((mapping[j],w) for j,w in g.weights),g.threshold))
    out=Circuit(k,tuple(gates),(tuple(mapping[j] for j in b.outputs[0]),))
    return share((out,))
