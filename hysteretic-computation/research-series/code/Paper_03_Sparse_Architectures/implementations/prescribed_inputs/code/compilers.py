


from fractions import Fraction as F
from math import lcm

def topology(table):
    if not table or not table[0]:raise ValueError('nonempty table required')
    m=len(table);q=len(table[0])
    if any(len(r)!=q or any(type(x)!=int or not 0<=x<m for x in r) for r in table):raise ValueError('invalid table')
    gates=[]
    def add(kind,*args):
        assert len(args)<=2 and len(set(args))==len(args)
        name=('g',len(gates));gates.append((name,kind,args));return name
    def OR(v):
        v=list(v)
        if not v:return add('or')
        while len(v)>1:v=[add('or',*v[i:i+2]) if i+1<len(v) else v[i] for i in range(0,len(v),2)]
        return v[0]
    stages=[add('stage',('M',s),('N',s+1)) for s in range(q-1)]+[('M',q-1)]
    terms=[[] for _ in range(m)]
    for i,row in enumerate(table):
        for s,j in enumerate(row):terms[j].append(add('term',('I',i),stages[s]))
    outputs=[OR(v) for v in terms]
    return m,q,gates,outputs

def finish(table,rows,span,heights,mode):
    names=list(rows);idx={x:i for i,x in enumerate(names)};m=len(table);q=len(table[0])
    numbers=[span,*heights]+[b for b,_ in rows.values()]+[w for _,deps in rows.values() for _,w in deps]
    scale=lcm(*(F(x).denominator for x in numbers))
    integer_rows=[(int(b*scale),[(idx[p],int(w*scale)) for p,w in deps if w]) for b,deps in rows.values()]
    assert all(p!=i for i,(_,deps) in enumerate(integer_rows) for p,_ in deps)
    assert len(names)<=4*m+2*m*q+3*q+1
    cap=3 if mode=='fixed3' else 2
    assert all(len(deps)<=cap for _,deps in integer_rows)
    return {'table':table,'names':[list(x) for x in names],'rows':integer_rows,'span':int(span*scale),'heights':[int(x*scale) for x in heights], 'codes':[1<<idx[('D',i)] for i in range(m)],'scale':scale,'mode':mode,'max_incoming':max(len(x) for _,x in integer_rows)}

def compile_table(table,mode='original',heights=None,intervals=None):
    m,q,gates,R=topology(table);G=len(gates);rows={};B,C,J=('B',0),('C',0),('J',0)
    collars=None
    if intervals is not None:
        if mode not in ('fixed2','fixed3'):raise ValueError('robust intervals supported by the prescribed-height compilers only')
        collars=[(F(a),F(b)) for a,b in intervals]
        if len(collars)!=q or collars[0][0]<=0 or any(a>b for a,b in collars) or any(b>=c for (a,b),(c,d) in zip(collars,collars[1:])):raise ValueError('strictly separated positive closed input intervals required')
        heights=[(a+b)/2 for a,b in collars]
    def row(name,b,*deps):
        assert name not in rows and len(set(x for x,_ in deps))==len(deps)
        rows[name]=(F(b),tuple((p,F(w)) for p,w in deps))
    if mode=='original':
        K=F(1300);span=F(26000);unit=F(1)
        heights=[span+K+25+F(2*s+3,2*(q+1)) for s in range(q)]
        row(B,1);row(C,-90,(B,6*K+90));row(J,-80,(B,100))
        for i in range(m):
            e=F(i+1,m+1);D=('D',i);tag=('F',i)
            row(D,-1+e,(J,50),(R[i],-60));row(tag,5+e,(D,-50),(B,4*K));row(('I',i),3+e,(C,3*K),(tag,-2*K))
        for s in range(q):
            z=F(s+1,q+1);row(('M',s),5+z,(C,K+20))
            if s:row(('N',s),7+z,(C,K+5),(('M',s),2*K))
    elif mode=='fixed2':
        heights=[F(x) for x in heights]
        if len(heights)!=q or heights[0]<=0 or any(a>=b for a,b in zip(heights,heights[1:])):raise ValueError('strictly ordered positive heights required')
        H,L=(collars[-1][1],collars[0][0]) if collars else (heights[-1],heights[0])
        if H>=2*L:raise ValueError('fixed2 theorem requires Hmax < 2 Hmin; no conclusion about other designs')
        gap=L-H/2;unit=gap/10000;span=(L+H/2)/2;cc=H/2;tf=H-span+gap/4;A=tf
        row(B,unit);row(C,-90*unit,(B,cc+90*unit));row(J,-80*unit,(B,100*unit))
        for i in range(m):
            e=F(i+1,m+1);D=('D',i);tag=('F',i)
            row(D,(-1+e)*unit,(J,50*unit),(R[i],-60*unit))
            row(tag,(5+e)*unit,(D,-50*unit),(B,tf+45*unit))
            row(('I',i),(3+e)*unit,(C,A),(tag,-A+1300*unit))
        for s in range(q):
            z=F(s+1,q+1);a=(span+1400*unit+L)/2 if s==0 else ((collars[s-1][1]+collars[s][0])/2 if collars else (heights[s-1]+heights[s])/2)
            row(('M',s),(5+z)*unit,(C,a-span-(5+z)*unit))
            if s:row(('N',s),(7+z)*unit,(C,1305*unit),(('M',s),2600*unit))
    elif mode=='fixed3':
        heights=[F(x) for x in heights]
        if len(heights)!=q or heights[0]<=0 or any(a>=b for a,b in zip(heights,heights[1:])):raise ValueError('strictly ordered positive heights required')
        L,H=(collars[0][0],collars[-1][1]) if collars else (heights[0],heights[-1])
        unit=L/10000;span=10*H;lock=2*H
        
        
        row(B,80*unit-span,(C,span-50*unit))
        row(C,8*unit,(B,992*unit-span))
        row(J,20*unit,(B,80*unit-span))
        for i in range(m):
            e=F(i+1,m+1);D=('D',i);tag=('F',i)
            row(D,(90+e)*unit-span,(J,span-40*unit),(R[i],-60*unit))
            row(tag,(140+e)*unit-span,(D,-100*unit),(B,span+20*unit))
            row(('I',i),(3+e)*unit,(C,1097*unit-span+lock),(tag,-lock))
        for s in range(q):
            z=F(s+1,q+1);a=((collars[s-1][1] if s else F(0))+collars[s][0])/2 if collars else ((heights[s-1] if s else F(0))+heights[s])/2
            row(('M',s),(5+z)*unit,(C,a-span-(5+z)*unit))
            if s:row(('N',s),(7+z)*unit,(C,1193*unit-span),(('M',s),span+800*unit))
    else:raise ValueError(mode)
    for g,(name,kind,args) in enumerate(gates,1):
        b=(10+F(g,G+1))*unit
        if kind=='or':
            A=(101-F(g,G+1))*unit;weights=[(x,-(A-b)) for x in args]
        else:
            E=(400 if kind=='stage' else 150)*unit;A=2*E+b;weights=[(x,-E) for x in args]
        if mode=='fixed3':
            u=(901-F(g,G+1))*unit;row(name,u-span,(C,A+span-u),*weights)
        else:row(name,A,*weights)
    d=finish(table,rows,span,heights,mode)
    if collars:d['input_intervals']=[[str(a),str(b)] for a,b in collars]
    return d

def replay(d,record=False):
    rows=d['rows'];n=len(rows);D=d['span'];bits=[1<<i for i in range(n)];margin=None;events=0;traces=[]
    def mark(gap,where):
        nonlocal margin
        if gap<=0:raise ValueError((where,gap))
        margin=gap if margin is None else min(margin,gap)
    def values(x):return [b+sum(w for j,w in co if x&bits[j]) for b,co in rows]
    def stable(x,h,where):
        for j,l in enumerate(values(x)):mark(h-l if x&bits[j] else l+D-h,(where,d['names'][j]))
    for i,x0 in enumerate(d['codes']):
        for s,H in enumerate(d['heights']):
            x=x0;h=0;trace=[];stable(x,h,'baseline')
            for sign,end in [(1,H),(-1,0)]:
                for _ in range(n+1):
                    low=values(x);cs=[(v+D if sign==1 else v,j) for j,v in enumerate(low) if bool(x&bits[j])==(sign<0)];cs.sort(reverse=sign<0)
                    if not cs or sign*(cs[0][0]-end)>=0:break
                    at,j=cs[0];mark(sign*(at-h),'forward event')
                    if len(cs)>1:mark(sign*(cs[1][0]-at),'unique winner')
                    old=x;x^=bits[j];h=at;events+=1;stable(x,h,'post-event')
                    if record:trace.append([sign,j,old,at,x])
                else:raise ValueError('too many events')
                h=end;stable(x,h,'endpoint')
            if x!=d['codes'][d['table'][i][s]]:raise ValueError(('wrong target',i,s,x))
            if record:traces.append({'source':i,'command':s,'trace':trace})
    return {'pulses':len(d['codes'])*len(d['heights']),'events':events,'minimum_margin':str(F(margin,d['scale'])) if margin is not None else 'no switching inequalities','traces':traces if record else None}

def integerize(d):


    values=[d['span'],*d['heights']]
    for b,co in d['rows']:values.append(b);values.extend(w for j,w in co)
    factor=1
    for v in values:factor=lcm(factor,F(v).denominator)
    z=dict(d);z['rows']=[(int(F(b)*factor),[(j,int(F(w)*factor)) for j,w in co]) for b,co in d['rows']]
    z['span']=int(F(d['span'])*factor);z['heights']=[int(F(h)*factor) for h in d['heights']];z['scale']=d['scale']*factor
    return z

def export_witness(d):
    scale=d['scale']
    return {'problem':{'table':d['table'],'waveforms':[['0',str(F(H,scale)),'0'] for H in d['heights']]},'witness':{'n':len(d['rows']),'span':str(F(d['span'],scale)),'encoding':d['codes'],'biases':[str(F(b,scale)) for b,_ in d['rows']],'terms':[[i,1<<p,str(F(w,scale))] for i,(_,cs) in enumerate(d['rows']) for p,w in cs]},'meta':{'compiler':d['mode'],'incoming_cap':d['max_incoming']}}
