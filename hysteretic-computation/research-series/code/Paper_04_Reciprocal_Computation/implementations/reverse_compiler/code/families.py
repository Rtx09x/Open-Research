
from collections import defaultdict
from fractions import Fraction as Q
from threshold_bridge import Gate,Circuit,counter_reset_circuit
from compact_reciprocal import Device


def formula_value(n,clauses,x):
    if not 0<=x<(1<<n):raise ValueError('Assignment out of range')
    return all(any(bool((x>>(abs(lit)-1))&1)==(lit>0) for lit in c) for c in clauses)


def conditional_toggle_circuit(n,clauses):
    if type(n) is not int or n<1:raise ValueError('Positive number of variables required')
    clauses=tuple(tuple(c) for c in clauses)
    if any(type(lit) is not int or not 1<=abs(lit)<=n for c in clauses for lit in c):raise ValueError('Invalid signed one-based literal')
    k=n+1;g=[];clause_nodes=[]
    for clause in clauses:
        w=defaultdict(int);negative=0
        for lit in clause:w[abs(lit)-1]+=1 if lit>0 else -1;negative+=lit<0
        clause_nodes.append(k+len(g));g.append(Gate(tuple((j,v) for j,v in sorted(w.items()) if v),1-negative))
    phi=k+len(g);g.append(Gate(tuple((j,1) for j in clause_nodes),len(clause_nodes)))
    both=k+len(g);g.append(Gate(((n,1),(phi,1)),2))
    xor=k+len(g);g.append(Gate(((n,1),(phi,1),(both,-2)),1))
    c=Circuit(k,tuple(g),(tuple(range(n))+(xor,),));c.check();return c


def identity_device(k,q=1):
    if k<1 or q<1:raise ValueError('Positive sizes required')
    return Device((),[f'x{i}' for i in range(k)],[Q(-1)]*k,[{} for _ in range(k)],Q(2),[Q(s+1,q+1) for s in range(q)],[],{})


def capacity_circuit(A):
    A=tuple(tuple(row) for row in A);k=len(A)
    if k<2 or k%2:raise ValueError('Use k=2*r rows')
    r=k//2
    if any(len(row)!=r or any(type(a) is not int or not 0<=a<(1<<r) for a in row) for row in A):raise ValueError('Entries must be r-bit nonnegative integers')
    inc=counter_reset_circuit(k);g=list(inc.gates[:-1]);out=[]
    for row in A:
        out.append(k+len(g));weights=tuple((i,a) for i,a in enumerate(row) if a)+tuple((r+j,-(1<<j)) for j in range(r))
        g.append(Gate(weights,0))
    c=Circuit(k,tuple(g),(inc.outputs[0],tuple(out)));c.check()
    assert len(g)==3*k-1
    return c


def peak_workspace_targets(table):
    if not table or not table[0]:raise ValueError('Nonempty table required')
    m=len(table[0])
    if any(len(row)!=m or any(type(v) is not int or not 0<=v<m for v in row) for row in table):raise ValueError('Invalid command-major table')
    return set().union(*(set(row)-{i for i,v in enumerate(row) if i==v} for row in table))


def peak_workspace_lower_bound(table):
    return (len(table[0])+len(peak_workspace_targets(table))-1).bit_length()
