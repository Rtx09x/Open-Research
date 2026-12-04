


from fractions import Fraction as F

class InvalidTrace(ValueError):
    pass

def lower(a, W, x, i):
    return a[i] + sum(W[i][j] for j in range(len(a)) if x >> j & 1)

def check_stable(a, W, span, x, h):
    for i in range(len(a)):
        z=lower(a,W,x,i)
        if not (z < h if x >> i & 1 else h < z+span):
            raise InvalidTrace(('unstable',x,h,i,z))

def waveform(a, W, span, x, levels):
    if levels[0] != 0 or levels[-1] != 0 or span <= 0:
        raise ValueError('positive span and a waveform beginning/ending at zero required')
    n=len(a);events=[];check_stable(a,W,span,x,levels[0])
    for start,end in zip(levels,levels[1:]):
        if start == end:continue
        rising=end>start;h=start
        for _ in range(n+1):
            eligible=[(lower(a,W,x,i)+(span if rising else 0),i)
                      for i in range(n) if bool(x>>i&1) != rising]
            if not eligible:break
            v,i=(min(eligible) if rising else max(eligible))
            if (v>end if rising else v<end):break
            if not (h<v<end if rising else end<v<h):
                raise InvalidTrace(('not interior/ordered',x,h,v,end))
            if sum(t==v for t,j in eligible)!=1:
                raise InvalidTrace(('tie',x,v))
            old=x;x^=1<<i;check_stable(a,W,span,x,v)
            events.append((old,i,1 if rising else -1,v,x));h=v
        else:
            raise InvalidTrace('too many aligned events')
        check_stable(a,W,span,x,end)
    return x,events

def compose(f,g):
    return tuple(f[g[i]] for i in range(len(g)))

def power(f,k):
    out=tuple(range(len(f)))
    for _ in range(k):out=compose(f,out)
    return out

def symmetrizer(W):


    n=len(W);d=[None]*n
    for i in range(n):
        if W[i][i] != 0:raise ValueError('self coupling is excluded')
        for j in range(i):
            if bool(W[i][j]) != bool(W[j][i]):return None
            if W[i][j]*W[j][i] < 0:return None
    for root in range(n):
        if d[root] is not None:continue
        d[root]=F(1);queue=[root]
        for i in queue:
            for j in range(n):
                if not W[i][j]:continue
                dj=d[i]*W[i][j]/W[j][i]
                if d[j] is None:d[j]=dj;queue.append(j)
                elif d[j]!=dj:return None
    return tuple(d)

def weighted_energy(a,W,span,d,x,hc):
    n=len(a)
    return (sum(d[i]*(a[i]+span/F(2)-hc) for i in range(n) if x>>i&1)
      +sum(d[i]*W[i][j] for i in range(n) for j in range(i+1,n)
           if (x>>i&1) and (x>>j&1)))
