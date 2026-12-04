


from fractions import Fraction as F
from itertools import combinations,product
from math import ceil,log2

def command_action(U,D,wave):
    L=U-D;out=[]
    for initial in [0,1]:
        x=initial
        for a,b in zip(wave,wave[1:]):
            if b>a and not x and a<U<b:x=1
            elif b<a and x and b<L<a:x=0
        out.append(x)
    assert out in ([0,1],[0,0],[1,1])
    return tuple(out)

def span_samples(waves):
    levels=sorted({F(x) for w in waves for x in w});critical=sorted({a-b for a in levels for b in levels if a>b});prev=F(0)
    for c in critical:yield (prev+c)/2;prev=c
    yield prev+1

def types(D,waves):
    cuts=sorted({F(0),D}|{v for w in waves for h in w for v in (h,h+D) if 0<v<D});seen=set()
    for a,b in zip(cuts,cuts[1:]):
        U=(a+b)/2;rho=tuple(command_action(U,D,w) for w in waves)
        if rho in seen:continue
        seen.add(rho);yield a,b,rho

def logical_constraints(table,rho):
    m=len(table);parent=list(range(m))
    def find(a):
        while parent[a]!=a:parent[a]=parent[parent[a]];a=parent[a]
        return a
    for s,r in enumerate(rho):
        if r==(0,1):
            for i in range(m):parent[find(i)]=find(table[i][s])
    reps=[find(i) for i in range(m)];forced={}
    for s,r in enumerate(rho):
        if r==(0,1):continue
        for i in range(m):
            k=reps[table[i][s]]
            if k in forced and forced[k]!=r[0]:return None
            forced[k]=r[0]
    return reps,forced

def separating_profile(constraints,a,b):
    reps,forced=constraints;ra,rb=reps[a],reps[b]
    if ra==rb:return None
    va,vb=forced.get(ra),forced.get(rb)
    if va is not None and vb is not None and va==vb:return None
    values={r:0 for r in reps};values.update(forced)
    if va is None:values[ra]=1-vb if vb is not None else 0
    if vb is None:values[rb]=1-values[ra]
    return [values[r] for r in reps]

def strongly_connected(table):
    m=len(table);rev=[[] for _ in range(m)]
    for i,row in enumerate(table):
        for j in row:rev[j].append(i)
    def reach(graph):
        seen={0};todo=[0]
        while todo:
            for j in graph[todo.pop()]:
                if j not in seen:seen.add(j);todo.append(j)
        return len(seen)==m
    return reach(table) and reach(rev)

def synthesize(table,waves):
    m=len(table)
    if not m or not waves:raise ValueError('nonempty machine and command alphabet required')
    q=len(waves);waves=[[F(x) for x in w] for w in waves]
    if any(len(row)!=q or any(not isinstance(j,int) or j<0 or j>=m for j in row) for row in table):raise ValueError('invalid table')
    if any(len(w)<1 or w[0]!=0 or w[-1]!=0 for w in waves):raise ValueError('each waveform must begin and end at zero')
    pairs=list(combinations(range(m),2));tested=0
    for D in span_samples(waves):
        tested+=1;valid=[]
        for a,b,rho in types(D,waves):
            C=logical_constraints(table,rho)
            if C is not None:valid.append((a,b,rho,C))
        if any(not any(separating_profile(t[3],i,j) is not None for t in valid) for i,j in pairs):continue
        codes=[0]*m;columns=[]
        while len(set(codes))<m:
            i,j=next((i,j) for i,j in pairs if codes[i]==codes[j])
            z=None
            for k,t in enumerate(valid):
                z=separating_profile(t[3],i,j)
                if z is not None:break
            assert z is not None
            bit=len(columns);columns.append(k)
            for i,v in enumerate(z):codes[i]|=v<<bit
        n=len(columns);counts={k:columns.count(k) for k in set(columns)};used={k:0 for k in counts};biases=[]
        for k in columns:
            used[k]+=1;a,b=valid[k][:2];U=a+(b-a)*F(used[k],counts[k]+1);biases.append(str(U-D))
        sc=strongly_connected(table)
        if sc:assert n==m-1
        return {'feasible':True,'tested_span_cells':tested,'minimum_proved':sc,'proved_minimum':m-1 if sc else None,'problem':{'table':table,'waveforms':[[str(x) for x in w] for w in waves]},'witness':{'n':n,'span':str(D),'encoding':codes,'biases':biases,'terms':[]}}
    return {'feasible':False,'tested_span_cells':tested,'minimum_proved':False,'reason':'No common open span cell separates every logical-state pair with valid independent-coordinate profiles.'}

def brute_feasibility(table,waves):
    m=len(table);waves=[[F(x) for x in w] for w in waves];pairs=set(combinations(range(m),2))
    for D in span_samples(waves):
        covered=set()
        for a,b,rho in types(D,waves):
            for z in product([0,1],repeat=m):
                if all(z[table[i][s]]==r[z[i]] for i in range(m) for s,r in enumerate(rho)):
                    covered|={(i,j) for i,j in pairs if z[i]!=z[j]}
        if covered==pairs:return True
    return False
