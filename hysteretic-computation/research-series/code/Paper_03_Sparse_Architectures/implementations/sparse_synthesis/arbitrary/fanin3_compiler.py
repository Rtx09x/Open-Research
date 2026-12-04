#!/usr/bin/env python3


from fractions import Fraction
from itertools import product
from math import lcm
from random import Random


def build_gates():
    gates = []

    def add(kind, *args):
        name = ('gate',len(gates))
        assert kind in ('and','stage_and','term_and','or') and len(args) <= 2 and len(set(args)) == len(args)
        if kind != 'or':
            assert len(args) == 2
        gates.append((name,kind,args))
        return name

    def reduce_gate(kind, signals):
        queue = list(dict.fromkeys(signals))
        if not queue:
            assert kind == 'or'
            return add('or')
        while len(queue) > 1:
            pairs = zip(queue[::2],queue[1::2])
            queue = [add(kind,u,v) for u,v in pairs] + queue[len(queue)//2*2:]
        return queue[0]

    return gates,add,reduce_gate


def compile_table(table):
    m, q = len(table), len(table[0])
    assert m and q and all(len(row) == q and all(0 <= y < m for y in row) for row in table)
    gates,gate,reduce_gate = build_gates()
    stage = [gate('stage_and',('M',s),('N',s+1)) for s in range(q-1)] + [('M',q-1)]
    terms = [[] for _ in range(m)]
    for i,row in enumerate(table):
        for s,target in enumerate(row):
            terms[target].append(gate('term_and',('I',i),stage[s]))
    outputs = [reduce_gate('or',items) for items in terms]
    assert 5*m+2*q+1+len(gates) <= 6*m+2*m*q+3*q
    return compile_circuit(m,q,gates,outputs,direct=True)


def compile_circuit(m,q,gates,outputs,*,direct=False):
    sources = {('I',i):0 for i in range(m)}
    sources.update({('M',s):0 for s in range(q)})
    sources.update({('N',s):0 for s in range(1,q)})
    depth = sources.copy()
    for name,kind,args in gates:
        assert name not in depth
        depth[name] = 1+max((depth[p] for p in args),default=0)
    assert len(outputs) == m and all(out in depth for out in outputs)
    largest = max(1,max(depth.values()))
    G = len(gates)
    lock = 1000 if direct else 300*3**(largest-1)+100
    span = 20*lock+1000
    rows = {}

    def row(name, bias, *dependencies):
        assert name not in rows and len(dependencies) <= 3
        assert all(k != name for k,_ in dependencies)
        assert len({k for k,_ in dependencies}) == len(dependencies)
        rows[name] = bias,dependencies

    B, C = ('B',0),('C',0)
    row(B,-5,(C,85))
    row(C,70,(B,-30))
    for j in range(m):
        D, F, P, Q, I = [(letter,j) for letter in 'DFPQI']
        row(D,-1+Fraction(j+1,m+1),(C,98),(outputs[j],-110))
        row(F,-2,(D,-8),(B,lock+100))
        row(P,12,(B,100),(F,-20),(Q,-120))
        row(Q,120,(P,-100))
        row(I,120,(P,-94))
    for s in range(q):
        offset = Fraction(s+1,q+1)
        row(('M',s),50+offset)
        if s:
            row(('N',s),30+offset,(('M',s),lock))
    for g,(name,kind,args) in enumerate(gates,1):
        offset = 1-Fraction(g,G+1)
        base = 5+offset
        cost = ({'or':100, 'term_and':120, 'stage_and':300}[kind] if direct
                else 100*3**(largest-depth[name]))
        evaluate = (cost if kind == 'or' else 2*cost+1)+offset
        row(name,base,(C,evaluate-base),*((parent,-cost-1) for parent in args))

    symbols = {name:i for i,name in enumerate(rows)}
    assert len(rows) == 5*m+2*q+1+G
    scale = lcm(m+1, 2*(q+1), G+1)
    coefficients = []
    for bias,dependencies in rows.values():
        scaled = scale*bias
        assert scaled == int(scaled)
        coeffs = []
        for symbol,val in dependencies:
            value = scale*val
            assert value == int(value)
            coeffs.append((1<<symbols[symbol],int(value)))
        coefficients.append((int(scaled),tuple(coeffs)))
    codes = [1<<symbols[('D',i)] for i in range(m)]
    heights = [int(scale*(span+50+Fraction(2*s+3,2*(q+1)))) for s in range(q)]
    return codes,heights,span*scale,coefficients


def binary_lookup(table):
    m,q = len(table),len(table[0])
    gates,add,reduce_gate = build_gates()
    zero = add('or')
    one = reduce_gate('or',[('I',i) for i in range(m)])
    stages = [add('and',('M',s),('N',s+1)) for s in range(q-1)]+[('M',q-1)]

    def binary_rails(one_hot):
        bits = (len(one_hot)-1).bit_length()
        layer = list(one_hot)+[zero]*((1<<bits)-len(one_hot))
        rails = []
        while len(layer) > 1:
            zeros,ones = layer[::2],layer[1::2]
            rails.append((reduce_gate('or',zeros),reduce_gate('or',ones)))
            layer = [reduce_gate('or',(u,v)) for u,v in zip(zeros,ones)]
        return rails

    def select(literals):
        return reduce_gate('and',literals) if literals else one

    row_rails = binary_rails([('I',i) for i in range(m)])
    stage_rails = binary_rails(stages)
    terms = {}
    for i in range(m):
        for s in range(q):
            keys = [pair[(i>>b)&1] for b,pair in enumerate(row_rails)]
            keys += [pair[(s>>b)&1] for b,pair in enumerate(stage_rails)]
            terms[i,s] = select(keys)
    target_rails = [tuple(reduce_gate('or',[sig for (i,s),sig in terms.items()
                                         if (table[i][s]>>b)&1 == bit]) for bit in (0,1))
                    for b in range(len(row_rails))]
    outputs = [select([pair[(j>>b)&1] for b,pair in enumerate(target_rails)]) for j in range(m)]
    return compile_circuit(m,q,gates,outputs)


def verify(table, compiler=compile_table):
    codes, heights, span, rows = compiler(table)
    assert all(type(v) is int for v in [span,*heights]) and all(len(coeff) <= 3 for _,coeff in rows)
    bitmasks = [1<<i for i in range(len(rows))]

    def events(x):
        rises, falls = [], []
        for bit,(bias,coefficients) in zip(bitmasks,rows):
            lower = bias + sum(w for p,w in coefficients if x & p)
            if x & bit:
                falls.append((lower,bit))
            else:
                rises.append((lower+span,bit))
        return sorted(rises), sorted(falls,reverse=True)

    def stable(x, h):
        rises,falls = events(x)
        assert not rises or h < rises[0][0]
        assert not falls or h > falls[0][0]
        return rises,falls

    traces = 0
    for i,start in enumerate(codes):
        for s,h in enumerate(heights):
            x,field = start,0
            rises,_ = stable(x,field)
            while rises and rises[0][0] < h:
                (level,bit),*others = rises
                assert field < level and (not others or level < others[0][0])
                field,x = level,x|bit
                rises,_ = stable(x,field)
            field = h
            _,falls = stable(x,field)
            while falls and falls[0][0] > 0:
                (level,bit),*others = falls
                assert level < field and (not others or others[0][0] < level)
                field,x = level,x^bit
                _,falls = stable(x,field)
            stable(x,0)
            assert x == codes[table[i][s]], (i,s,x,codes[table[i][s]])
            traces += 1
    return traces


if __name__ == '__main__':
    trials = []
    for m,q in ((1,3),(2,1),(2,2),(2,3),(3,1),(3,2)):
        for flat in product(range(m),repeat=m*q):
            trials.append([flat[i*q:(i+1)*q] for i in range(m)])
    rng = Random(367203)
    for m,q in ((4,4),(5,3),(8,5)):
        for _ in range(6):
            trials.append([[rng.randrange(m) for _ in range(q)] for _ in range(m)])
    checked = sum(verify(table) for table in trials)
    print(f'FANIN3 PASS {len(trials)} complete tables, {checked} exact integer pulses.')
    generic = []
    for m,q in ((1,1),(2,2),(3,3),(5,4)):
        for _ in range(4):
            generic.append([[rng.randrange(m) for _ in range(q)] for _ in range(m)])
    checked_generic = sum(verify(table,binary_lookup) for table in generic)
    print(f'CIRCUIT LIFT PASS {len(generic)} binary lookup tables, {checked_generic} exact integer pulses.')
