



from fractions import Fraction as F
from math import lcm

def compile_unary(f):
    m=len(f)
    if not m or any(type(x)!=int or not 0<=x<m for x in f):raise ValueError('invalid nonempty map')
    cycles=[];where={};dist={};phase={}
    for s in range(m):
        if s in where:continue
        path=[];pos={};x=s
        while x not in where and x not in pos:
            pos[x]=len(path);path.append(x);x=f[x]
        if x in pos:
            cyc=path[pos[x]:];c=len(cycles);cycles.append(cyc)
            for j,v in enumerate(cyc):where[v]=c;dist[v]=0;phase[v]=j
            prefix=path[:pos[x]]
        else:prefix=path
        for v in reversed(prefix):
            where[v]=where[f[v]];dist[v]=dist[f[v]]+1;phase[v]=(phase[f[v]]-1)%len(cycles[where[v]])
    cyclic={v for c in cycles for v in c};T=[v for v in range(m) if v not in cyclic];children={v:[] for v in T}
    for v in T:
        if f[v] in children:children[f[v]].append(v)
    height={};heavy={}
    for v in sorted(T,key=lambda v:dist[v],reverse=True):
        if children[v]:
            w=max(children[v],key=lambda j:(height[j],-j));heavy[v]=w;height[v]=height[w]+1
        else:height[v]=0
    roots=[v for v in T if f[v] in cyclic or heavy.get(f[v])!=v]
    assert sum(height[a]+1 for a in roots)==len(T)
    parents=[];up=[];down=[];parts=[]
    def alloc(n,pa,uo,do,meta):
        offset=len(parents);parents.extend([None if x is None else offset+x for x in pa]);up.extend(offset+x for x in uo);down.extend(offset+x for x in do);parts.append((offset,n,meta));return offset
    for a in roots:
        n=2*height[a]+1
        alloc(n,[None]+list(range(n-1)),list(range(n)),list(range(n)),('path',a))
    for c,cyc in enumerate(cycles):
        p=len(cyc)
        if p==1:continue
        n=2*p;pa=[(j-1)%n for j in range(n)]
        u=[0,2,1,3] if p==2 else list(range(n));d=[1,0,3,2] if p==2 else list(range(n))
        alloc(n,pa,u,d,('cycle',c))
    dynamic=len(parents);ru={j:i+1 for i,j in enumerate(up)};rd={j:i+1 for i,j in enumerate(down)}
    assert len(ru)==len(rd)==dynamic
    rows=[]
    for j,p in enumerate(parents):
        u=5+F(ru[j],dynamic+1);c=2-F(rd[j],dynamic+1);lo=u-10
        rows.append((lo,[] if p is None else [(p,c-lo)]))
    labelbits=(len(cycles)-1).bit_length()
    rows.extend([(F(-1,2),[]) for _ in range(labelbits)])
    codes=[]
    for s in range(m):
        code=0
        for off,n,meta in parts:
            kind,a=meta
            if kind=='path':
                
                x=s;dd=0;hit=None;seen=set()
                while x not in seen:
                    if x==a:hit=dd;break
                    seen.add(x);x=f[x];dd+=1
                p=n-1-2*hit if hit is not None else n+1
                for j in range(1,n+1):
                    bit=j%2 if j<=p else 1-j%2
                    if bit:code|=1<<(off+j-1)
            else:
                p=len(cycles[a])
                if where[s]!=a:x=5 if p==2 else sum(1<<j for j in range(1,n,2))
                elif p==2:x=[2,8][phase[s]]
                else:
                    x=(1<<2)|(1<<5)|sum(1<<j for j in range(7,n,2));shift=2*phase[s]
                    x=((x<<shift)|(x>>(n-shift)))&((1<<n)-1) if shift else x
                code|=x<<off
        code|=where[s]<<dynamic;codes.append(code)
    assert len(set(codes))==m
    span=F(10);H=F(9);scale=lcm(2,dynamic+1)
    integer_rows=[(int(b*scale),[(p,int(w*scale)) for p,w in co]) for b,co in rows]
    assert len(rows)==2*len(T)-len(roots)+2*sum(len(c) for c in cycles if len(c)>1)+labelbits
    assert len(rows)<=2*m+labelbits
    return {'table':[[x] for x in f],'names':[['node',i] for i in range(len(rows))],'rows':integer_rows,'span':int(span*scale),'heights':[int(H*scale)],'codes':codes,'scale':scale,'mode':'unary_fanin1','max_incoming':max((len(x) for _,x in integer_rows),default=0),'decomposition':{'cycles':cycles,'path_roots':roots,'heights':height,'dynamic_switches':dynamic,'label_bits':labelbits}}
