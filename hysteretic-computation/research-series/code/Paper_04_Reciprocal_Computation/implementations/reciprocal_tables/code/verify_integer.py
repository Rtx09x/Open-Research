
from fractions import Fraction
from math import lcm

def integer_device(device):
    values=[*device.a,device.delta,*device.peaks]+[z for row in device.W for z in row]
    den=lcm(*(z.denominator for z in values))
    a=[int(z*den) for z in device.a];W=[[int(z*den) for z in row] for row in device.W]
    return a,W,int(device.delta*den),[int(z*den) for z in device.peaks],den

def run_pulse(a,W,span,peak,initial):
    n=len(a)
    if span<=0 or peak<=0:raise ValueError('nonpositive span/peak')
    if any(W[i][i] for i in range(n)):raise ValueError('self-coupling')
    if any(W[i][j]!=W[j][i] for i in range(n) for j in range(i)):raise ValueError('not reciprocal')
    bits=[(initial>>i)&1 for i in range(n)]
    low=[a[i]+sum(W[i][j]*bits[j] for j in range(n)) for i in range(n)]
    margin=None;events=[];occupation=sum(bits);max_occupation=occupation
    def require(gap,where):
        nonlocal margin
        if gap<=0:raise AssertionError((where,gap,bits,events[-3:]))
        if margin is None or gap<margin:margin=gap
    def stable(h):
        for i in range(n):require(h-low[i] if bits[i] else low[i]+span-h,('stable',i,h))
    stable(0)
    for direction,start,end in [(1,0,peak),(-1,peak,0)]:
        now=start
        for _ in range(n+1):
            candidates=[(low[i]+(span if direction==1 else 0),i) for i in range(n) if bits[i]==(0 if direction==1 else 1)]
            if not candidates:break
            event,chosen=min(candidates) if direction==1 else max(candidates)
            if direction*(end-event)<0:break
            require(direction*(event-now),('chronology',chosen))
            require(direction*(end-event),('interior',chosen))
            for value,j in candidates:
                if j!=chosen:require(direction*(value-event),('winner',chosen,j))
            bits[chosen]=1 if direction==1 else 0
            for j in range(n):low[j]+=direction*W[j][chosen]
            now=event;occupation+=direction;max_occupation=max(max_occupation,occupation)
            events.append((chosen,direction,event))
            stable(event)
        else:raise AssertionError('more than n aligned events')
        stable(end)
    out=sum(v<<i for i,v in enumerate(bits))
    return out,events,margin,max_occupation

def verify(device,check_trace=True):
    a,W,span,peaks,den=integer_device(device)
    n=len(a);m=len(device.codes);q=len(peaks)
    gamma=Fraction(1,4*(max(m,q)+1))*device.meta.get("scale",Fraction(1))
    count=0;evcount=0;gap=None;maxocc=0
    for i,initial in enumerate(device.codes):
        for s,peak in enumerate(peaks):
            out,events,margin,occ=run_pulse(a,W,span,peak,initial)
            assert out==device.codes[device.table[s][i]],('wrong target',i,s,out)
            assert Fraction(margin,den)>=gamma,('margin',i,s,margin,den,gamma)
            assert len(events)==2*(2*m+q+2*(s+1)+1),('event count',i,s)
            assert occ==2*m+q+2*(s+1)+3,('occupancy',i,s)
            if check_trace:
                rise=[f'F{i}']+[f'D{j}.{v}' for j in range(m) if j!=i for v in (0,1)]+[f'G{i}.{r}' for r in range(q)]+['C0','C1']+[f'M{k}.{v}' for k in range(s+1) for v in (0,1)]
                target=device.table[s][i]
                fall=[f'F{i}']+[f'G{i}.{r}' for r in reversed(range(q)) if r!=s]+[f'D{j}.{v}' for j in reversed(range(m)) if j!=target for v in (1,0)]+['C1','C0',f'G{i}.{s}']+[f'M{k}.{v}' for k in reversed(range(s+1)) for v in (1,0)]
                assert [(device.names[j],sgn) for j,sgn,h in events]==[(s,1) for s in rise]+[(s,-1) for s in fall]
            count+=1;evcount+=len(events);maxocc=max(maxocc,occ)
            gap=Fraction(margin,den) if gap is None else min(gap,Fraction(margin,den))
    edges=sum(bool(W[i][j]) for i in range(n) for j in range(i))
    expected=m*(m-1)//2 +m*q*(m-1)+2*m*q*q+4*m*q+5*m+q+1
    assert edges==expected,('edges',edges,expected)
    assert max(sum(v!=0 for v in row) for row in W)==(m+1)*(q+1)
    return {'pulses':count,'events':evcount,'minimum_margin':str(gap),'proven_margin':str(gamma),'max_occupancy':maxocc,'switches':n,'edges':edges,'max_degree':(m+1)*(q+1),'integer_scale':den}
