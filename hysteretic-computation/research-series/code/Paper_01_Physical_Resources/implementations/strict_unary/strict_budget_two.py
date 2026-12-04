


from itertools import product
import json,random
from pathlib import Path

def compile_map(f):
    m=len(f)
    if not m or any(not isinstance(j,int) or not 0<=j<m for j in f):
        raise ValueError('A nonempty finite successor map is required.')
    A={i for i in range(m) if f[i]!=i and f[f[i]]==i and i<f[i]}
    B={f[i] for i in A}
    n=m+int(bool(A))
    a=[-6]*m+([-2] if A else []) 
    W=[[0]*n for _ in range(n)]
    for k in range(m):
        for i in range(m):
            if k==i:continue
            T=16 if i in A and f[i]==k else 8 if f[i]==k else 16 if f[k]==i else 36
            W[k][i]=T-6
        if A:W[k][m]=8 if k in A else -5 if k in B else 0
    if A:
        for i in range(m):W[m][i]=0 if i in A else 4
    return {'n':n,'a':a,'W':W,'span':12,'height':12,'codes':[1<<i for i in range(m)]}

def pulse(d,start):
    n=d['n']; x=start; h=0; counts=[]
    def lower(i,x):return d['a'][i]+sum(d['W'][i][j] for j in range(n) if (x>>j)&1)
    def stable(x,h):
        return all(lower(i,x)<h if (x>>i)&1 else h<lower(i,x)+d['span'] for i in range(n))
    assert stable(x,0)
    for rising in (True,False):
        endpoint=d['height'] if rising else 0; flips=0
        while True:
            cand=[(lower(i,x)+(d['span'] if rising else 0),i) for i in range(n) if bool((x>>i)&1)!=rising]
            if not cand:break
            v=min(t for t,_ in cand) if rising else max(t for t,_ in cand)
            if (v>=endpoint if rising else v<=endpoint):break
            winners=[i for t,i in cand if t==v]
            assert len(winners)==1
            assert (h<v if rising else v<h)
            i=winners[0]; x^=1<<i; h=v;flips+=1
            assert stable(x,h)
        h=endpoint;assert stable(x,h);counts.append(flips)
    return x,counts

def main():
    devices=pulses=events=0
    for m in range(1,6):
        for f in product(range(m),repeat=m):
            d=compile_map(f);devices+=1
            for i,j in enumerate(f):
                x,c=pulse(d,1<<i);assert x==1<<j and max(c)<=2
                pulses+=1;events+=sum(c)
    rng=random.Random(8412)
    for m in (8,16,32):
        for _ in range(8):
            f=[rng.randrange(m) for _ in range(m)]
            f[0]=1;f[1]=0
            d=compile_map(f);devices+=1
            for i,j in enumerate(f):
                x,c=pulse(d,1<<i);assert x==1<<j and max(c)<=2
                pulses+=1;events+=sum(c)
    out={'status':'PASS','exhaustive_maps_through_states':5,'devices':devices,'pulses':pulses,'events':events,'strict_events':True,'max_half_pulse_flips':2}
    print(json.dumps(out,indent=2))
    return out
if __name__=='__main__':main()
